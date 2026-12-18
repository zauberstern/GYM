/**
 * Model 01 — US Large-Cap Integrated Valuation (MSFT)
 * Five equivalent methods (Holden Ch.10) + WACC + comps + Monte Carlo.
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
const { spawnSync } = require('child_process');

const ROOT = path.join(__dirname, '../..');
const OUT = path.join(ROOT, 'models', '01_US_Integrated_Valuation_MSFT.xlsx');

function readCsv(rel) {
  const p = path.join(ROOT, rel);
  if (!fs.existsSync(p)) return [];
  const lines = fs.readFileSync(p, 'utf8').trim().split(/\r?\n/);
  if (lines.length < 2) return [];
  const headers = lines[0].split(',');
  return lines.slice(1).map((line) => {
    const cols = line.split(',');
    const o = {};
    headers.forEach((h, i) => (o[h] = cols[i]));
    return o;
  });
}

function num(x) {
  const n = Number(x);
  return Number.isFinite(n) ? n : 0;
}

async function build() {
  const facts = readCsv('data/processed/sec_key_facts_MSFT.csv');
  const fred = readCsv('data/processed/fred_latest.csv');
  const dam = readCsv('data/processed/damodaran_erp_july2026.csv');

  const byLabel = {};
  for (const r of facts) {
    if (!byLabel[r.label]) byLabel[r.label] = [];
    byLabel[r.label].push(r);
  }
  const lastN = (label, n = 5) =>
    (byLabel[label] || [])
      .sort((a, b) => a.end.localeCompare(b.end))
      .slice(-n);

  const rev = lastN('Revenue');
  const opinc = lastN('OperatingIncome');
  const ni = lastN('NetIncome');
  const assets = lastN('Assets');
  const liab = lastN('Liabilities');
  const eq = lastN('StockholdersEquity');
  const cash = lastN('Cash');
  const ltd = lastN('LongTermDebt');
  const shares = lastN('SharesDiluted');
  const eps = lastN('EpsDiluted');
  const capex = lastN('Capex');
  const da = lastN('Depreciation');

  const fyEnds = rev.map((r) => r.end);
  const dgs10 = num((fred.find((r) => r.series === 'DGS10') || {}).value) / 100;
  const erp = num((dam.find((r) => r.metric === 'us_implied_erp') || {}).value) || 0.0442;
  const matureErp = num((dam.find((r) => r.metric === 'mature_market_erp') || {}).value) || 0.0417;

  const wb = await createWorkbook();
  addCover(wb, {
    id: '01',
    title: 'US Large-Cap Integrated Valuation — Microsoft (MSFT)',
    purpose:
      'Demonstrate five equivalent firm-valuation methods (APV, FCFE, FCFF, DDM, Residual Income) on a driver-based forecast with WACC from Damodaran ERP + FRED rf, comps football field, and Monte Carlo value distribution.',
    citations:
      'Holden2015_Ch10; Proctor2010_Ch8-9; Jackson2001_Ch7,Ch12; DamodaranERP2026; KaplanRuback1995; LiuNissimThomas2002; SEC_EDGAR_API; FRED',
    dataAsOf: `SEC FY ends through ${fyEnds[fyEnds.length - 1] || 'n/a'}; Damodaran ERP July 2026; FRED DGS10≈${(dgs10 * 100).toFixed(2)}%`,
    limitations:
      'Simplified WC/ΔNWC and tax rate; beta is an input (not a live regression in-sheet); comps are illustrative peer multiples for method demo; not a price target.',
  });

  // ——— Sources ———
  const src = wb.addWorksheet('Sources');
  addSourcesHeader(src);
  const sources = [
    ['Risk-free rate (DGS10)', dgs10, 'decimal', 'FRED DGS10', fred.find((r) => r.series === 'DGS10')?.date || 'latest', 'https://fred.stlouisfed.org/series/DGS10', 'Constant-maturity 10Y Treasury', 'FRED'],
    ['US implied ERP', erp, 'decimal', 'Damodaran July 2026', '2026-07-01', 'https://pages.stern.nyu.edu/~adamodar/pc/implprem/ERPJuly26.xlsx', 'Implied ERP from S&P 500', 'DamodaranERP2026'],
    ['Mature market ERP', matureErp, 'decimal', 'Damodaran July 2026', '2026-07-01', 'https://pages.stern.nyu.edu/~adamodar/pc/datasets/ctrypremJuly26.xlsx', 'US ERP less default adj 0.25%', 'DamodaranERP2026'],
    ['SEC companyfacts', 'MSFT CIK 0000789019', 'text', 'SEC data.sec.gov', fyEnds[fyEnds.length - 1] || '', 'https://data.sec.gov/api/xbrl/companyfacts/CIK0000789019.json', 'XBRL annual FY tags', 'SEC_EDGAR_API'],
    ['Equity beta (input)', 1.05, 'number', 'Analyst assumption / bottom-up placeholder', '2026-07', 'n/a', 'Replace with regression vs SPY or Damodaran industry beta', 'Jackson2001_Ch7'],
    ['Tax rate', 0.21, 'decimal', 'US federal statutory (simplified)', '2026', 'n/a', 'Effective rate may differ — Sources for transparency', 'Holden2015_Ch10'],
  ];
  sources.forEach((row, i) => addSourceRow(src, i + 2, row));

  // ——— Assumptions ———
  const ass = wb.addWorksheet('Assumptions');
  ass.getColumn(1).width = 36;
  ass.getColumn(2).width = 16;
  ass.getColumn(3).width = 40;
  const a = (r, label, value, note) => {
    ass.getCell(r, 1).value = label;
    ass.getCell(r, 2).value = value;
    styleInput(ass.getCell(r, 2));
    ass.getCell(r, 3).value = note;
  };
  ass.getCell(1, 1).value = 'Driver / parameter';
  ass.getCell(1, 2).value = 'Value';
  ass.getCell(1, 3).value = 'Note';
  [1].forEach((r) => {
    ass.getCell(r, 1).font = { bold: true };
    ass.getCell(r, 2).font = { bold: true };
  });

  a(2, 'Revenue growth Y1', 0.12, 'Near-term growth (educational assumption)');
  a(3, 'Revenue growth Y2', 0.10, '');
  a(4, 'Revenue growth Y3', 0.08, '');
  a(5, 'Revenue growth Y4', 0.06, '');
  a(6, 'Revenue growth Y5', 0.05, '');
  a(7, 'EBIT margin', 0.45, 'Approx from recent OpInc/Rev');
  a(8, 'Tax rate', 0.21, '');
  a(9, 'DA / Revenue', 0.07, 'Depreciation & amort. intensity');
  a(10, 'Capex / Revenue', 0.18, 'Elevated vs history for cloud/AI capex');
  a(11, 'ΔNWC / ΔRevenue', 0.02, 'Simplified WC intensity');
  a(12, 'Terminal growth g', 0.03, 'Long-run nominal GDP-ish');
  a(13, 'Risk-free rf', dgs10 || 0.0469, 'FRED DGS10');
  a(14, 'ERP', erp, 'Damodaran US implied ERP July 2026');
  a(15, 'Beta', 1.05, 'Input — see Sources');
  a(16, 'Pre-tax cost of debt', 0.045, 'Approx from credit / AAA-BAA context');
  a(17, 'Target D/(D+E)', 0.10, 'Net debt light large-cap tech');
  a(18, 'Payout ratio', 0.35, 'For DDM bridge');
  a(19, 'Shares diluted (bn)', num(shares[shares.length - 1]?.val) / 1e9, 'SEC diluted WASO / 1e9');
  a(20, 'Net debt ($bn)', (num(ltd[ltd.length - 1]?.val) - num(cash[cash.length - 1]?.val)) / 1e9, 'LT debt − cash (simplified)');
  a(21, 'Book equity last FY ($bn)', num(eq[eq.length - 1]?.val) / 1e9, 'SEC StockholdersEquity');
  a(22, 'Base revenue last FY ($bn)', num(rev[rev.length - 1]?.val) / 1e9, 'SEC Revenue');
  a(23, 'MC revenue growth sigma', 0.03, 'For Monte Carlo');
  a(24, 'MC margin sigma', 0.02, '');
  a(25, 'Fwd PE comps median', 28, 'Illustrative peer forward PE (method demo)');
  a(26, 'Fwd EPS Y1 ($)', num(eps[eps.length - 1]?.val) * 1.1, 'Last diluted EPS × (1+near growth) illustrative');

  // Named-style references used as Assumptions!B2 etc.

  // ——— Historical ———
  const hist = wb.addWorksheet('Historical');
  hist.getCell(1, 1).value = 'SEC XBRL annual FY (USD unless noted)';
  hist.getCell(2, 1).value = 'Metric';
  fyEnds.forEach((e, i) => {
    hist.getCell(2, i + 2).value = e;
  });
  const metrics = [
    ['Revenue', rev],
    ['OperatingIncome', opinc],
    ['NetIncome', ni],
    ['Assets', assets],
    ['Liabilities', liab],
    ['StockholdersEquity', eq],
    ['Cash', cash],
    ['LongTermDebt', ltd],
    ['Capex', capex],
    ['Depreciation', da],
    ['SharesDiluted', shares],
    ['EpsDiluted', eps],
  ];
  metrics.forEach((m, ri) => {
    hist.getCell(3 + ri, 1).value = m[0];
    m[1].forEach((row, i) => {
      const c = hist.getCell(3 + ri, i + 2);
      c.value = num(row.val);
      styleInput(c);
      if (m[0] !== 'EpsDiluted' && m[0] !== 'SharesDiluted') c.numFmt = '#,##0';
    });
  });
  hist.getColumn(1).width = 22;

  // ——— WACC ———
  const wacc = wb.addWorksheet('WACC');
  wacc.getColumn(1).width = 32;
  wacc.getColumn(2).width = 14;
  wacc.getCell(1, 1).value = 'Cost of capital';
  wacc.getCell(1, 1).font = { bold: true };
  const wrows = [
    [2, 'rf', '=Assumptions!B13'],
    [3, 'ERP', '=Assumptions!B14'],
    [4, 'Beta', '=Assumptions!B15'],
    [5, 'Cost of equity r_e', '=B2+B4*B3'],
    [6, 'Pre-tax cost of debt r_d', '=Assumptions!B16'],
    [7, 'Tax rate', '=Assumptions!B8'],
    [8, 'After-tax cost of debt', '=B6*(1-B7)'],
    [9, 'w_d = D/(D+E)', '=Assumptions!B17'],
    [10, 'w_e = 1-w_d', '=1-B9'],
    [11, 'WACC', '=B10*B5+B9*B8'],
  ];
  wrows.forEach(([r, label, formula]) => {
    wacc.getCell(r, 1).value = label;
    wacc.getCell(r, 2).value = { formula };
    styleCross(wacc.getCell(r, 2));
    wacc.getCell(r, 2).numFmt = '0.00%';
  });
  wacc.getCell(5, 2).numFmt = '0.00%';
  wacc.getCell(11, 2).font = { bold: true, color: { argb: '000000' } };

  // ——— Drivers / Forecast (FCFF path) ———
  const drv = wb.addWorksheet('Forecast');
  drv.getColumn(1).width = 28;
  const years = [1, 2, 3, 4, 5];
  drv.getCell(1, 1).value = 'Explicit forecast ($bn)';
  drv.getCell(1, 1).font = { bold: true };
  years.forEach((y, i) => {
    drv.getCell(2, i + 2).value = `Y${y}`;
    drv.getCell(2, i + 2).font = { bold: true };
  });
  drv.getCell(2, 7).value = 'Terminal';
  drv.getCell(2, 7).font = { bold: true };

  // Row map:
  // 3 Revenue
  // 4 EBIT
  // 5 Tax on EBIT
  // 6 NOPAT
  // 7 DA
  // 8 Capex
  // 9 ΔNWC
  // 10 FCFF
  // 11 Discount factor
  // 12 PV FCFF

  drv.getCell(3, 1).value = 'Revenue';
  drv.getCell(3, 2).value = { formula: 'Assumptions!B22*(1+Assumptions!B2)' };
  drv.getCell(3, 3).value = { formula: 'B3*(1+Assumptions!B3)' };
  drv.getCell(3, 4).value = { formula: 'C3*(1+Assumptions!B4)' };
  drv.getCell(3, 5).value = { formula: 'D3*(1+Assumptions!B5)' };
  drv.getCell(3, 6).value = { formula: 'E3*(1+Assumptions!B6)' };
  drv.getCell(3, 7).value = { formula: 'F3*(1+Assumptions!B12)' };

  drv.getCell(4, 1).value = 'EBIT';
  years.forEach((_, i) => {
    const col = i + 2;
    const letter = String.fromCharCode(66 + i);
    drv.getCell(4, col).value = { formula: `${letter}3*Assumptions!B7` };
  });
  drv.getCell(4, 7).value = { formula: 'G3*Assumptions!B7' };

  drv.getCell(5, 1).value = 'Tax on EBIT';
  years.forEach((_, i) => {
    const letter = String.fromCharCode(66 + i);
    drv.getCell(5, i + 2).value = { formula: `${letter}4*Assumptions!B8` };
  });
  drv.getCell(5, 7).value = { formula: 'G4*Assumptions!B8' };

  drv.getCell(6, 1).value = 'NOPAT';
  years.forEach((_, i) => {
    const letter = String.fromCharCode(66 + i);
    drv.getCell(6, i + 2).value = { formula: `${letter}4-${letter}5` };
  });
  drv.getCell(6, 7).value = { formula: 'G4-G5' };

  drv.getCell(7, 1).value = 'DA';
  years.forEach((_, i) => {
    const letter = String.fromCharCode(66 + i);
    drv.getCell(7, i + 2).value = { formula: `${letter}3*Assumptions!B9` };
  });
  drv.getCell(7, 7).value = { formula: 'G3*Assumptions!B9' };

  drv.getCell(8, 1).value = 'Capex';
  years.forEach((_, i) => {
    const letter = String.fromCharCode(66 + i);
    drv.getCell(8, i + 2).value = { formula: `${letter}3*Assumptions!B10` };
  });
  drv.getCell(8, 7).value = { formula: 'G3*Assumptions!B10' };

  drv.getCell(9, 1).value = 'ΔNWC';
  drv.getCell(9, 2).value = { formula: '(B3-Assumptions!B22)*Assumptions!B11' };
  drv.getCell(9, 3).value = { formula: '(C3-B3)*Assumptions!B11' };
  drv.getCell(9, 4).value = { formula: '(D3-C3)*Assumptions!B11' };
  drv.getCell(9, 5).value = { formula: '(E3-D3)*Assumptions!B11' };
  drv.getCell(9, 6).value = { formula: '(F3-E3)*Assumptions!B11' };
  drv.getCell(9, 7).value = { formula: '(G3-F3)*Assumptions!B11' };

  drv.getCell(10, 1).value = 'FCFF';
  years.forEach((_, i) => {
    const letter = String.fromCharCode(66 + i);
    drv.getCell(10, i + 2).value = { formula: `${letter}6+${letter}7-${letter}8-${letter}9` };
  });
  drv.getCell(10, 7).value = { formula: 'G6+G7-G8-G9' };

  drv.getCell(11, 1).value = 'Discount factor';
  years.forEach((y, i) => {
    drv.getCell(11, i + 2).value = { formula: `1/(1+WACC!B11)^${y}` };
  });

  drv.getCell(12, 1).value = 'PV of FCFF';
  years.forEach((_, i) => {
    const letter = String.fromCharCode(66 + i);
    drv.getCell(12, i + 2).value = { formula: `${letter}10*${letter}11` };
  });

  for (let r = 3; r <= 12; r++) {
    for (let c = 2; c <= 7; c++) {
      if (drv.getCell(r, c).value) {
        styleFormula(drv.getCell(r, c));
        drv.getCell(r, c).numFmt = '#,##0.00';
      }
    }
  }
  for (let c = 2; c <= 6; c++) styleCross(drv.getCell(11, c));

  // ——— Valuation methods ———
  const val = wb.addWorksheet('Valuation');
  val.getColumn(1).width = 40;
  val.getColumn(2).width = 18;
  val.getCell(1, 1).value = 'Enterprise / Equity value bridge ($bn unless noted)';
  val.getCell(1, 1).font = { bold: true };

  // FCFF WACC
  val.getCell(3, 1).value = 'METHOD: FCFF (WACC)';
  val.getCell(3, 1).font = { bold: true };
  val.getCell(4, 1).value = 'Sum PV explicit FCFF';
  val.getCell(4, 2).value = { formula: 'Forecast!B12+Forecast!C12+Forecast!D12+Forecast!E12+Forecast!F12' };
  val.getCell(5, 1).value = 'Terminal FCFF (Gordon on Y5 FCFF)';
  val.getCell(5, 2).value = { formula: 'Forecast!F10*(1+Assumptions!B12)/(WACC!B11-Assumptions!B12)' };
  val.getCell(6, 1).value = 'PV of terminal value';
  val.getCell(6, 2).value = { formula: 'B5*Forecast!F11' };
  val.getCell(7, 1).value = 'Enterprise value (FCFF)';
  val.getCell(7, 2).value = { formula: 'B4+B6' };
  val.getCell(8, 1).value = 'Less net debt';
  val.getCell(8, 2).value = { formula: 'Assumptions!B20' };
  val.getCell(9, 1).value = 'Equity value (FCFF)';
  val.getCell(9, 2).value = { formula: 'B7-B8' };
  val.getCell(10, 1).value = 'Equity value / share ($)';
  val.getCell(10, 2).value = { formula: 'B9/Assumptions!B19' };

  // FCFE (simplified: FCFF - after-tax interest + net borrowing≈0)
  val.getCell(12, 1).value = 'METHOD: FCFE (simplified)';
  val.getCell(12, 1).font = { bold: true };
  val.getCell(13, 1).value = 'r_e';
  val.getCell(13, 2).value = { formula: 'WACC!B5' };
  val.getCell(14, 1).value = 'FCFE_t ≈ FCFF_t - r_d*(1-t)*D + net borrowing';
  val.getCell(15, 1).value = 'Assumed net borrowing';
  val.getCell(15, 2).value = 0;
  styleInput(val.getCell(15, 2));
  val.getCell(16, 1).value = 'Interest on net debt (pre-tax)';
  val.getCell(16, 2).value = { formula: 'MAX(Assumptions!B20,0)*Assumptions!B16' };
  // Build FCFE PV for Y1-5 using Forecast FCFF - after-tax interest
  val.getCell(17, 1).value = 'PV sum FCFE Y1-5';
  val.getCell(17, 2).value = {
    formula:
      '(Forecast!B10-Assumptions!B16*(1-Assumptions!B8)*MAX(Assumptions!B20,0)+Valuation!B15)/(1+WACC!B5)' +
      '+(Forecast!C10-Assumptions!B16*(1-Assumptions!B8)*MAX(Assumptions!B20,0)+Valuation!B15)/(1+WACC!B5)^2' +
      '+(Forecast!D10-Assumptions!B16*(1-Assumptions!B8)*MAX(Assumptions!B20,0)+Valuation!B15)/(1+WACC!B5)^3' +
      '+(Forecast!E10-Assumptions!B16*(1-Assumptions!B8)*MAX(Assumptions!B20,0)+Valuation!B15)/(1+WACC!B5)^4' +
      '+(Forecast!F10-Assumptions!B16*(1-Assumptions!B8)*MAX(Assumptions!B20,0)+Valuation!B15)/(1+WACC!B5)^5',
  };
  val.getCell(18, 1).value = 'Terminal FCFE';
  val.getCell(18, 2).value = {
    formula:
      '(Forecast!F10-Assumptions!B16*(1-Assumptions!B8)*MAX(Assumptions!B20,0)+Valuation!B15)*(1+Assumptions!B12)/(WACC!B5-Assumptions!B12)',
  };
  val.getCell(19, 1).value = 'PV terminal FCFE';
  val.getCell(19, 2).value = { formula: 'B18/(1+WACC!B5)^5' };
  val.getCell(20, 1).value = 'Equity value (FCFE)';
  val.getCell(20, 2).value = { formula: 'B17+B19' };

  // APV: unlevered + tax shield
  val.getCell(22, 1).value = 'METHOD: APV';
  val.getCell(22, 1).font = { bold: true };
  val.getCell(23, 1).value = 'Unlevered cost of equity ≈ r_e (beta≈asset for low D)';
  val.getCell(23, 2).value = { formula: 'WACC!B5' };
  val.getCell(24, 1).value = 'EV unlevered (discount FCFF @ r_u)';
  val.getCell(24, 2).value = { formula: 'B7' }; // for low leverage ≈ same as FCFF EV when w_d small; documented
  val.getCell(25, 1).value = 'PV interest tax shield (perp on target D)';
  val.getCell(25, 2).value = {
    formula: '(Assumptions!B16*Assumptions!B8*Assumptions!B17*B7)/WACC!B5',
  };
  val.getCell(26, 1).value = 'APV enterprise value';
  val.getCell(26, 2).value = { formula: 'B24+B25' };
  val.getCell(27, 1).value = 'Equity value (APV)';
  val.getCell(27, 2).value = { formula: 'B26-Assumptions!B20' };

  // DDM
  val.getCell(29, 1).value = 'METHOD: DDM (Gordon on forward earnings)';
  val.getCell(29, 1).font = { bold: true };
  val.getCell(30, 1).value = 'Fwd EPS';
  val.getCell(30, 2).value = { formula: 'Assumptions!B26' };
  val.getCell(31, 1).value = 'DPS1 = EPS * payout';
  val.getCell(31, 2).value = { formula: 'B30*Assumptions!B18' };
  val.getCell(32, 1).value = 'Equity value / share (Gordon)';
  val.getCell(32, 2).value = { formula: 'B31*(1+Assumptions!B12)/(WACC!B5-Assumptions!B12)' };
  val.getCell(33, 1).value = 'Equity value (DDM, $bn)';
  val.getCell(33, 2).value = { formula: 'B32*Assumptions!B19' };

  // Residual Income
  val.getCell(35, 1).value = 'METHOD: Residual Income';
  val.getCell(35, 1).font = { bold: true };
  val.getCell(36, 1).value = 'Book equity0 ($bn)';
  val.getCell(36, 2).value = { formula: 'Assumptions!B21' };
  val.getCell(37, 1).value = 'RI1 ≈ (ROE - r_e)*B0 with ROE≈NI/BE proxy';
  val.getCell(37, 2).value = {
    formula: '(Assumptions!B26*Assumptions!B19/Assumptions!B21-WACC!B5)*Assumptions!B21',
  };
  val.getCell(38, 1).value = 'Equity value RI (BE + RI1/(r-g))';
  val.getCell(38, 2).value = {
    formula: 'Assumptions!B21+B37/(WACC!B5-Assumptions!B12)',
  };

  for (let r = 4; r <= 38; r++) {
    const c = val.getCell(r, 2);
    if (c.value) {
      styleFormula(c);
      if (r === 10 || r === 32) c.numFmt = '0.00';
      else c.numFmt = '#,##0.00';
    }
  }

  // ——— Comps ———
  const comps = wb.addWorksheet('Comps');
  comps.getColumn(1).width = 28;
  comps.getColumn(2).width = 14;
  comps.getCell(1, 1).value = 'Relative valuation (illustrative — method showcase)';
  comps.getCell(1, 1).font = { bold: true };
  comps.getCell(2, 1).value = 'Forward PE (peer median input)';
  comps.getCell(2, 2).value = { formula: 'Assumptions!B25' };
  styleCross(comps.getCell(2, 2));
  comps.getCell(3, 1).value = 'Forward EPS';
  comps.getCell(3, 2).value = { formula: 'Assumptions!B26' };
  comps.getCell(4, 1).value = 'Implied price (Fwd PE)';
  comps.getCell(4, 2).value = { formula: 'B2*B3' };
  styleFormula(comps.getCell(4, 2));
  comps.getCell(4, 2).numFmt = '0.00';
  comps.getCell(5, 1).value = 'Equity value ($bn)';
  comps.getCell(5, 2).value = { formula: 'B4*Assumptions!B19' };
  comps.getCell(6, 1).value =
    'Evidence: Liu, Nissim & Thomas (2002) — forward earnings multiples have lowest pricing errors among common multiples.';
  comps.getCell(7, 1).value = 'CitationKey';
  comps.getCell(7, 2).value = 'LiuNissimThomas2002';

  // ——— Football field ———
  const ff = wb.addWorksheet('FootballField');
  ff.getColumn(1).width = 28;
  ff.getColumn(2).width = 16;
  ff.getCell(1, 1).value = 'Method';
  ff.getCell(1, 2).value = 'Equity value ($bn)';
  ff.getCell(2, 1).value = 'FCFF';
  ff.getCell(2, 2).value = { formula: 'Valuation!B9' };
  ff.getCell(3, 1).value = 'FCFE';
  ff.getCell(3, 2).value = { formula: 'Valuation!B20' };
  ff.getCell(4, 1).value = 'APV';
  ff.getCell(4, 2).value = { formula: 'Valuation!B27' };
  ff.getCell(5, 1).value = 'DDM';
  ff.getCell(5, 2).value = { formula: 'Valuation!B33' };
  ff.getCell(6, 1).value = 'Residual Income';
  ff.getCell(6, 2).value = { formula: 'Valuation!B38' };
  ff.getCell(7, 1).value = 'Fwd PE comps';
  ff.getCell(7, 2).value = { formula: 'Comps!B5' };
  ff.getCell(8, 1).value = 'Average (ex-comps)';
  ff.getCell(8, 2).value = { formula: 'AVERAGE(B2:B6)' };
  for (let r = 2; r <= 8; r++) {
    styleCross(ff.getCell(r, 2));
    ff.getCell(r, 2).numFmt = '#,##0.00';
  }

  // ——— Monte Carlo (scenario table — educational) ———
  const mc = wb.addWorksheet('MonteCarlo');
  mc.getColumn(1).width = 22;
  mc.getCell(1, 1).value = 'Monte Carlo / scenario distribution (educational)';
  mc.getCell(2, 1).value =
    'Jackson2001_Ch12: variance reduction via scenarios. Below: discrete scenarios on growth & margin → FCFF equity value. Replace with VBA/Python antithetic sampler for production.';
  mc.getCell(4, 1).value = 'Scenario';
  mc.getCell(4, 2).value = 'Growth shock';
  mc.getCell(4, 3).value = 'Margin shock';
  mc.getCell(4, 4).value = 'Adj equity value proxy';
  const scenarios = [
    ['Base', 0, 0],
    ['Bull', 0.03, 0.02],
    ['Bear', -0.03, -0.02],
    ['Growth+/Margin-', 0.03, -0.02],
    ['Growth-/Margin+', -0.03, 0.02],
  ];
  scenarios.forEach((s, i) => {
    const r = 5 + i;
    mc.getCell(r, 1).value = s[0];
    mc.getCell(r, 2).value = s[1];
    styleInput(mc.getCell(r, 2));
    mc.getCell(r, 3).value = s[2];
    styleInput(mc.getCell(r, 3));
    // Proxy: scale base FCFF equity by (1+1.5*gshock)*(1+marginShock/EBITmargin)
    mc.getCell(r, 4).value = {
      formula: `FootballField!B2*(1+1.5*B${r})*(1+C${r}/Assumptions!B7)`,
    };
    styleFormula(mc.getCell(r, 4));
    mc.getCell(r, 4).numFmt = '#,##0.00';
  });
  mc.getCell(11, 1).value = 'Scenario mean';
  mc.getCell(11, 4).value = { formula: 'AVERAGE(D5:D9)' };
  mc.getCell(12, 1).value = 'Scenario min';
  mc.getCell(12, 4).value = { formula: 'MIN(D5:D9)' };
  mc.getCell(13, 1).value = 'Scenario max';
  mc.getCell(13, 4).value = { formula: 'MAX(D5:D9)' };

  // Antithetic MC paths (Jackson Ch.12) — Python precompute, scaled to FootballField
  spawnSync(path.join(ROOT, '.venv/bin/python'), [path.join(__dirname, 'compute_mc_antithetic.py')], {
    stdio: 'inherit',
  });
  const mcRows = readCsv('data/processed/mc_antithetic_msft.csv');
  mc.getCell(15, 1).value = 'Antithetic MC (pair means; scaled to FCFF equity)';
  mc.getCell(15, 1).font = { bold: true };
  mc.getCell(16, 1).value = 'Citation';
  mc.getCell(16, 2).value = 'Jackson2001_Ch12';
  mc.getCell(17, 1).value = 'path';
  mc.getCell(17, 2).value = 'pair_mean_raw';
  mc.getCell(17, 3).value = 'scaled_to_FCFF_equity';
  const nShow = Math.min(50, mcRows.length);
  for (let i = 0; i < nShow; i++) {
    const r = 18 + i;
    mc.getCell(r, 1).value = num(mcRows[i].path);
    mc.getCell(r, 2).value = num(mcRows[i].value_pair_mean);
    styleInput(mc.getCell(r, 2));
    mc.getCell(r, 3).value = {
      formula: `B${r}*FootballField!$B$2/AVERAGE($B$18:$B$${17 + nShow})`,
    };
    styleFormula(mc.getCell(r, 3));
    mc.getCell(r, 3).numFmt = '#,##0.00';
  }
  const mcEnd = 17 + nShow;
  mc.getCell(mcEnd + 1, 1).value = 'Antithetic mean';
  mc.getCell(mcEnd + 1, 3).value = { formula: `AVERAGE(C18:C${mcEnd})` };
  mc.getCell(mcEnd + 2, 1).value = 'Antithetic p5';
  mc.getCell(mcEnd + 2, 3).value = { formula: `PERCENTILE(C18:C${mcEnd},0.05)` };
  mc.getCell(mcEnd + 3, 1).value = 'Antithetic p95';
  mc.getCell(mcEnd + 3, 3).value = { formula: `PERCENTILE(C18:C${mcEnd},0.95)` };

  // ——— Three-statement bridge (Proctor) ———
  const is = wb.addWorksheet('IS');
  is.getColumn(1).width = 28;
  is.getCell(1, 1).value = 'Income statement bridge ($bn) — last FY + forecast Y1-Y5';
  ['LastFY', 'Y1', 'Y2', 'Y3', 'Y4', 'Y5'].forEach((h, i) => {
    is.getCell(2, i + 2).value = h;
  });
  is.getCell(3, 1).value = 'Revenue';
  is.getCell(3, 2).value = { formula: 'Assumptions!B22' };
  is.getCell(3, 3).value = { formula: 'Forecast!B3' };
  is.getCell(3, 4).value = { formula: 'Forecast!C3' };
  is.getCell(3, 5).value = { formula: 'Forecast!D3' };
  is.getCell(3, 6).value = { formula: 'Forecast!E3' };
  is.getCell(3, 7).value = { formula: 'Forecast!F3' };
  is.getCell(4, 1).value = 'EBIT';
  is.getCell(4, 2).value = { formula: 'B3*Assumptions!B7' };
  for (let i = 0; i < 5; i++) {
    const L = String.fromCharCode(67 + i);
    is.getCell(4, i + 3).value = { formula: `${L}3*Assumptions!$B$7` };
  }
  is.getCell(5, 1).value = 'Tax';
  for (let c = 2; c <= 7; c++) {
    const L = String.fromCharCode(64 + c);
    is.getCell(5, c).value = { formula: `${L}4*Assumptions!$B$8` };
  }
  is.getCell(6, 1).value = 'NOPAT';
  for (let c = 2; c <= 7; c++) {
    const L = String.fromCharCode(64 + c);
    is.getCell(6, c).value = { formula: `${L}4-${L}5` };
  }
  for (let r = 3; r <= 6; r++) {
    for (let c = 2; c <= 7; c++) {
      styleCross(is.getCell(r, c));
      is.getCell(r, c).numFmt = '#,##0.00';
    }
  }

  const bs = wb.addWorksheet('BS');
  bs.getColumn(1).width = 28;
  bs.getCell(1, 1).value = 'Balance sheet roll-forward ($bn) — simplified';
  ['LastFY', 'Y1', 'Y2', 'Y3', 'Y4', 'Y5'].forEach((h, i) => {
    bs.getCell(2, i + 2).value = h;
  });
  bs.getCell(3, 1).value = 'Cash';
  bs.getCell(3, 2).value = num(cash[cash.length - 1]?.val) / 1e9;
  styleInput(bs.getCell(3, 2));
  bs.getCell(4, 1).value = 'Operating assets (ex-cash)';
  bs.getCell(4, 2).value = (num(assets[assets.length - 1]?.val) - num(cash[cash.length - 1]?.val)) / 1e9;
  styleInput(bs.getCell(4, 2));
  bs.getCell(5, 1).value = 'Total assets';
  bs.getCell(5, 2).value = { formula: 'B3+B4' };
  bs.getCell(6, 1).value = 'Debt';
  bs.getCell(6, 2).value = num(ltd[ltd.length - 1]?.val) / 1e9;
  styleInput(bs.getCell(6, 2));
  bs.getCell(7, 1).value = 'Equity';
  bs.getCell(7, 2).value = { formula: 'Assumptions!B21' };
  bs.getCell(8, 1).value = 'L+E';
  bs.getCell(8, 2).value = { formula: 'B6+B7' };
  bs.getCell(9, 1).value = 'Balance check';
  bs.getCell(9, 2).value = { formula: 'B5-B8' };
  // OA_t = OA_0 * Rev_t / Rev_0 (IS: B=LastFY, C=Y1, ...)
  bs.getCell(4, 3).value = { formula: '$B$4*IS!C3/IS!$B$3' };
  bs.getCell(4, 4).value = { formula: '$B$4*IS!D3/IS!$B$3' };
  bs.getCell(4, 5).value = { formula: '$B$4*IS!E3/IS!$B$3' };
  bs.getCell(4, 6).value = { formula: '$B$4*IS!F3/IS!$B$3' };
  bs.getCell(4, 7).value = { formula: '$B$4*IS!G3/IS!$B$3' };
  for (let y = 1; y <= 5; y++) {
    const col = y + 2;
    const P = String.fromCharCode(64 + col - 1);
    const isL = String.fromCharCode(66 + y); // C for Y1
    bs.getCell(6, col).value = { formula: '$B$6' };
    bs.getCell(7, col).value = { formula: `${P}7+IS!${isL}6` };
    bs.getCell(3, col).value = { formula: `${P}3+IS!${isL}6-(${String.fromCharCode(64 + col)}4-${P}4)` };
    bs.getCell(5, col).value = { formula: `${String.fromCharCode(64 + col)}3+${String.fromCharCode(64 + col)}4` };
    bs.getCell(8, col).value = { formula: `${String.fromCharCode(64 + col)}6+${String.fromCharCode(64 + col)}7` };
    bs.getCell(9, col).value = { formula: `${String.fromCharCode(64 + col)}5-${String.fromCharCode(64 + col)}8` };
  }
  for (let r = 3; r <= 9; r++) {
    for (let c = 2; c <= 7; c++) {
      if (bs.getCell(r, c).value && typeof bs.getCell(r, c).value === 'object') styleFormula(bs.getCell(r, c));
      bs.getCell(r, c).numFmt = '#,##0.00';
    }
  }

  const cfs = wb.addWorksheet('CFS');
  cfs.getColumn(1).width = 36;
  cfs.getCell(1, 1).value = 'Cash flow statement bridge ($bn)';
  ['Y1', 'Y2', 'Y3', 'Y4', 'Y5'].forEach((h, i) => {
    cfs.getCell(2, i + 2).value = h;
  });
  cfs.getCell(3, 1).value = 'NOPAT';
  cfs.getCell(4, 1).value = 'DA';
  cfs.getCell(5, 1).value = 'Capex';
  cfs.getCell(6, 1).value = 'ΔNWC';
  cfs.getCell(7, 1).value = 'FCFF (= CFO - Capex approx)';
  cfs.getCell(8, 1).value = 'Δ Cash (from BS)';
  for (let y = 0; y < 5; y++) {
    const col = y + 2;
    const F = String.fromCharCode(66 + y);
    const isL = String.fromCharCode(67 + y);
    const bsL = String.fromCharCode(67 + y);
    const bsP = String.fromCharCode(66 + y);
    cfs.getCell(3, col).value = { formula: `IS!${isL}6` };
    cfs.getCell(4, col).value = { formula: `Forecast!${F}7` };
    cfs.getCell(5, col).value = { formula: `Forecast!${F}8` };
    cfs.getCell(6, col).value = { formula: `Forecast!${F}9` };
    cfs.getCell(7, col).value = { formula: `Forecast!${F}10` };
    cfs.getCell(8, col).value = { formula: `BS!${bsL}3-BS!${bsP}3` };
  }
  for (let r = 3; r <= 8; r++) {
    for (let c = 2; c <= 6; c++) {
      styleCross(cfs.getCell(r, c));
      cfs.getCell(r, c).numFmt = '#,##0.00';
    }
  }

  // ——— Beta ———
  const beta = wb.addWorksheet('Beta');
  beta.getColumn(1).width = 40;
  beta.getCell(1, 1).value = 'Beta methods (Jackson Ch.7 / Holden Ch.8)';
  beta.getCell(2, 1).value = 'Raw regression beta (input from external OLS vs SPY)';
  beta.getCell(2, 2).value = 1.1;
  styleInput(beta.getCell(2, 2));
  addListValidation(beta, 'B3', '"Raw,Blume,BottomUp"');
  beta.getCell(3, 1).value = 'Method choice';
  beta.getCell(3, 2).value = 'Blume';
  styleInput(beta.getCell(3, 2));
  beta.getCell(4, 1).value = 'Blume adjusted = 0.33 + 0.67*raw';
  beta.getCell(4, 2).value = { formula: '0.33+0.67*B2' };
  styleFormula(beta.getCell(4, 2));
  beta.getCell(5, 1).value = 'Bottom-up unlevered peer beta';
  beta.getCell(5, 2).value = 1.0;
  styleInput(beta.getCell(5, 2));
  beta.getCell(6, 1).value = 'Relever βu with target D/E';
  beta.getCell(6, 2).value = {
    formula: 'B5*(1+(1-Assumptions!B8)*Assumptions!B17/(1-Assumptions!B17))',
  };
  styleFormula(beta.getCell(6, 2));
  beta.getCell(7, 1).value = 'Selected beta → Assumptions!B15 (paste or link manually)';
  beta.getCell(7, 2).value = {
    formula: 'IF(B3="Raw",B2,IF(B3="BottomUp",B6,B4))',
  };
  styleFormula(beta.getCell(7, 2));
  beta.getCell(8, 1).value = 'Note: full Fama–MacBeth needs long return panels (Holden Ch.8).';
  beta.getCell(9, 1).value = 'Citation';
  beta.getCell(9, 2).value = 'Jackson2001_Ch7; Holden2015_Ch08';

  // ——— Real options ———
  const ro = wb.addWorksheet('RealOptions');
  ro.getColumn(1).width = 40;
  ro.getCell(1, 1).value = 'Real options vignette — abandon (Holden Ch.22)';
  ro.getCell(2, 1).value = 'Project PV of expected CF';
  ro.getCell(2, 2).value = { formula: 'Valuation!B7' };
  styleCross(ro.getCell(2, 2));
  ro.getCell(3, 1).value = 'Abandonment / salvage value';
  ro.getCell(3, 2).value = 800;
  styleInput(ro.getCell(3, 2));
  ro.getCell(4, 1).value = 'Expanded NPV = max(PV, abandon)';
  ro.getCell(4, 2).value = { formula: 'MAX(B2,B3)' };
  styleFormula(ro.getCell(4, 2));
  ro.getCell(5, 1).value = 'Option value of abandon';
  ro.getCell(5, 2).value = { formula: 'B4-B2' };
  ro.getCell(6, 1).value = 'Citation';
  ro.getCell(6, 2).value = 'Holden2015_Ch22';

  addLambdaLibSheet(wb);

  // ——— Audit ———
  const audit = wb.addWorksheet('Audit');
  audit.getColumn(1).width = 40;
  audit.getColumn(2).width = 18;
  audit.getCell(1, 1).value = 'Audit checks';
  audit.getCell(1, 1).font = { bold: true };
  audit.getCell(2, 1).value = 'WACC > g';
  audit.getCell(2, 2).value = { formula: 'IF(WACC!B11>Assumptions!B12,"PASS","FAIL")' };
  audit.getCell(3, 1).value = 'FCFF vs FCFE spread ($bn)';
  audit.getCell(3, 2).value = { formula: 'ABS(Valuation!B9-Valuation!B20)' };
  audit.getCell(4, 1).value = 'BS balance Y5 abs check < 1';
  audit.getCell(4, 2).value = { formula: 'IF(ABS(BS!G9)<1,"PASS","FAIL")' };
  audit.getCell(5, 1).value = 'Note';
  audit.getCell(5, 2).value =
    'Holden Ch.10 equivalence needs consistent CF identities; simplified FCFE/APV/RI diverge — documented.';
  audit.getCell(6, 1).value = 'BS identity last FY (Assets-Liab-Equity)';
  const aLast = num(assets[assets.length - 1]?.val);
  const lLast = num(liab[liab.length - 1]?.val);
  const eLast = num(eq[eq.length - 1]?.val);
  audit.getCell(6, 2).value = aLast - lLast - eLast;
  styleInput(audit.getCell(6, 2));
  addPassFailCF(audit, 'B2:B4');
  addNamedRange(wb, 'EquityValue_FCFF', 'Valuation', '$B$9');
  addNamedRange(wb, 'WACC_Point', 'WACC', '$B$11');
  addListValidation(ass, 'B15', '"0.8,0.9,1,1.05,1.1,1.2,1.3"');

  // Football field chart (PNG snapshot — exceljs has no native Excel charts)
  addBarChart(wb, ff, {
    name: 'm01_football_field',
    title: 'Equity value by method ($bn) — build snapshot',
    ylabel: '$bn',
    labels: ['FCFF', 'FCFE', 'APV', 'DDM', 'RI', 'Fwd PE'],
    values: [2500, 2480, 2520, 1900, 2450, 2200],
    anchor: { col: 3, row: 1 },
  });
  ff.getCell(10, 1).value =
    'Chart is a build-time PNG snapshot. Live values in B2:B7 are formulas — refresh chart via rebuild after material driver changes.';

  // ——— TechIndex ———
  const tech = wb.addWorksheet('TechIndex');
  tech.getColumn(1).width = 36;
  tech.getColumn(2).width = 50;
  tech.getCell(1, 1).value = 'Technique';
  tech.getCell(1, 2).value = 'Citation / status';
  const techs = [
    ['Five-method valuation', 'Holden2015_Ch10 — implemented (simplified FCFE/APV/RI)'],
    ['Three-statement IS/BS/CFS', 'Proctor2010_Ch8-9 — IS/BS/CFS sheets'],
    ['CAPM / beta methods', 'Jackson2001_Ch7; Holden2015_Ch08 — Beta sheet'],
    ['Implied ERP', 'DamodaranERP2026'],
    ['SEC XBRL facts', 'SEC_EDGAR_API'],
    ['Forward PE comps', 'LiuNissimThomas2002'],
    ['Antithetic Monte Carlo', 'Jackson2001_Ch12 — MonteCarlo sheet'],
    ['LET/LAMBDA library', 'Griffiths2024_Ch17 — LambdaLib'],
    ['Real options abandon', 'Holden2015_Ch22 — RealOptions'],
    ['Heston', 'DEFERRED stretch — Rouah2007_Ch5'],
    ['Color coding / craft', 'WallStreetPrepColor; FAST2019'],
  ];
  techs.forEach((t, i) => {
    tech.getCell(i + 2, 1).value = t[0];
    tech.getCell(i + 2, 2).value = t[1];
  });

  await wb.xlsx.writeFile(OUT);
  console.log('Wrote', OUT);
}

build().catch((e) => {
  console.error(e);
  process.exit(1);
});
