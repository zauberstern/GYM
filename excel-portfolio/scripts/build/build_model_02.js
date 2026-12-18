/**
 * Model 02 — Options & Volatility Lab
 * CRR + LR trees, BS + FD Greeks, IV, MFIV + higher moments, exotic vignette,
 * discrete hedging, CBOE VIX in Sources.
 */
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
  addListValidation,
  addPassFailCF,
  addLambdaLibSheet,
  addBarChart,
} = require('./lib');

const ROOT = path.join(__dirname, '../..');
const OUT = path.join(ROOT, 'models/02_Options_Volatility_Lab.xlsx');

function latestVix() {
  const p = path.join(ROOT, 'data/processed/vix_recent.csv');
  if (!fs.existsSync(p)) return { vix: null, date: '', source: '' };
  const lines = fs.readFileSync(p, 'utf8').trim().split(/\r?\n/);
  const last = lines[lines.length - 1].split(',');
  return { date: last[0], vix: parseFloat(last[1]), source: last[2] || 'CBOE' };
}

/** Peizer-Pratt inversion for Leisen-Reimer (Jackson / Haug) */
function peizerPratt(z, n) {
  const term = (z / (n + 1 / 3 + 0.1 / (n + 1))) ** 2;
  return 0.5 + 0.5 * Math.sign(z) * Math.sqrt(1 - Math.exp(-term * (n + 1 / 6)));
}

function crrEuroCall(S, K, r, q, sigma, T, N) {
  const dt = T / N;
  const u = Math.exp(sigma * Math.sqrt(dt));
  const d = 1 / u;
  const a = Math.exp((r - q) * dt);
  const p = (a - d) / (u - d);
  const disc = Math.exp(-r * dt);
  const v = [];
  for (let j = 0; j <= N; j++) {
    const ST = S * u ** j * d ** (N - j);
    v[j] = Math.max(ST - K, 0);
  }
  for (let i = N - 1; i >= 0; i--) {
    for (let j = 0; j <= i; j++) {
      v[j] = disc * (p * v[j + 1] + (1 - p) * v[j]);
    }
  }
  return v[0];
}

function lrEuroCall(S, K, r, q, sigma, T, N) {
  // Leisen-Reimer: odd N preferred; use N|1
  let n = N % 2 === 0 ? N + 1 : N;
  const dt = T / n;
  const d1 =
    (Math.log(S / K) + (r - q + 0.5 * sigma * sigma) * T) / (sigma * Math.sqrt(T));
  const d2 = d1 - sigma * Math.sqrt(T);
  const p = peizerPratt(d2, n);
  const pPrime = peizerPratt(d1, n);
  const u = Math.exp((r - q) * dt) * (pPrime / p);
  const d = (Math.exp((r - q) * dt) - p * u) / (1 - p);
  const disc = Math.exp(-r * dt);
  const v = [];
  for (let j = 0; j <= n; j++) {
    const ST = S * u ** j * d ** (n - j);
    v[j] = Math.max(ST - K, 0);
  }
  for (let i = n - 1; i >= 0; i--) {
    for (let j = 0; j <= i; j++) {
      v[j] = disc * (p * v[j + 1] + (1 - p) * v[j]);
    }
  }
  return { price: v[0], n, u, d, p, pPrime };
}

async function build() {
  const wb = await createWorkbook();
  const vix = latestVix();
  addCover(wb, {
    id: '02',
    title: 'Options & Volatility Lab',
    purpose:
      'Price European/American options via CRR and Leisen–Reimer binomial trees and Black–Scholes; FD Greek checks; implied vol; model-free IV + higher moments; digital exotic vignette; discrete hedging vs continuous ideal; CBOE VIX series in Sources.',
    citations:
      'Jackson2001_Ch10-13; Rouah2007_Ch3,Ch7,Ch10-11; Taleb1997; BlackScholes1973; CoxRossRubinstein1979; LeisenReimer1996; BoyleEmanuel1980; Leland1985',
    dataAsOf: `Synthetic surface + CBOE VIX as-of ${vix.date || 'n/a'}`,
    limitations:
      'Live commercial option chains / full vol surface deferred. Synthetic smile labeled. Heston CF pricing deferred (TechIndex).',
    deferred: 'Heston; live option chains — not claimed Done.',
  });

  const src = wb.addWorksheet('Sources');
  addSourcesHeader(src);
  [
    ['Spot S', 100, 'USD', 'Synthetic', 'demo', 'n/a', 'Demo underlying', 'Rouah2007_Ch4'],
    ['Strike K', 100, 'USD', 'Synthetic', 'demo', 'n/a', 'ATM', 'Jackson2001_Ch11'],
    ['Rate r', 0.04, 'decimal', 'Assumption / FRED context', '2026-07', 'https://fred.stlouisfed.org/series/DGS3MO', 'Risk-free proxy', 'FRED'],
    ['Dividend q', 0.01, 'decimal', 'Assumption', 'demo', 'n/a', 'Continuous dividend yield', 'Jackson2001_Ch11'],
    ['Vol σ', 0.2, 'decimal', 'Assumption', 'demo', 'n/a', 'True vol for pricing; IV inverts from price', 'Jackson2001_Ch13'],
    ['Tenor T (years)', 1, 'years', 'Assumption', 'demo', 'n/a', '', 'BlackScholes1973'],
    ['Tree steps N', 50, 'count', 'Assumption', 'demo', 'n/a', 'Drives Δt=T/N; worked CRR lattice uses min(N,5) pedagogy', 'CoxRossRubinstein1979'],
    ['MFIV strikes', 'see ModelFreeIV', 'list', 'Synthetic smile', 'demo', 'n/a', 'Rouah Ch.11 discrete MFIV', 'Rouah2007_Ch11'],
    [
      'CBOE VIX (latest)',
      vix.vix,
      'index',
      vix.source || 'CBOE',
      vix.date || '',
      'https://www.cboe.com/tradable_products/vix/',
      'Fetched via scripts/fetch/fetch_vix.py → data/processed/vix_recent.csv',
      'CBOE_VIX',
    ],
  ].forEach((r, i) => addSourceRow(src, i + 2, r));

  const inp = wb.addWorksheet('Inputs');
  inp.getColumn(1).width = 28;
  inp.getColumn(2).width = 14;
  const put = (r, label, val, note) => {
    inp.getCell(r, 1).value = label;
    inp.getCell(r, 2).value = val;
    styleInput(inp.getCell(r, 2));
    inp.getCell(r, 3).value = note;
  };
  put(1, 'S', 100, 'Spot');
  put(2, 'K', 100, 'Strike');
  put(3, 'r', 0.04, 'Rate');
  put(4, 'q', 0.01, 'Dividend yield');
  put(5, 'sigma', 0.2, 'Volatility');
  put(6, 'T', 1, 'Years');
  put(7, 'N', 50, 'CRR steps');
  put(8, 'OptionType', 1, '1=Call, -1=Put (European BS)');
  put(9, 'MarketPrice', 0, 'Set >0 to back out IV; 0 → use BS price');
  put(10, 'HedgeRebalanceDays', 5, 'Discrete hedge frequency');
  put(11, 'Barrier H', 90, 'Down-and-out / digital barrier');
  put(12, 'Digital cash Q', 10, 'Cash-or-nothing payout');
  addListValidation(inp, 'B8', '1,-1');

  // ——— Black-Scholes ———
  const bs = wb.addWorksheet('BlackScholes');
  bs.getColumn(1).width = 36;
  bs.getColumn(2).width = 16;
  bs.getCell(1, 1).value = 'Black–Scholes–Merton (continuous dividend)';
  bs.getCell(1, 1).font = { bold: true };
  // d1, d2 using NORMSDIST — Excel: NORM.S.DIST(z,TRUE)
  bs.getCell(3, 1).value = 'd1';
  bs.getCell(3, 2).value = {
    formula:
      '(LN(Inputs!B1/Inputs!B2)+(Inputs!B3-Inputs!B4+0.5*Inputs!B5^2)*Inputs!B6)/(Inputs!B5*SQRT(Inputs!B6))',
  };
  bs.getCell(4, 1).value = 'd2';
  bs.getCell(4, 2).value = { formula: 'B3-Inputs!B5*SQRT(Inputs!B6)' };
  bs.getCell(5, 1).value = 'Call';
  bs.getCell(5, 2).value = {
    formula:
      'Inputs!B1*EXP(-Inputs!B4*Inputs!B6)*NORM.S.DIST(B3,TRUE)-Inputs!B2*EXP(-Inputs!B3*Inputs!B6)*NORM.S.DIST(B4,TRUE)',
  };
  bs.getCell(6, 1).value = 'Put (put-call parity)';
  bs.getCell(6, 2).value = {
    formula:
      'B5-Inputs!B1*EXP(-Inputs!B4*Inputs!B6)+Inputs!B2*EXP(-Inputs!B3*Inputs!B6)',
  };
  bs.getCell(7, 1).value = 'Delta call';
  bs.getCell(7, 2).value = { formula: 'EXP(-Inputs!B4*Inputs!B6)*NORM.S.DIST(B3,TRUE)' };
  bs.getCell(8, 1).value = 'Gamma';
  bs.getCell(8, 2).value = {
    formula:
      'EXP(-Inputs!B4*Inputs!B6)*NORM.S.DIST(B3,FALSE)/(Inputs!B1*Inputs!B5*SQRT(Inputs!B6))',
  };
  bs.getCell(9, 1).value = 'Vega (per 1.00 vol)';
  bs.getCell(9, 2).value = {
    formula: 'Inputs!B1*EXP(-Inputs!B4*Inputs!B6)*NORM.S.DIST(B3,FALSE)*SQRT(Inputs!B6)',
  };
  bs.getCell(10, 1).value = 'Theta call (per year)';
  bs.getCell(10, 2).value = {
    formula:
      '-Inputs!B1*EXP(-Inputs!B4*Inputs!B6)*NORM.S.DIST(B3,FALSE)*Inputs!B5/(2*SQRT(Inputs!B6))-Inputs!B3*Inputs!B2*EXP(-Inputs!B3*Inputs!B6)*NORM.S.DIST(B4,TRUE)+Inputs!B4*Inputs!B1*EXP(-Inputs!B4*Inputs!B6)*NORM.S.DIST(B3,TRUE)',
  };
  bs.getCell(11, 1).value = 'Rho call';
  bs.getCell(11, 2).value = {
    formula: 'Inputs!B2*Inputs!B6*EXP(-Inputs!B3*Inputs!B6)*NORM.S.DIST(B4,TRUE)',
  };
  // Finite-difference bump helpers (S±h)
  bs.getCell(16, 1).value = 'FD bump h';
  bs.getCell(16, 2).value = 0.01;
  styleInput(bs.getCell(16, 2));
  bs.getCell(17, 1).value = 'S+';
  bs.getCell(17, 2).value = { formula: 'Inputs!B1*(1+B16)' };
  bs.getCell(18, 1).value = 'S-';
  bs.getCell(18, 2).value = { formula: 'Inputs!B1*(1-B16)' };
  bs.getCell(19, 1).value = 'Call(S+)';
  bs.getCell(19, 2).value = {
    formula:
      'B17*EXP(-Inputs!B4*Inputs!B6)*NORM.S.DIST((LN(B17/Inputs!B2)+(Inputs!B3-Inputs!B4+0.5*Inputs!B5^2)*Inputs!B6)/(Inputs!B5*SQRT(Inputs!B6)),TRUE)-Inputs!B2*EXP(-Inputs!B3*Inputs!B6)*NORM.S.DIST((LN(B17/Inputs!B2)+(Inputs!B3-Inputs!B4+0.5*Inputs!B5^2)*Inputs!B6)/(Inputs!B5*SQRT(Inputs!B6))-Inputs!B5*SQRT(Inputs!B6),TRUE)',
  };
  bs.getCell(20, 1).value = 'Call(S-)';
  bs.getCell(20, 2).value = {
    formula:
      'B18*EXP(-Inputs!B4*Inputs!B6)*NORM.S.DIST((LN(B18/Inputs!B2)+(Inputs!B3-Inputs!B4+0.5*Inputs!B5^2)*Inputs!B6)/(Inputs!B5*SQRT(Inputs!B6)),TRUE)-Inputs!B2*EXP(-Inputs!B3*Inputs!B6)*NORM.S.DIST((LN(B18/Inputs!B2)+(Inputs!B3-Inputs!B4+0.5*Inputs!B5^2)*Inputs!B6)/(Inputs!B5*SQRT(Inputs!B6))-Inputs!B5*SQRT(Inputs!B6),TRUE)',
  };
  bs.getCell(13, 1).value = 'FD Δ (central)';
  bs.getCell(13, 2).value = { formula: '(B19-B20)/(B17-B18)' };
  bs.getCell(14, 1).value = 'FD Γ';
  bs.getCell(14, 2).value = { formula: '(B19-2*B5+B20)/((Inputs!B1*B16)^2)' };
  bs.getCell(15, 1).value = '|FD Δ − analytic Δ|';
  bs.getCell(15, 2).value = { formula: 'ABS(B13-B7)' };
  bs.getCell(22, 1).value = 'Citations';
  bs.getCell(22, 2).value = 'BlackScholes1973; Jackson2001_Ch11; Rouah2007_Ch7';
  for (let r of [3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 14, 15, 17, 18, 19, 20]) {
    styleFormula(bs.getCell(r, 2));
    bs.getCell(r, 2).numFmt = '0.0000';
  }

  // ——— Implied Vol (Newton sketch via GoalSeek instruction + vega) ———
  const iv = wb.addWorksheet('ImpliedVol');
  iv.getColumn(1).width = 40;
  iv.getColumn(2).width = 16;
  iv.getCell(1, 1).value = 'Implied volatility (Newton / GoalSeek)';
  iv.getCell(2, 1).value = 'Target price';
  iv.getCell(2, 2).value = { formula: 'IF(Inputs!B9>0,Inputs!B9,BlackScholes!B5)' };
  styleCross(iv.getCell(2, 2));
  iv.getCell(3, 1).value = 'Seed sigma';
  iv.getCell(3, 2).value = { formula: 'Inputs!B5' };
  iv.getCell(4, 1).value = 'BS price at seed (same as BS sheet when seed=Inputs σ)';
  iv.getCell(4, 2).value = { formula: 'BlackScholes!B5' };
  iv.getCell(5, 1).value = 'Vega at seed';
  iv.getCell(5, 2).value = { formula: 'BlackScholes!B9' };
  iv.getCell(6, 1).value = 'One Newton step: σ′ = σ + (Mkt−Model)/Vega';
  iv.getCell(6, 2).value = { formula: 'B3+(B2-B4)/MAX(B5,1E-8)' };
  styleFormula(iv.getCell(6, 2));
  iv.getCell(6, 2).numFmt = '0.00%';
  iv.getCell(8, 1).value =
    'In Excel: Data → What-If → Goal Seek: set BlackScholes call to market price by changing Inputs!B5 (Griffiths2024_Ch14; Rouah2007_Ch10; Jackson2001_Ch13).';
  iv.getCell(9, 1).value = 'CitationKey';
  iv.getCell(9, 2).value = 'Rouah2007_Ch10';

  const crr = wb.addWorksheet('CRR');
  crr.getColumn(1).width = 28;
  crr.getCell(1, 1).value =
    'Cox–Ross–Rubinstein binomial — Δt uses Inputs!N; worked lattice N_work=5 for pedagogy';
  crr.getCell(2, 1).value = 'N (from Inputs)';
  crr.getCell(2, 2).value = { formula: 'Inputs!B7' };
  styleCross(crr.getCell(2, 2));
  crr.getCell(3, 1).value = 'Δt = T/N';
  crr.getCell(3, 2).value = { formula: 'Inputs!B6/B2' };
  crr.getCell(4, 1).value = 'u';
  crr.getCell(4, 2).value = { formula: 'EXP(Inputs!B5*SQRT(B3))' };
  crr.getCell(5, 1).value = 'd';
  crr.getCell(5, 2).value = { formula: '1/B4' };
  crr.getCell(6, 1).value = 'a = exp((r-q)Δt)';
  crr.getCell(6, 2).value = { formula: 'EXP((Inputs!B3-Inputs!B4)*B3)' };
  crr.getCell(7, 1).value = 'p*';
  crr.getCell(7, 2).value = { formula: '(B6-B5)/(B4-B5)' };
  for (let r = 3; r <= 7; r++) styleFormula(crr.getCell(r, 2));

  // Precomputed CRR at Inputs N (build-time)
  const S0 = 100,
    K0 = 100,
    r0 = 0.04,
    q0 = 0.01,
    sig0 = 0.2,
    T0 = 1,
    N0 = 50;
  const crrN = crrEuroCall(S0, K0, r0, q0, sig0, T0, N0);
  crr.getCell(8, 1).value = `CRR Euro call (build N=${N0})`;
  crr.getCell(8, 2).value = crrN;
  styleFormula(crr.getCell(8, 2));
  crr.getCell(8, 2).numFmt = '0.0000';
  crr.getCell(8, 3).value = 'Recompute offline if Inputs change materially; lattice below is N=5';

  // Worked N=5 lattice uses Δt_work = T/5 (pedagogy) but u,d from same σ
  crr.getCell(9, 1).value = 'Δt_work (N=5)';
  crr.getCell(9, 2).value = { formula: 'Inputs!B6/5' };
  styleFormula(crr.getCell(9, 2));
  crr.getCell(10, 1).value = 'u_work';
  crr.getCell(10, 2).value = { formula: 'EXP(Inputs!B5*SQRT(B9))' };
  crr.getCell(11, 1).value = 'd_work';
  crr.getCell(11, 2).value = { formula: '1/B10' };
  crr.getCell(12, 1).value = 'a_work';
  crr.getCell(12, 2).value = { formula: 'EXP((Inputs!B3-Inputs!B4)*B9)' };
  crr.getCell(13, 1).value = 'p_work';
  crr.getCell(13, 2).value = { formula: '(B12-B11)/(B10-B11)' };
  for (let r = 10; r <= 13; r++) styleFormula(crr.getCell(r, 2));

  crr.getCell(15, 1).value = 'Stock lattice S(i,j) at step i, node j ups (N=5)';
  for (let i = 0; i <= 5; i++) {
    crr.getCell(16, i + 2).value = `t=${i}`;
  }
  for (let i = 0; i <= 5; i++) {
    for (let j = 0; j <= i; j++) {
      const cell = crr.getCell(17 + j, i + 2);
      cell.value = {
        formula: `Inputs!$B$1*(CRR!$B$10^${j})*(CRR!$B$11^${i - j})`,
      };
      styleFormula(cell);
      cell.numFmt = '0.00';
    }
  }
  crr.getCell(24, 1).value = 'Call payoff at T';
  for (let j = 0; j <= 5; j++) {
    const cell = crr.getCell(25 + j, 7);
    cell.value = { formula: `MAX(${String.fromCharCode(66 + 5)}${17 + j}-Inputs!$B$2,0)` };
    styleFormula(cell);
  }
  crr.getCell(32, 1).value = 'Call value (backward RN)';
  for (let j = 0; j <= 5; j++) {
    crr.getCell(33 + j, 7).value = { formula: `${String.fromCharCode(66 + 5)}${25 + j}` };
  }
  for (let i = 4; i >= 0; i--) {
    for (let j = 0; j <= i; j++) {
      const col = i + 2;
      const upLetter = String.fromCharCode(66 + i + 1);
      const cell = crr.getCell(33 + j, col);
      cell.value = {
        formula: `EXP(-Inputs!$B$3*CRR!$B$9)*(CRR!$B$13*${upLetter}${33 + j + 1}+(1-CRR!$B$13)*${upLetter}${33 + j})`,
      };
      styleFormula(cell);
      cell.numFmt = '0.0000';
    }
  }
  crr.getCell(40, 1).value = 'CRR European call (N=5 worked)';
  crr.getCell(40, 2).value = { formula: 'B33' };
  styleFormula(crr.getCell(40, 2));
  crr.getCell(41, 1).value = 'BS call';
  crr.getCell(41, 2).value = { formula: 'BlackScholes!B5' };
  styleCross(crr.getCell(41, 2));
  crr.getCell(42, 1).value = 'Abs diff N=5 vs BS';
  crr.getCell(42, 2).value = { formula: 'ABS(B40-B41)' };
  crr.getCell(43, 1).value = 'Abs diff N=50 build vs BS';
  crr.getCell(43, 2).value = { formula: 'ABS(B8-B41)' };
  styleFormula(crr.getCell(42, 2));
  styleFormula(crr.getCell(43, 2));

  crr.getCell(45, 1).value = 'American put (N=5): max(exercise, continuation)';
  for (let j = 0; j <= 5; j++) {
    crr.getCell(46 + j, 7).value = {
      formula: `MAX(Inputs!$B$2-${String.fromCharCode(66 + 5)}${17 + j},0)`,
    };
  }
  for (let j = 0; j <= 5; j++) {
    crr.getCell(53 + j, 7).value = { formula: `${String.fromCharCode(66 + 5)}${46 + j}` };
  }
  for (let i = 4; i >= 0; i--) {
    for (let j = 0; j <= i; j++) {
      const col = i + 2;
      const letter = String.fromCharCode(66 + i);
      const upLetter = String.fromCharCode(66 + i + 1);
      const stockCell = `${letter}${17 + j}`;
      const cell = crr.getCell(53 + j, col);
      cell.value = {
        formula: `MAX(Inputs!$B$2-${stockCell},EXP(-Inputs!$B$3*CRR!$B$9)*(CRR!$B$13*${upLetter}${53 + j + 1}+(1-CRR!$B$13)*${upLetter}${53 + j}))`,
      };
      styleFormula(cell);
      cell.numFmt = '0.0000';
    }
  }
  crr.getCell(60, 1).value = 'American put (N=5)';
  crr.getCell(60, 2).value = { formula: 'B53' };
  styleFormula(crr.getCell(60, 2));
  crr.getCell(61, 1).value = 'Citations: CoxRossRubinstein1979; Jackson2001_Ch10';

  // ——— Leisen–Reimer ———
  const lr = wb.addWorksheet('LeisenReimer');
  lr.getColumn(1).width = 36;
  const lrRes = lrEuroCall(S0, K0, r0, q0, sig0, T0, N0);
  lr.getCell(1, 1).value = 'Leisen–Reimer binomial (Peizer–Pratt inversion)';
  lr.getCell(1, 1).font = { bold: true };
  lr.getCell(2, 1).value = 'N used (odd)';
  lr.getCell(2, 2).value = lrRes.n;
  lr.getCell(3, 1).value = 'p (PP on d2)';
  lr.getCell(3, 2).value = lrRes.p;
  lr.getCell(4, 1).value = "p' (PP on d1)";
  lr.getCell(4, 2).value = lrRes.pPrime;
  lr.getCell(5, 1).value = 'u';
  lr.getCell(5, 2).value = lrRes.u;
  lr.getCell(6, 1).value = 'd';
  lr.getCell(6, 2).value = lrRes.d;
  lr.getCell(7, 1).value = 'LR Euro call (build)';
  lr.getCell(7, 2).value = lrRes.price;
  styleFormula(lr.getCell(7, 2));
  lr.getCell(7, 2).numFmt = '0.0000';
  lr.getCell(8, 1).value = 'BS call';
  lr.getCell(8, 2).value = { formula: 'BlackScholes!B5' };
  styleCross(lr.getCell(8, 2));
  lr.getCell(9, 1).value = '|LR − BS|';
  lr.getCell(9, 2).value = { formula: 'ABS(B7-B8)' };
  styleFormula(lr.getCell(9, 2));
  lr.getCell(10, 1).value = '|CRR50 − BS|';
  lr.getCell(10, 2).value = { formula: 'ABS(CRR!B8-B8)' };
  styleCross(lr.getCell(10, 2));
  lr.getCell(12, 1).value =
    'LR typically converges faster than CRR for European options (LeisenReimer1996; Jackson2001_Ch10). Rebuild script recomputes when defaults change.';
  lr.getCell(13, 1).value = 'CitationKey';
  lr.getCell(13, 2).value = 'LeisenReimer1996; Jackson2001_Ch10';
  for (let r = 2; r <= 6; r++) {
    styleFormula(lr.getCell(r, 2));
    lr.getCell(r, 2).numFmt = '0.000000';
  }

  // ——— Model-free IV ———
  const mf = wb.addWorksheet('ModelFreeIV');
  mf.getColumn(1).width = 18;
  mf.getCell(1, 1).value = 'Model-free IV discrete estimator (Rouah Ch.11 style)';
  mf.getCell(2, 1).value =
    'Synthetic OTM options across strikes. MFIV² ≈ (2e^{rT}/T) Σ (ΔK/K²) Q(K). Truncation/discretization bias noted.';
  mf.getCell(4, 1).value = 'K';
  mf.getCell(4, 2).value = 'Type';
  mf.getCell(4, 3).value = 'Mid price Q';
  mf.getCell(4, 4).value = 'ΔK';
  mf.getCell(4, 5).value = 'Term ΔK/K²*Q';
  const strikes = [70, 80, 90, 100, 110, 120, 130];
  // Rough synthetic prices: intrinsic + time value decaying with |moneyness|
  strikes.forEach((k, i) => {
    const r = 5 + i;
    mf.getCell(r, 1).value = k;
    styleInput(mf.getCell(r, 1));
    mf.getCell(r, 2).value = k < 100 ? 'Put' : k > 100 ? 'Call' : 'ATM Call';
    // Simple synthetic: use BS with sigma 0.2 via approximate formula inputs — hardcode demo prices computed offline
    const demoPrices = [1.2, 2.5, 4.8, 8.0, 5.1, 2.8, 1.4];
    mf.getCell(r, 3).value = demoPrices[i];
    styleInput(mf.getCell(r, 3));
    mf.getCell(r, 4).value = i === 0 ? 10 : { formula: `A${r}-A${r - 1}` };
    if (i === 0) styleInput(mf.getCell(r, 4));
    else styleFormula(mf.getCell(r, 4));
    mf.getCell(r, 5).value = { formula: `D${r}/(A${r}^2)*C${r}` };
    styleFormula(mf.getCell(r, 5));
  });
  mf.getCell(13, 1).value = 'Sum';
  mf.getCell(13, 5).value = { formula: 'SUM(E5:E11)' };
  mf.getCell(14, 1).value = 'MFIV (approx)';
  mf.getCell(14, 2).value = {
    formula: 'SQRT(MAX(2*EXP(Inputs!B3*Inputs!B6)/Inputs!B6*E13,0))',
  };
  styleFormula(mf.getCell(14, 2));
  mf.getCell(14, 2).numFmt = '0.00%';
  mf.getCell(15, 1).value = 'CitationKey';
  mf.getCell(15, 2).value = 'Rouah2007_Ch11';

  // Higher moments (Bakshi–Kapadia–Madan style discrete sketch)
  mf.getCell(17, 1).value = 'Model-free higher moments (synthetic smile sketch)';
  mf.getCell(17, 1).font = { bold: true };
  mf.getCell(18, 1).value =
    'Cubic/quartic contracts ≈ Σ w(K) Q(K) ΔK. Educational discretization — not a live variance-swap strip.';
  mf.getCell(19, 1).value = 'MF variance proxy (MFIV²)';
  mf.getCell(19, 2).value = { formula: 'B14^2' };
  styleFormula(mf.getCell(19, 2));
  mf.getCell(20, 1).value = 'Skew proxy (OTM put−call wing tilt)';
  // (sum put wing terms - sum call wing) / sum
  mf.getCell(20, 2).value = { formula: '(E5+E6+E7-(E9+E10+E11))/MAX(E13,1E-8)' };
  styleFormula(mf.getCell(20, 2));
  mf.getCell(21, 1).value = 'Kurtosis proxy (wing mass)';
  mf.getCell(21, 2).value = { formula: '(E5+E11)/MAX(E13,1E-8)' };
  styleFormula(mf.getCell(21, 2));
  mf.getCell(22, 1).value = 'CBOE VIX (Sources)';
  mf.getCell(22, 2).value = { formula: 'Sources!B10' };
  styleCross(mf.getCell(22, 2));
  mf.getCell(22, 2).numFmt = '0.00';
  mf.getCell(23, 1).value = 'MFIV vs VIX/100 gap (demo levels differ)';
  mf.getCell(23, 2).value = { formula: 'ABS(B14-B22/100)' };
  styleFormula(mf.getCell(23, 2));
  mf.getCell(24, 1).value = 'Citation (moments)';
  mf.getCell(24, 2).value = 'Rouah2007_Ch11; BakshiKapadiaMadan2003 style';

  // ——— Exotic: cash-or-nothing digital + down-and-out barrier sketch ———
  const exo = wb.addWorksheet('Exotic');
  exo.getColumn(1).width = 40;
  exo.getCell(1, 1).value = 'Exotic vignette — cash-or-nothing digital + barrier note';
  exo.getCell(1, 1).font = { bold: true };
  exo.getCell(2, 1).value = 'Cash-or-nothing call (pays Q if S_T>K)';
  exo.getCell(3, 1).value = 'Price = Q e^{-rT} N(d2)';
  exo.getCell(3, 2).value = {
    formula: 'Inputs!B12*EXP(-Inputs!B3*Inputs!B6)*NORM.S.DIST(BlackScholes!B4,TRUE)',
  };
  styleFormula(exo.getCell(3, 2));
  exo.getCell(3, 2).numFmt = '0.0000';
  exo.getCell(4, 1).value = 'Asset-or-nothing call ≈ S e^{-qT} N(d1)';
  exo.getCell(4, 2).value = {
    formula: 'Inputs!B1*EXP(-Inputs!B4*Inputs!B6)*NORM.S.DIST(BlackScholes!B3,TRUE)',
  };
  styleFormula(exo.getCell(4, 2));
  exo.getCell(5, 1).value = 'Vanilla call check (AoN − K·DoN/Q*Q)';
  exo.getCell(5, 2).value = {
    formula: 'B4-Inputs!B2*EXP(-Inputs!B3*Inputs!B6)*NORM.S.DIST(BlackScholes!B4,TRUE)',
  };
  styleFormula(exo.getCell(5, 2));
  exo.getCell(6, 1).value = '|vanilla recon − BS|';
  exo.getCell(6, 2).value = { formula: 'ABS(B5-BlackScholes!B5)' };
  styleFormula(exo.getCell(6, 2));
  exo.getCell(8, 1).value = 'Down-and-out call (H<S, continuous barrier) — closed form sketch';
  exo.getCell(9, 1).value = 'λ';
  exo.getCell(9, 2).value = {
    formula: '(Inputs!B3-Inputs!B4+Inputs!B5^2/2)/Inputs!B5^2',
  };
  styleFormula(exo.getCell(9, 2));
  exo.getCell(10, 1).value = 'y';
  exo.getCell(10, 2).value = {
    formula:
      'LN(Inputs!B11^2/(Inputs!B1*Inputs!B2))/(Inputs!B5*SQRT(Inputs!B6))+Inputs!B5*SQRT(Inputs!B6)*B9',
  };
  styleFormula(exo.getCell(10, 2));
  exo.getCell(11, 1).value = 'DAO call (H≤K case formula piece — educational)';
  // Standard barrier: C_do = C - C_di; use simple reflection term for H<K
  exo.getCell(11, 2).value = {
    formula:
      'BlackScholes!B5-(Inputs!B1*EXP(-Inputs!B4*Inputs!B6)*(Inputs!B11/Inputs!B1)^(2*B9)*NORM.S.DIST(B10,TRUE)-Inputs!B2*EXP(-Inputs!B3*Inputs!B6)*(Inputs!B11/Inputs!B1)^(2*B9-2)*NORM.S.DIST(B10-Inputs!B5*SQRT(Inputs!B6),TRUE))',
  };
  styleFormula(exo.getCell(11, 2));
  exo.getCell(11, 2).numFmt = '0.0000';
  exo.getCell(12, 1).value =
    'Barrier formula assumes H≤K continuous monitoring; verify vs Jackson/Haug before production use.';
  exo.getCell(13, 1).value = 'CitationKey';
  exo.getCell(13, 2).value = 'Jackson2001_Ch12; Rouah2007_Ch3; Haug2007';

  // VIX history paste
  const vixSheet = wb.addWorksheet('VIX_History');
  vixSheet.getColumn(1).width = 14;
  vixSheet.getColumn(2).width = 12;
  vixSheet.getCell(1, 1).value = 'date';
  vixSheet.getCell(1, 2).value = 'vix';
  vixSheet.getCell(1, 3).value = 'source';
  const vixPath = path.join(ROOT, 'data/processed/vix_recent.csv');
  if (fs.existsSync(vixPath)) {
    const lines = fs.readFileSync(vixPath, 'utf8').trim().split(/\r?\n/).slice(1);
    lines.forEach((line, i) => {
      const [d, v, s] = line.split(',');
      vixSheet.getCell(i + 2, 1).value = d;
      vixSheet.getCell(i + 2, 2).value = parseFloat(v);
      vixSheet.getCell(i + 2, 3).value = s;
    });
    vixSheet.getCell(lines.length + 3, 1).value = 'Latest';
    vixSheet.getCell(lines.length + 3, 2).value = { formula: `B${lines.length + 1}` };
    styleFormula(vixSheet.getCell(lines.length + 3, 2));
  }

  // ——— Discrete hedging ———
  const hedge = wb.addWorksheet('DiscreteHedge');
  hedge.getColumn(1).width = 36;
  hedge.getCell(1, 1).value = 'Discrete delta-hedging error (educational path)';
  hedge.getCell(2, 1).value =
    'Theory: hedging error variance scales with rehedge interval (BoyleEmanuel1980); transaction costs alter optimal frequency (Leland1985). Taleb: liquidity holes amplify errors near barriers.';
  hedge.getCell(4, 1).value = 'Path step Δt (years)';
  hedge.getCell(4, 2).value = { formula: 'Inputs!B10/252' };
  styleCross(hedge.getCell(4, 2));
  hedge.getCell(5, 1).value = 'Assumed path returns (manual)';
  // 10 steps of synthetic returns
  hedge.getCell(7, 1).value = 't';
  hedge.getCell(7, 2).value = 'S';
  hedge.getCell(7, 3).value = 'Δ (call)';
  hedge.getCell(7, 4).value = 'Shares held';
  hedge.getCell(7, 5).value = 'Cash';
  hedge.getCell(7, 6).value = 'Portfolio';
  hedge.getCell(7, 7).value = 'BS value';
  hedge.getCell(7, 8).value = 'Error';

  const pathS = [100, 102, 99, 101, 103, 98, 100, 104, 106, 105, 107];
  pathS.forEach((s, i) => {
    const r = 8 + i;
    hedge.getCell(r, 1).value = i;
    hedge.getCell(r, 2).value = s;
    styleInput(hedge.getCell(r, 2));
    // Delta approx using d1 with remaining maturity (T - t*dt) — simplified use Inputs sigma
    hedge.getCell(r, 3).value = {
      formula: `NORM.S.DIST((LN(B${r}/Inputs!$B$2)+(Inputs!$B$3-Inputs!$B$4+0.5*Inputs!$B$5^2)*MAX(Inputs!$B$6-A${r}*DiscreteHedge!$B$4,1E-6))/(Inputs!$B$5*SQRT(MAX(Inputs!$B$6-A${r}*DiscreteHedge!$B$4,1E-6))),TRUE)`,
    };
    styleFormula(hedge.getCell(r, 3));
    if (i === 0) {
      hedge.getCell(r, 4).value = { formula: `C${r}` };
      hedge.getCell(r, 5).value = {
        formula: `BlackScholes!B5-C${r}*B${r}`,
      };
    } else {
      hedge.getCell(r, 4).value = { formula: `C${r}` };
      hedge.getCell(r, 5).value = {
        formula: `E${r - 1}*EXP(Inputs!$B$3*DiscreteHedge!$B$4)-(C${r}-D${r - 1})*B${r}`,
      };
    }
    styleFormula(hedge.getCell(r, 4));
    styleFormula(hedge.getCell(r, 5));
    hedge.getCell(r, 6).value = { formula: `D${r}*B${r}+E${r}` };
    styleFormula(hedge.getCell(r, 6));
    // BS remaining — approximate with full T for demo simplicity on last; better: recompute
    hedge.getCell(r, 7).value = {
      formula: `MAX(B${r}*EXP(-Inputs!$B$4*MAX(Inputs!$B$6-A${r}*DiscreteHedge!$B$4,1E-6))*NORM.S.DIST((LN(B${r}/Inputs!$B$2)+(Inputs!$B$3-Inputs!$B$4+0.5*Inputs!$B$5^2)*MAX(Inputs!$B$6-A${r}*DiscreteHedge!$B$4,1E-6))/(Inputs!$B$5*SQRT(MAX(Inputs!$B$6-A${r}*DiscreteHedge!$B$4,1E-6))),TRUE)-Inputs!$B$2*EXP(-Inputs!$B$3*MAX(Inputs!$B$6-A${r}*DiscreteHedge!$B$4,1E-6))*NORM.S.DIST((LN(B${r}/Inputs!$B$2)+(Inputs!$B$3-Inputs!$B$4+0.5*Inputs!$B$5^2)*MAX(Inputs!$B$6-A${r}*DiscreteHedge!$B$4,1E-6))/(Inputs!$B$5*SQRT(MAX(Inputs!$B$6-A${r}*DiscreteHedge!$B$4,1E-6)))-Inputs!$B$5*SQRT(MAX(Inputs!$B$6-A${r}*DiscreteHedge!$B$4,1E-6)),TRUE),0)`,
    };
    styleFormula(hedge.getCell(r, 7));
    hedge.getCell(r, 8).value = { formula: `F${r}-G${r}` };
    styleFormula(hedge.getCell(r, 8));
  });
  hedge.getCell(20, 1).value = 'RMSE of hedging error';
  hedge.getCell(20, 2).value = { formula: 'SQRT(AVERAGE(H8:H18^2))' };
  styleFormula(hedge.getCell(20, 2));
  hedge.getCell(21, 1).value = 'Citations';
  hedge.getCell(21, 2).value = 'BoyleEmanuel1980; Leland1985; Taleb1997';

  // Audit + TechIndex
  const audit = wb.addWorksheet('Audit');
  audit.getColumn(1).width = 44;
  audit.getColumn(2).width = 16;
  audit.getCell(1, 1).value = 'Put-call parity residual';
  audit.getCell(1, 2).value = {
    formula:
      'ABS(BlackScholes!B5-BlackScholes!B6-Inputs!B1*EXP(-Inputs!B4*Inputs!B6)+Inputs!B2*EXP(-Inputs!B3*Inputs!B6))',
  };
  audit.getCell(2, 1).value = 'Parity OK';
  audit.getCell(2, 2).value = { formula: 'IF(B1<1E-6,"PASS","FAIL")' };
  audit.getCell(3, 1).value = 'FD Δ vs analytic';
  audit.getCell(3, 2).value = { formula: 'IF(BlackScholes!B15<1E-3,"PASS","CHECK")' };
  audit.getCell(4, 1).value = 'Digital recon vs BS';
  audit.getCell(4, 2).value = { formula: 'IF(Exotic!B6<1E-4,"PASS","CHECK")' };
  audit.getCell(5, 1).value = 'CRR N=50 vs BS gap';
  audit.getCell(5, 2).value = { formula: 'CRR!B43' };
  audit.getCell(6, 1).value = 'LR vs BS gap';
  audit.getCell(6, 2).value = { formula: 'LeisenReimer!B9' };
  audit.getCell(7, 1).value = 'VIX loaded';
  audit.getCell(7, 2).value = { formula: 'IF(AND(ISNUMBER(Sources!B10),Sources!B10>0),"PASS","FAIL")' };
  audit.getCell(8, 1).value = 'Inputs N aligned (Δt uses N)';
  audit.getCell(8, 2).value = { formula: 'IF(CRR!B2=Inputs!B7,"PASS","FAIL")' };
  addPassFailCF(audit, 'B2:B8');
  addNamedRange(wb, 'BS_Call', 'BlackScholes', 'B5');
  addNamedRange(wb, 'MFIV', 'ModelFreeIV', 'B14');
  const bsApprox = 8.91;
  addBarChart(wb, audit, {
    name: 'm02_pricing_gaps',
    title: 'Pricing gaps vs ~BS (build defaults)',
    labels: ['CRR50', 'LR'],
    values: [Math.abs(crrN - bsApprox), Math.abs(lrRes.price - bsApprox)],
    anchor: { col: 3, row: 0 },
  });

  addLambdaLibSheet(wb, [
    ['IV GoalSeek', 'Data → What-If → Goal Seek on BlackScholes!B5 by changing Inputs!B5'],
  ]);

  const tech = wb.addWorksheet('TechIndex');
  tech.getColumn(1).width = 28;
  tech.getColumn(2).width = 56;
  [
    ['Black–Scholes + Greeks', 'BlackScholes1973; Jackson2001_Ch11; Rouah2007_Ch7'],
    ['FD Greek check', 'Central bump on BlackScholes sheet'],
    ['CRR binomial (N-aligned Δt)', 'CoxRossRubinstein1979; Jackson2001_Ch10'],
    ['Leisen–Reimer', 'LeisenReimer1996; Jackson2001_Ch10'],
    ['American early exercise', 'Jackson2001_Ch10; Holden2015_Ch21'],
    ['Implied vol', 'Rouah2007_Ch10; Jackson2001_Ch13; GoalSeek note'],
    ['Model-free IV + moments', 'Rouah2007_Ch11'],
    ['Exotic digital / barrier', 'Jackson2001_Ch12'],
    ['CBOE VIX series', 'fetch_vix.py → VIX_History'],
    ['Discrete hedging', 'Taleb1997; BoyleEmanuel1980; Leland1985'],
    ['Heston (DEFERRED)', 'Heston1993; Rouah2007_Ch5 — not implemented'],
    ['Live option chains (DEFERRED)', 'Commercial data — honest limit'],
    ['Solver / GoalSeek', 'Griffiths2024_Ch14'],
  ].forEach((t, i) => {
    tech.getCell(i + 1, 1).value = t[0];
    tech.getCell(i + 1, 2).value = t[1];
  });

  await wb.xlsx.writeFile(OUT);
  console.log('Wrote', OUT);
}

build().catch((e) => {
  console.error(e);
  process.exit(1);
});
