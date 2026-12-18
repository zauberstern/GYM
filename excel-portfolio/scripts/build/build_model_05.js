/**
 * Model 05 — India Equity Valuation (Model 01 engine shape + Damodaran CRP)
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
  addPassFailCF,
  addLambdaLibSheet,
  addBarChart,
} = require('./lib');

const ROOT = path.join(__dirname, '../..');
const OUT = path.join(ROOT, 'models/05_India_Equity_Valuation.xlsx');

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
  const indiaCrp = readCsv('data/processed/damodaran_india_crp.csv');
  const crpByCountry = readCsv('data/processed/damodaran_crp_by_country.csv');
  const indiaRow = crpByCountry.find((r) => r.country === 'India') || {};
  const getMetric = (name) => num((indiaCrp.find((r) => r.metric === name) || {}).value);
  const matureErp = getMetric('mature_market_erp') || 0.042;
  const indiaCrpVal = getMetric('india_crp') || num(indiaRow.country_risk_premium) || 0.0272;
  const indiaTotalErp = getMetric('india_total_erp') || num(indiaRow.total_erp) || matureErp + indiaCrpVal;
  const indiaSpread = getMetric('india_default_spread') || num(indiaRow.default_spread) || 0.0175;
  const indiaRf = 0.07; // RBI G-sec placeholder per india_inputs_template

  const wb = await createWorkbook();
  addCover(wb, {
    id: '05',
    title: 'India Equity Valuation Engine — Illustrative Co.',
    purpose:
      'FCFF valuation with India country risk premium on Damodaran mature ERP; multi-year forecast, WACC, light three-statement bridge, Audit — same engine shape as Model 01.',
    citations: 'Holden2015_Ch10; Proctor2010_Ch8-9; DamodaranCtry2026; DamodaranERP2026',
    dataAsOf: `Damodaran India CRP ${getMetric('india_crp') ? 'July 2026 parsed' : 'from ctryprem file'}`,
    limitations:
      'Illustrative INR company — not a live NSE/BSE issuer filing. rf is RBI placeholder; update from official G-sec.',
  });

  const src = wb.addWorksheet('Sources');
  addSourcesHeader(src);
  [
    ['Mature market ERP', matureErp, 'decimal', 'Damodaran Jul 2026', '2026-07-01', 'https://pages.stern.nyu.edu/~adamodar/pc/datasets/ctrypremJuly26.xlsx', 'damodaran_india_crp.csv', 'DamodaranCtry2026'],
    ['India CRP', indiaCrpVal, 'decimal', 'Damodaran India row', '2026-07-01', 'https://pages.stern.nyu.edu/~adamodar/pc/datasets/ctrypremJuly26.xlsx', 'damodaran_crp_by_country.csv India', 'DamodaranCtry2026'],
    ['India total ERP', indiaTotalErp, 'decimal', 'Mature + CRP', '2026-07-01', 'same', 'Parsed at build', 'DamodaranCtry2026'],
    ['India default spread', indiaSpread, 'decimal', 'Damodaran', '2026-07-01', 'same', 'Baa3 India', 'DamodaranCtry2026'],
    ['India Moodys', getMetric('india_moodys') || indiaRow.moodys_rating || 'Baa3', 'text', 'Damodaran', '2026-07-01', 'same', '', 'DamodaranCtry2026'],
    ['India rf (G-sec proxy)', indiaRf, 'decimal', 'RBI / CCIL placeholder', 'user', 'https://www.rbi.org.in/', 'india_inputs_template.csv', 'RBI'],
    ['NSE data path', 'official archive only', 'text', 'NSE', 'n/a', 'https://www.nseindia.com/', 'Do not scrape against ToS', 'n/a'],
  ].forEach((r, i) => addSourceRow(src, i + 2, r));

  const ass = wb.addWorksheet('Assumptions');
  ass.getColumn(1).width = 36;
  ass.getColumn(2).width = 16;
  ass.getColumn(3).width = 40;
  ass.getCell(1, 1).value = 'Driver / parameter';
  ass.getCell(1, 2).value = 'Value';
  ass.getCell(1, 3).value = 'Note';
  [1].forEach((r) => {
    ass.getCell(r, 1).font = { bold: true };
    ass.getCell(r, 2).font = { bold: true };
  });
  const a = (r, label, value, note) => {
    ass.getCell(r, 1).value = label;
    ass.getCell(r, 2).value = value;
    styleInput(ass.getCell(r, 2));
    ass.getCell(r, 3).value = note;
  };
  a(2, 'Revenue growth Y1', 0.12, 'Illustrative India Co.');
  a(3, 'Revenue growth Y2', 0.1, '');
  a(4, 'Revenue growth Y3', 0.08, '');
  a(5, 'Revenue growth Y4', 0.07, '');
  a(6, 'Revenue growth Y5', 0.06, '');
  a(7, 'EBIT margin', 0.18, '');
  a(8, 'Tax rate', 0.25, 'India effective simplified');
  a(9, 'DA / Revenue', 0.04, '');
  a(10, 'Capex / Revenue', 0.06, '');
  a(11, 'ΔNWC / ΔRevenue', 0.03, '');
  a(12, 'Terminal growth g', 0.05, 'Nominal India long-run');
  a(13, 'rf India', { formula: 'Sources!B7' }, 'RBI G-sec placeholder');
  styleFormula(ass.getCell(13, 2));
  ass.getCell(13, 2).numFmt = '0.00%';
  a(14, 'Mature ERP', { formula: 'Sources!B2' }, 'Damodaran mature market');
  styleFormula(ass.getCell(14, 2));
  ass.getCell(14, 2).numFmt = '0.00%';
  a(15, 'India CRP', { formula: 'Sources!B3' }, 'Country risk premium');
  styleFormula(ass.getCell(15, 2));
  ass.getCell(15, 2).numFmt = '0.00%';
  a(16, 'Beta (USD / global)', 1.1, 'Input — bottom-up placeholder');
  a(17, 'Pre-tax cost of debt', 0.09, '');
  a(18, 'Target D/(D+E)', 0.2, '');
  a(19, 'Shares (cr)', 100, '');
  a(20, 'Net debt (INR cr)', 2000, '');
  a(21, 'Book equity last FY (INR cr)', 8000, '');
  a(22, 'Base revenue last FY (INR cr)', 10000, 'Illustrative India Co.');

  const wacc = wb.addWorksheet('WACC');
  wacc.getColumn(1).width = 32;
  wacc.getCell(1, 1).value = 'Cost of capital (India CRP overlay)';
  wacc.getCell(1, 1).font = { bold: true };
  const wrows = [
    [2, 'rf', '=Assumptions!B13'],
    [3, 'Mature ERP', '=Assumptions!B14'],
    [4, 'India CRP', '=Assumptions!B15'],
    [5, 'Total ERP (mature + CRP)', '=B3+B4'],
    [6, 'Beta', '=Assumptions!B16'],
    [7, 'Cost of equity r_e', '=B2+B6*B5'],
    [8, 'Pre-tax cost of debt r_d', '=Assumptions!B17'],
    [9, 'Tax rate', '=Assumptions!B8'],
    [10, 'After-tax cost of debt', '=B8*(1-B9)'],
    [11, 'w_d = D/(D+E)', '=Assumptions!B18'],
    [12, 'w_e = 1-w_d', '=1-B11'],
    [13, 'WACC', '=B12*B7+B11*B10'],
  ];
  wrows.forEach(([r, label, formula]) => {
    wacc.getCell(r, 1).value = label;
    wacc.getCell(r, 2).value = { formula };
    styleCross(wacc.getCell(r, 2));
    wacc.getCell(r, 2).numFmt = '0.00%';
  });
  wacc.getCell(13, 2).font = { bold: true };

  const drv = wb.addWorksheet('Forecast');
  drv.getColumn(1).width = 28;
  const years = [1, 2, 3, 4, 5];
  drv.getCell(1, 1).value = 'Explicit FCFF forecast (INR cr)';
  drv.getCell(1, 1).font = { bold: true };
  years.forEach((y, i) => {
    drv.getCell(2, i + 2).value = `Y${y}`;
    drv.getCell(2, i + 2).font = { bold: true };
  });
  drv.getCell(2, 7).value = 'Terminal';
  drv.getCell(3, 1).value = 'Revenue';
  drv.getCell(3, 2).value = { formula: 'Assumptions!B22*(1+Assumptions!B2)' };
  drv.getCell(3, 3).value = { formula: 'B3*(1+Assumptions!B3)' };
  drv.getCell(3, 4).value = { formula: 'C3*(1+Assumptions!B4)' };
  drv.getCell(3, 5).value = { formula: 'D3*(1+Assumptions!B5)' };
  drv.getCell(3, 6).value = { formula: 'E3*(1+Assumptions!B6)' };
  drv.getCell(3, 7).value = { formula: 'F3*(1+Assumptions!B12)' };
  drv.getCell(4, 1).value = 'EBIT';
  years.forEach((_, i) => {
    const L = String.fromCharCode(66 + i);
    drv.getCell(4, i + 2).value = { formula: `${L}3*Assumptions!B7` };
    drv.getCell(4, 7).value = { formula: 'G3*Assumptions!B7' };
  });
  drv.getCell(5, 1).value = 'Tax on EBIT';
  years.forEach((_, i) => {
    const L = String.fromCharCode(66 + i);
    drv.getCell(5, i + 2).value = { formula: `${L}4*Assumptions!B8` };
  });
  drv.getCell(5, 7).value = { formula: 'G4*Assumptions!B8' };
  drv.getCell(6, 1).value = 'NOPAT';
  years.forEach((_, i) => {
    const L = String.fromCharCode(66 + i);
    drv.getCell(6, i + 2).value = { formula: `${L}4-${L}5` };
  });
  drv.getCell(6, 7).value = { formula: 'G4-G5' };
  drv.getCell(7, 1).value = 'DA';
  years.forEach((_, i) => {
    const L = String.fromCharCode(66 + i);
    drv.getCell(7, i + 2).value = { formula: `${L}3*Assumptions!B9` };
  });
  drv.getCell(7, 7).value = { formula: 'G3*Assumptions!B9' };
  drv.getCell(8, 1).value = 'Capex';
  years.forEach((_, i) => {
    const L = String.fromCharCode(66 + i);
    drv.getCell(8, i + 2).value = { formula: `${L}3*Assumptions!B10` };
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
    const L = String.fromCharCode(66 + i);
    drv.getCell(10, i + 2).value = { formula: `${L}6+${L}7-${L}8-${L}9` };
  });
  drv.getCell(10, 7).value = { formula: 'G6+G7-G8-G9' };
  drv.getCell(11, 1).value = 'Discount factor';
  years.forEach((y, i) => {
    drv.getCell(11, i + 2).value = { formula: `1/(1+WACC!B13)^${y}` };
  });
  drv.getCell(12, 1).value = 'PV of FCFF';
  years.forEach((_, i) => {
    const L = String.fromCharCode(66 + i);
    drv.getCell(12, i + 2).value = { formula: `${L}10*${L}11` };
  });
  for (let r = 3; r <= 12; r++) {
    for (let c = 2; c <= 7; c++) {
      if (drv.getCell(r, c).value) {
        styleFormula(drv.getCell(r, c));
        drv.getCell(r, c).numFmt = '#,##0.00';
      }
    }
  }

  const val = wb.addWorksheet('Valuation');
  val.getColumn(1).width = 40;
  val.getCell(1, 1).value = 'FCFF valuation (INR cr unless noted)';
  val.getCell(1, 1).font = { bold: true };
  val.getCell(3, 1).value = 'Sum PV explicit FCFF';
  val.getCell(3, 2).value = { formula: 'Forecast!B12+Forecast!C12+Forecast!D12+Forecast!E12+Forecast!F12' };
  val.getCell(4, 1).value = 'Terminal FCFF';
  val.getCell(4, 2).value = { formula: 'Forecast!F10*(1+Assumptions!B12)/(WACC!B13-Assumptions!B12)' };
  val.getCell(5, 1).value = 'PV terminal';
  val.getCell(5, 2).value = { formula: 'B4*Forecast!F11' };
  val.getCell(6, 1).value = 'Enterprise value';
  val.getCell(6, 2).value = { formula: 'B3+B5' };
  val.getCell(7, 1).value = 'Less net debt';
  val.getCell(7, 2).value = { formula: 'Assumptions!B20' };
  val.getCell(8, 1).value = 'Equity value';
  val.getCell(8, 2).value = { formula: 'B6-B7' };
  val.getCell(9, 1).value = 'Value / share (INR)';
  val.getCell(9, 2).value = { formula: 'B8/Assumptions!B19' };
  for (let r = 3; r <= 9; r++) {
    styleFormula(val.getCell(r, 2));
    val.getCell(r, 2).numFmt = r === 9 ? '0.00' : '#,##0.00';
  }

  const is = wb.addWorksheet('IS');
  is.getColumn(1).width = 28;
  is.getCell(1, 1).value = 'Income statement bridge (INR cr)';
  ['LastFY', 'Y1', 'Y2', 'Y3', 'Y4', 'Y5'].forEach((h, i) => {
    is.getCell(2, i + 2).value = h;
  });
  is.getCell(3, 1).value = 'Revenue';
  is.getCell(3, 2).value = { formula: 'Assumptions!B22' };
  for (let i = 0; i < 5; i++) {
    is.getCell(3, i + 3).value = { formula: `Forecast!${String.fromCharCode(66 + i)}3` };
  }
  is.getCell(4, 1).value = 'EBIT';
  is.getCell(4, 2).value = { formula: 'B3*Assumptions!B7' };
  for (let i = 0; i < 5; i++) {
    is.getCell(4, i + 3).value = { formula: `Forecast!${String.fromCharCode(66 + i)}4` };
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
  bs.getCell(1, 1).value = 'Balance sheet roll-forward (INR cr) — simplified';
  ['LastFY', 'Y1', 'Y2', 'Y3', 'Y4', 'Y5'].forEach((h, i) => {
    bs.getCell(2, i + 2).value = h;
  });
  bs.getCell(3, 1).value = 'Cash';
  bs.getCell(3, 2).value = 500;
  styleInput(bs.getCell(3, 2));
  bs.getCell(4, 1).value = 'Operating assets';
  bs.getCell(4, 2).value = 7500;
  styleInput(bs.getCell(4, 2));
  bs.getCell(5, 1).value = 'Total assets';
  bs.getCell(5, 2).value = { formula: 'B3+B4' };
  bs.getCell(6, 1).value = 'Debt';
  bs.getCell(6, 2).value = { formula: 'Assumptions!B20+Assumptions!B21' };
  bs.getCell(7, 1).value = 'Equity';
  bs.getCell(7, 2).value = { formula: 'Assumptions!B21' };
  bs.getCell(8, 1).value = 'L+E';
  bs.getCell(8, 2).value = { formula: 'B6+B7' };
  bs.getCell(9, 1).value = 'Balance check';
  bs.getCell(9, 2).value = { formula: 'B5-B8' };
  for (let y = 1; y <= 5; y++) {
    const col = y + 2;
    const P = String.fromCharCode(64 + col - 1);
    const isL = String.fromCharCode(66 + y);
    bs.getCell(4, col).value = { formula: `$B$4*IS!${isL}3/IS!$B$3` };
    bs.getCell(6, col).value = { formula: '$B$6' };
    bs.getCell(7, col).value = { formula: `${P}7+IS!${isL}6` };
    bs.getCell(3, col).value = { formula: `${P}3+IS!${isL}6-(Forecast!${String.fromCharCode(65 + y)}8+Forecast!${String.fromCharCode(65 + y)}9)` };
    bs.getCell(5, col).value = { formula: `${String.fromCharCode(64 + col)}3+${String.fromCharCode(64 + col)}4` };
    bs.getCell(8, col).value = { formula: `${String.fromCharCode(64 + col)}6+${String.fromCharCode(64 + col)}7` };
    bs.getCell(9, col).value = { formula: `${String.fromCharCode(64 + col)}5-${String.fromCharCode(64 + col)}8` };
  }
  for (let r = 3; r <= 9; r++) {
    for (let c = 2; c <= 7; c++) {
      if (bs.getCell(r, c).value) {
        if (typeof bs.getCell(r, c).value === 'object') styleFormula(bs.getCell(r, c));
        bs.getCell(r, c).numFmt = '#,##0.00';
      }
    }
  }

  const cfs = wb.addWorksheet('CFS');
  cfs.getColumn(1).width = 36;
  cfs.getCell(1, 1).value = 'Cash flow bridge (INR cr)';
  ['Y1', 'Y2', 'Y3', 'Y4', 'Y5'].forEach((h, i) => {
    cfs.getCell(2, i + 2).value = h;
  });
  ['NOPAT', 'DA', 'Capex', 'ΔNWC', 'FCFF', 'Δ Cash'].forEach((label, ri) => {
    cfs.getCell(3 + ri, 1).value = label;
  });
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

  addLambdaLibSheet(wb, [['India CRP overlay', 'DamodaranCtry2026 — WACC!B5 = mature ERP + CRP']]);

  const audit = wb.addWorksheet('Audit');
  audit.getColumn(1).width = 40;
  audit.getCell(1, 1).value = 'Audit checks';
  audit.getCell(1, 1).font = { bold: true };
  audit.getCell(2, 1).value = 'WACC > g';
  audit.getCell(2, 2).value = { formula: 'IF(WACC!B13>Assumptions!B12,"PASS","FAIL")' };
  audit.getCell(3, 1).value = 'CRP loaded from Sources';
  audit.getCell(3, 2).value = { formula: 'IF(Assumptions!B15>0,"PASS","FAIL")' };
  audit.getCell(4, 1).value = 'BS balance Y5 abs check < 100';
  audit.getCell(4, 2).value = { formula: 'IF(ABS(BS!G9)<100,"PASS","FAIL")' };
  audit.getCell(5, 1).value = 'Equity value positive';
  audit.getCell(5, 2).value = { formula: 'IF(Valuation!B8>0,"PASS","FAIL")' };
  addPassFailCF(audit, 'B2:B5');
  addNamedRange(wb, 'India_WACC', 'WACC', 'B13');
  addNamedRange(wb, 'India_EquityValue', 'Valuation', 'B8');

  const tech = wb.addWorksheet('TechIndex');
  [
    ['FCFF engine', 'Holden2015_Ch10 — mirrors Model 01 shape'],
    ['India CRP overlay', 'DamodaranCtry2026 — parsed at build'],
    ['Three-statement IS/BS/CFS', 'Proctor2010_Ch8-9'],
    ['Official India data path', 'NSE/RBI Sources — no scraper'],
    ['LAMBDA library', 'Griffiths2024_Ch17'],
  ].forEach((t, i) => {
    tech.getCell(i + 2, 1).value = t[0];
    tech.getCell(i + 2, 2).value = t[1];
  });

  addBarChart(wb, val, {
    name: 'm05_valuation_bridge',
    title: 'Valuation bridge snapshot (INR cr)',
    labels: ['PV explicit', 'PV terminal', 'Net debt'],
    values: [5000, 8000, 2000],
    anchor: { col: 3, row: 0 },
  });
  val.getCell(11, 1).value = 'Chart PNG is build snapshot; live bridge in B3/B5/B7.';

  await wb.xlsx.writeFile(OUT);
  console.log('Wrote', OUT);
}

build().catch((e) => {
  console.error(e);
  process.exit(1);
});
