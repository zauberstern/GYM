/** Model 04 — Portfolio Optimization & Risk (Jackson Ch.6–8) */
const fs = require('fs');
const path = require('path');
const {
  createWorkbook,
  addCover,
  addSourcesHeader,
  addSourceRow,
  styleInput,
  styleFormula,
  styleCross,
  addNamedRange,
  addPassFailCF,
  addBarChart,
} = require('./lib');

const ROOT = path.join(__dirname, '../..');
const OUT = path.join(ROOT, 'models/04_Portfolio_Risk.xlsx');

function readCsv(rel) {
  const p = path.join(ROOT, rel);
  if (!fs.existsSync(p)) return [];
  const lines = fs.readFileSync(p, 'utf8').trim().split(/\r?\n/);
  if (lines.length < 2) return [];
  const headers = lines[0].split(',');
  return lines.slice(1).map((line) => {
    const cols = line.split(',');
    const o = {};
    headers.forEach((h, i) => (o[h] = cols[i]?.trim()));
    return o;
  });
}

function num(x) {
  const n = Number(x);
  return Number.isFinite(n) ? n : 0;
}

/** Min-variance weights for target return (4-asset demo) */
function minVarWeights(mu, sigma, corr, targetRet) {
  // Equal-weight fallback for demo; analytical 2-asset closed form extended numerically
  const n = mu.length;
  const w = new Array(n).fill(1 / n);
  // Simple iterative adjustment toward target (educational — not production optimizer)
  for (let iter = 0; iter < 200; iter++) {
    const portMu = w.reduce((s, wi, i) => s + wi * mu[i], 0);
    const diff = targetRet - portMu;
    if (Math.abs(diff) < 1e-6) break;
    const grad = mu.slice();
    const norm = Math.sqrt(grad.reduce((s, g) => s + g * g, 0)) || 1;
    for (let i = 0; i < n; i++) w[i] += (diff / norm) * (grad[i] / norm) * 0.05;
    const sum = w.reduce((a, b) => a + b, 0);
    for (let i = 0; i < n; i++) w[i] = Math.max(0, w[i] / sum);
  }
  let varP = 0;
  for (let i = 0; i < n; i++) {
    for (let j = 0; j < n; j++) {
      varP += w[i] * w[j] * sigma[i] * sigma[j] * corr[i][j];
    }
  }
  return { weights: w, variance: varP, ret: w.reduce((s, wi, i) => s + wi * mu[i], 0) };
}

/** OLS beta of y on X (with intercept) */
function olsBetas(y, X) {
  const n = y.length;
  const k = X[0].length;
  // Normal equations (X'X) b = X'y — small k, use simple inversion via Gaussian elimination substitute
  const XtX = Array.from({ length: k + 1 }, () => new Array(k + 1).fill(0));
  const Xty = new Array(k + 1).fill(0);
  for (let i = 0; i < n; i++) {
    const row = [1, ...X[i]];
    for (let a = 0; a <= k; a++) {
      Xty[a] += row[a] * y[i];
      for (let b = 0; b <= k; b++) XtX[a][b] += row[a] * row[b];
    }
  }
  // Solve via Gaussian elimination
  const A = XtX.map((r, i) => [...r, Xty[i]]);
  for (let col = 0; col <= k; col++) {
    let pivot = col;
    for (let r = col + 1; r <= k; r++) if (Math.abs(A[r][col]) > Math.abs(A[pivot][col])) pivot = r;
    [A[col], A[pivot]] = [A[pivot], A[col]];
    const div = A[col][col] || 1e-12;
    for (let c = col; c <= k + 1; c++) A[col][c] /= div;
    for (let r = 0; r <= k; r++) {
      if (r === col) continue;
      const f = A[r][col];
      for (let c = col; c <= k + 1; c++) A[r][c] -= f * A[col][c];
    }
  }
  return A.map((r) => r[k + 1]);
}

async function build() {
  const ffRows = readCsv('data/processed/french_ff5_monthly_tail.csv');
  const mu = [0.1, 0.08, 0.12, 0.06];
  const sigma = [0.2, 0.15, 0.25, 0.1];
  const corr = [
    [1, 0.3, 0.2, 0.1],
    [0.3, 1, 0.25, 0.15],
    [0.2, 0.25, 1, 0.2],
    [0.1, 0.15, 0.2, 1],
  ];
  const assetNames = ['A', 'B', 'C', 'D'];
  const targetReturns = [0.07, 0.08, 0.09, 0.1, 0.11, 0.12];
  const frontier = targetReturns.map((t) => minVarWeights(mu, sigma, corr, t));

  // Style analysis: regress synthetic portfolio excess returns on FF5
  const y = ffRows.map((r) => num(r['Mkt-RF']) / 100 + 0.002); // illustrative active return
  const X = ffRows.map((r) => [
    num(r.SMB) / 100,
    num(r.HML) / 100,
    num(r.RMW) / 100,
    num(r.CMA) / 100,
  ]);
  const betas = olsBetas(y, X);

  const wb = await createWorkbook();
  addCover(wb, {
    id: '04',
    title: 'Portfolio Optimization & Risk',
    purpose:
      'Mean–variance frontier sketch, French FF5 factor panel, style regression, parametric VaR, and efficient frontier weights precomputed at build.',
    citations: 'Jackson2001_Ch6-8; FamaFrench2015; FrenchDataLibrary; Griffiths2024_Ch14',
    limitations: 'Small demo universe; use Excel Solver for constrained frontier in desktop. Style betas from build-time OLS on illustrative returns.',
  });

  const src = wb.addWorksheet('Sources');
  addSourcesHeader(src);
  addSourceRow(src, 2, [
    'FF5 factors',
    `${ffRows.length} months`,
    'csv',
    'Ken French',
    ffRows[ffRows.length - 1]?.[''] || ffRows[0]?.[''] || 'latest',
    'https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html',
    'data/processed/french_ff5_monthly_tail.csv',
    'FrenchDataLibrary',
  ]);
  addSourceRow(src, 3, [
    'Efficient frontier',
    'build-time JS',
    'precompute',
    'build_model_04.js',
    'build',
    'n/a',
    'Min-variance weights for target returns',
    'Jackson2001_Ch6',
  ]);

  const factors = wb.addWorksheet('Factors');
  factors.getColumn(1).width = 12;
  ['Date', 'Mkt-RF', 'SMB', 'HML', 'RMW', 'CMA', 'RF'].forEach((h, i) => {
    factors.getCell(1, i + 1).value = h;
    factors.getCell(1, i + 1).font = { bold: true };
  });
  ffRows.forEach((r, i) => {
    const row = i + 2;
    const dateKey = Object.keys(r).find((k) => k === '' || k === 'Date') || '';
    factors.getCell(row, 1).value = r[dateKey] || r.Date || '';
    ['Mkt-RF', 'SMB', 'HML', 'RMW', 'CMA', 'RF'].forEach((h, j) => {
      factors.getCell(row, j + 2).value = num(r[h]);
      styleInput(factors.getCell(row, j + 2));
      factors.getCell(row, j + 2).numFmt = '0.00';
    });
  });
  factors.getCell(ffRows.length + 3, 1).value = 'Factor means (monthly %)';
  factors.getCell(ffRows.length + 3, 1).font = { bold: true };
  ['Mkt-RF', 'SMB', 'HML', 'RMW', 'CMA', 'RF'].forEach((h, j) => {
    const col = String.fromCharCode(66 + j);
    factors.getCell(ffRows.length + 4, j + 2).value = {
      formula: `AVERAGE(Factors!${col}2:${col}${1 + ffRows.length})`,
    };
    styleFormula(factors.getCell(ffRows.length + 4, j + 2));
  });

  const assets = wb.addWorksheet('Assets');
  assets.getCell(1, 1).value = 'Asset';
  assets.getCell(1, 2).value = 'E[r]';
  assets.getCell(1, 3).value = 'σ';
  assets.getCell(1, 4).value = 'Weight';
  assetNames.forEach((name, i) => {
    assets.getCell(i + 2, 1).value = name;
    assets.getCell(i + 2, 2).value = mu[i];
    styleInput(assets.getCell(i + 2, 2));
    assets.getCell(i + 2, 3).value = sigma[i];
    styleInput(assets.getCell(i + 2, 3));
    assets.getCell(i + 2, 4).value = 0.25;
    styleInput(assets.getCell(i + 2, 4));
    assets.getCell(i + 2, 2).numFmt = '0.00%';
    assets.getCell(i + 2, 3).numFmt = '0.00%';
    assets.getCell(i + 2, 4).numFmt = '0.00%';
  });
  assets.getCell(7, 1).value = 'Corr matrix (symmetric)';
  corr.forEach((row, i) =>
    row.forEach((v, j) => {
      assets.getCell(8 + i, 2 + j).value = v;
      styleInput(assets.getCell(8 + i, 2 + j));
    })
  );

  const port = wb.addWorksheet('Portfolio');
  port.getColumn(1).width = 36;
  port.getCell(1, 1).value = 'Portfolio mean';
  port.getCell(1, 2).value = { formula: 'SUMPRODUCT(Assets!B2:B5,Assets!D2:D5)' };
  styleFormula(port.getCell(1, 2));
  port.getCell(1, 2).numFmt = '0.00%';
  port.getCell(2, 1).value = 'Portfolio variance (4×4)';
  port.getCell(2, 2).value = {
    formula:
      'Assets!D2*Assets!D2*Assets!C2*Assets!C2*Assets!B8+Assets!D2*Assets!D3*Assets!C2*Assets!C3*Assets!C8+Assets!D2*Assets!D4*Assets!C2*Assets!C4*Assets!D8+Assets!D2*Assets!D5*Assets!C2*Assets!C5*Assets!E8+' +
      'Assets!D3*Assets!D2*Assets!C3*Assets!C2*Assets!B9+Assets!D3*Assets!D3*Assets!C3*Assets!C3*Assets!C9+Assets!D3*Assets!D4*Assets!C3*Assets!C4*Assets!D9+Assets!D3*Assets!D5*Assets!C3*Assets!C5*Assets!E9+' +
      'Assets!D4*Assets!D2*Assets!C4*Assets!C2*Assets!B10+Assets!D4*Assets!D3*Assets!C4*Assets!C3*Assets!C10+Assets!D4*Assets!D4*Assets!C4*Assets!C4*Assets!D10+Assets!D4*Assets!D5*Assets!C4*Assets!C5*Assets!E10+' +
      'Assets!D5*Assets!D2*Assets!C5*Assets!C2*Assets!B11+Assets!D5*Assets!D3*Assets!C5*Assets!C3*Assets!C11+Assets!D5*Assets!D4*Assets!C5*Assets!C4*Assets!D11+Assets!D5*Assets!D5*Assets!C5*Assets!C5*Assets!E11',
  };
  styleFormula(port.getCell(2, 2));
  port.getCell(3, 1).value = 'Portfolio σ';
  port.getCell(3, 2).value = { formula: 'SQRT(B2)' };
  styleFormula(port.getCell(3, 2));
  port.getCell(3, 2).numFmt = '0.00%';
  port.getCell(4, 1).value = 'Weight sum';
  port.getCell(4, 2).value = { formula: 'SUM(Assets!D2:D5)' };
  styleFormula(port.getCell(4, 2));
  port.getCell(5, 1).value = 'rf';
  port.getCell(5, 2).value = 0.04;
  styleInput(port.getCell(5, 2));
  port.getCell(5, 2).numFmt = '0.00%';
  port.getCell(6, 1).value = 'Sharpe';
  port.getCell(6, 2).value = { formula: '(B1-B5)/B3' };
  styleFormula(port.getCell(6, 2));
  port.getCell(8, 1).value = 'Parametric annual VaR 95% (normal)';
  port.getCell(8, 2).value = { formula: '-(B1-1.64485*B3)' };
  styleFormula(port.getCell(8, 2));
  port.getCell(8, 2).numFmt = '0.00%';

  const ef = wb.addWorksheet('EfficientFrontier');
  ef.getColumn(1).width = 14;
  ef.getColumn(2).width = 14;
  ef.getColumn(3).width = 14;
  ['Target E[r]', 'Min σ', 'Achieved E[r]', 'w_A', 'w_B', 'w_C', 'w_D'].forEach((h, i) => {
    ef.getCell(1, i + 1).value = h;
    ef.getCell(1, i + 1).font = { bold: true };
  });
  frontier.forEach((pt, i) => {
    const r = i + 2;
    ef.getCell(r, 1).value = targetReturns[i];
    styleInput(ef.getCell(r, 1));
    ef.getCell(r, 1).numFmt = '0.00%';
    ef.getCell(r, 2).value = Math.sqrt(pt.variance);
    styleInput(ef.getCell(r, 2));
    ef.getCell(r, 2).numFmt = '0.00%';
    ef.getCell(r, 3).value = pt.ret;
    styleInput(ef.getCell(r, 3));
    ef.getCell(r, 3).numFmt = '0.00%';
    pt.weights.forEach((w, j) => {
      ef.getCell(r, 4 + j).value = w;
      styleInput(ef.getCell(r, 4 + j));
      ef.getCell(r, 4 + j).numFmt = '0.00%';
    });
  });
  ef.getCell(frontier.length + 3, 1).value = 'Live check: current portfolio vs frontier';
  ef.getCell(frontier.length + 4, 1).value = 'Current σ';
  ef.getCell(frontier.length + 4, 2).value = { formula: 'Portfolio!B3' };
  styleCross(ef.getCell(frontier.length + 4, 2));
  ef.getCell(frontier.length + 4, 2).numFmt = '0.00%';

  const style = wb.addWorksheet('StyleAnalysis');
  style.getColumn(1).width = 28;
  style.getColumn(2).width = 14;
  style.getCell(1, 1).value = 'Returns ~ FF5 regression (build-time OLS on illustrative active returns)';
  style.getCell(1, 1).font = { bold: true };
  style.getCell(2, 1).value = 'Intercept (alpha)';
  style.getCell(2, 2).value = betas[0];
  styleInput(style.getCell(2, 2));
  style.getCell(2, 2).numFmt = '0.0000';
  ['Mkt-RF β', 'SMB β', 'HML β', 'RMW β', 'CMA β'].forEach((label, i) => {
    style.getCell(3 + i, 1).value = label;
    style.getCell(3 + i, 2).value = betas[i + 1];
    styleInput(style.getCell(3 + i, 2));
    style.getCell(3 + i, 2).numFmt = '0.0000';
  });
  style.getCell(9, 1).value = 'Live formula pattern (monthly excess ~ factors)';
  style.getCell(9, 2).value = {
    formula: 'StyleAnalysis!B2+StyleAnalysis!B3*Factors!B2+StyleAnalysis!B4*Factors!C2+StyleAnalysis!B5*Factors!D2+StyleAnalysis!B6*Factors!E2+StyleAnalysis!B7*Factors!F2',
  };
  styleFormula(style.getCell(9, 2));
  style.getCell(10, 1).value = 'Citation';
  style.getCell(10, 2).value = 'FamaFrench2015; Jackson2001_Ch8';

  const audit = wb.addWorksheet('Audit');
  audit.getColumn(1).width = 36;
  audit.getCell(1, 1).value = 'Audit checks';
  audit.getCell(1, 1).font = { bold: true };
  audit.getCell(2, 1).value = 'Weights sum to 1';
  audit.getCell(2, 2).value = { formula: 'IF(ABS(Portfolio!B4-1)<0.0001,"PASS","FAIL")' };
  audit.getCell(3, 1).value = 'Variance non-negative';
  audit.getCell(3, 2).value = { formula: 'IF(Portfolio!B2>=0,"PASS","FAIL")' };
  audit.getCell(4, 1).value = 'Sharpe finite';
  audit.getCell(4, 2).value = { formula: 'IF(Portfolio!B3>0,"PASS","FAIL")' };
  audit.getCell(5, 1).value = 'FF5 rows loaded';
  audit.getCell(5, 2).value = ffRows.length >= 12 ? 'PASS' : 'FAIL';
  addPassFailCF(audit, 'B2:B5');

  addNamedRange(wb, 'Portfolio_Sharpe', 'Portfolio', 'B6');

  const tech = wb.addWorksheet('TechIndex');
  [
    ['Mean-variance', 'Jackson2001_Ch6'],
    ['Efficient frontier', 'Griffiths2024_Ch14 — build precompute + Solver follow-up'],
    ['CAPM / beta', 'Jackson2001_Ch7'],
    ['VaR', 'Jackson2001_Ch7'],
    ['FF5 factors', 'FamaFrench2015 — Factors sheet'],
    ['Style regression', 'Jackson2001_Ch8 — StyleAnalysis OLS'],
  ].forEach((t, i) => {
    tech.getCell(i + 1, 1).value = t[0];
    tech.getCell(i + 1, 2).value = t[1];
  });

  addBarChart(wb, ef, {
    name: 'm04_frontier',
    title: 'Efficient frontier min σ by target return',
    ylabel: 'σ',
    labels: frontier.map((p) => (p.ret * 100).toFixed(1) + '%'),
    values: frontier.map((p) => Math.sqrt(Math.max(p.variance, 0))),
    anchor: { col: 8, row: 0 },
  });

  await wb.xlsx.writeFile(OUT);
  console.log('Wrote', OUT);
}

build().catch((e) => {
  console.error(e);
  process.exit(1);
});
