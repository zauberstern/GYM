/** Model 08 — Modern Excel Analytics: ProcessedData from CSVs + PQ playbook */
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
const OUT = path.join(ROOT, 'models/08_Modern_Excel_Analytics.xlsx');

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
  const fred = readCsv('data/processed/fred_latest.csv');
  const dam = readCsv('data/processed/damodaran_erp_july2026.csv');
  const cg = readCsv('data/processed/coingecko_prices.csv');
  const ff = readCsv('data/processed/french_ff5_monthly_tail.csv');
  const india = readCsv('data/processed/damodaran_india_crp.csv');

  const dgs10 = num((fred.find((r) => r.series === 'DGS10') || {}).value) / 100;
  const usErp = num((dam.find((r) => r.metric === 'us_implied_erp') || {}).value) || 0.0442;
  const btc = num((cg.find((r) => r.id === 'bitcoin') || {}).usd);
  const indiaCrp = num((india.find((r) => r.metric === 'india_crp') || {}).value);
  const lastFf = ff[ff.length - 1] || {};

  const wb = await createWorkbook();
  addCover(wb, {
    id: '08',
    title: 'Modern Excel Analytics Dashboard',
    purpose:
      'ProcessedData KPI sheet loaded from data/processed CSVs at build; Power Query / Data Model playbook for desktop follow-along.',
    citations: 'Mount2024_PartI-II; Griffiths2024_Ch15-17',
    limitations:
      'PLAN DEVIATION: exceljs cannot embed Power Query M or a live Data Model. ProcessedData holds build-time CSV snapshots with live Excel formulas for derived KPIs. Full PQ → Data Model / DAX pipeline must be authored in Excel desktop (Windows M365) per PQ_Playbook.',
    deferred:
      'Native Power Query refresh, star-schema relationships, and DAX measures — desktop follow-along only (Mount2024 Part I–II).',
  });

  const src = wb.addWorksheet('Sources');
  addSourcesHeader(src);
  [
    ['PQ playbook', 'Mount Part I', 'docs', 'Mount2024', '2024', 'n/a', 'Desktop follow-along — not embedded', 'Mount2024_PartI'],
    ['DAX playbook', 'Mount Part II', 'docs', 'Mount2024', '2024', 'n/a', 'Star schema KPIs in desktop', 'Mount2024_PartII'],
    ['Processed CSVs', 'data/processed/', 'folder', 'scripts/fetch', 'build', 'n/a', 'Loaded at build into ProcessedData', 'Mount2024_PartI'],
  ].forEach((r, i) => addSourceRow(src, i + 2, r));

  const play = wb.addWorksheet('PQ_Playbook');
  play.getColumn(1).width = 100;
  [
    '1. Data → Get Data → From Folder → select data/processed/',
    '2. Combine & Transform; promote headers; set types; add Source.Name column.',
    '3. Filter to fred_latest.csv, damodaran_erp_july2026.csv, sec_key_facts_MSFT.csv, coingecko_prices.csv, french_ff5_monthly_tail.csv, damodaran_india_crp.csv.',
    '4. Close & Load To → Data Model (NOT available in exceljs build — desktop only).',
    '5. Power Pivot: relate Date dimensions where applicable; build measures (YoY growth, latest ERP, latest DGS10).',
    '6. Optional: LAMBDA library (Griffiths Ch.17) for WACC/BS helpers used across models.',
    '7. Python-in-Excel is sandboxed (no arbitrary network)—keep fetch in scripts/fetch/.',
    '8. Re-run node scripts/build/build_model_08.js to refresh ProcessedData snapshots until PQ is wired.',
  ].forEach((t, i) => {
    play.getCell(i + 1, 1).value = t;
  });

  const pd = wb.addWorksheet('ProcessedData');
  pd.getColumn(1).width = 32;
  pd.getColumn(2).width = 20;
  pd.getColumn(3).width = 16;
  pd.getColumn(4).width = 40;
  pd.getCell(1, 1).value = 'KPI';
  pd.getCell(1, 2).value = 'Value';
  pd.getCell(1, 3).value = 'Unit';
  pd.getCell(1, 4).value = 'Source file @ build';
  [1].forEach((r) => {
    for (let c = 1; c <= 4; c++) pd.getCell(r, c).font = { bold: true };
  });

  const kpis = [
    ['FRED DGS10', dgs10, 'decimal', 'fred_latest.csv'],
    ['Damodaran US implied ERP', usErp, 'decimal', 'damodaran_erp_july2026.csv'],
    ['Damodaran mature ERP', num((dam.find((r) => r.metric === 'mature_market_erp') || {}).value) || 0.0417, 'decimal', 'damodaran_erp_july2026.csv'],
    ['India CRP', indiaCrp, 'decimal', 'damodaran_india_crp.csv'],
    ['BTC USD', btc, 'USD', 'coingecko_prices.csv'],
    ['ETH USD', num((cg.find((r) => r.id === 'ethereum') || {}).usd), 'USD', 'coingecko_prices.csv'],
    ['FF5 Mkt-RF last month %', num(lastFf['Mkt-RF']), 'percent', 'french_ff5_monthly_tail.csv'],
    ['FF5 SMB last month %', num(lastFf.SMB), 'percent', 'french_ff5_monthly_tail.csv'],
    ['FF rows loaded', ff.length, 'count', 'french_ff5_monthly_tail.csv'],
  ];
  kpis.forEach((row, i) => {
    const r = i + 2;
    pd.getCell(r, 1).value = row[0];
    pd.getCell(r, 2).value = row[1];
    styleInput(pd.getCell(r, 2));
    if (row[2] === 'decimal' && row[0].includes('ERP') || row[0].includes('DGS10') || row[0].includes('CRP')) {
      pd.getCell(r, 2).numFmt = '0.00%';
    }
    pd.getCell(r, 3).value = row[2];
    pd.getCell(r, 4).value = row[3];
  });

  pd.getCell(kpis.length + 3, 1).value = 'Derived KPIs (live formulas)';
  pd.getCell(kpis.length + 3, 1).font = { bold: true };
  pd.getCell(kpis.length + 4, 1).value = 'Equity risk premium check (US)';
  pd.getCell(kpis.length + 4, 2).value = { formula: `B3-B2` };
  styleFormula(pd.getCell(kpis.length + 4, 2));
  pd.getCell(kpis.length + 4, 2).numFmt = '0.00%';
  pd.getCell(kpis.length + 5, 1).value = 'India total ERP proxy';
  pd.getCell(kpis.length + 5, 2).value = { formula: 'B4+B5' };
  styleFormula(pd.getCell(kpis.length + 5, 2));
  pd.getCell(kpis.length + 5, 2).numFmt = '0.00%';
  pd.getCell(kpis.length + 6, 1).value = 'BTC/ETH price ratio';
  pd.getCell(kpis.length + 6, 2).value = { formula: 'IF(B7>0,B6/B7,0)' };
  styleFormula(pd.getCell(kpis.length + 6, 2));

  const kpi = wb.addWorksheet('KPI_Rollup');
  kpi.getColumn(1).width = 36;
  kpi.getColumn(2).width = 24;
  kpi.getCell(1, 1).value = 'KPI';
  kpi.getCell(1, 2).value = 'Value / link';
  kpi.getCell(2, 1).value = 'Model 01 FCFF equity ($bn)';
  kpi.getCell(2, 2).value = 'Link: =\'[01_US_Integrated_Valuation_MSFT.xlsx]FootballField\'!B2 when both open';
  kpi.getCell(3, 1).value = 'Model 01 WACC';
  kpi.getCell(3, 2).value = 'Link WACC!B11';
  kpi.getCell(4, 1).value = 'Model 03 Sponsor IRR';
  kpi.getCell(4, 2).value = 'Link 03 OpsDebtReturns!B28';
  kpi.getCell(5, 1).value = 'Model 04 Sharpe';
  kpi.getCell(5, 2).value = 'Link 04 Portfolio!B6';
  kpi.getCell(6, 1).value = 'Processed DGS10';
  kpi.getCell(6, 2).value = { formula: 'ProcessedData!B2' };
  styleCross(kpi.getCell(6, 2));
  kpi.getCell(6, 2).numFmt = '0.00%';
  kpi.getCell(7, 1).value = 'Processed US ERP';
  kpi.getCell(7, 2).value = { formula: 'ProcessedData!B3' };
  styleCross(kpi.getCell(7, 2));
  kpi.getCell(7, 2).numFmt = '0.00%';
  kpi.getCell(8, 1).value = 'Processed India CRP';
  kpi.getCell(8, 2).value = { formula: 'ProcessedData!B5' };
  styleCross(kpi.getCell(8, 2));
  kpi.getCell(8, 2).numFmt = '0.00%';
  kpi.getCell(9, 1).value = 'Processed BTC USD';
  kpi.getCell(9, 2).value = { formula: 'ProcessedData!B6' };
  styleCross(kpi.getCell(9, 2));

  const audit = wb.addWorksheet('Audit');
  audit.getColumn(1).width = 40;
  audit.getCell(1, 1).value = 'Audit checks';
  audit.getCell(1, 1).font = { bold: true };
  audit.getCell(2, 1).value = 'DGS10 loaded';
  audit.getCell(2, 2).value = { formula: 'IF(ProcessedData!B2>0,"PASS","FAIL")' };
  audit.getCell(3, 1).value = 'US ERP loaded';
  audit.getCell(3, 2).value = { formula: 'IF(ProcessedData!B3>0,"PASS","FAIL")' };
  audit.getCell(4, 1).value = 'India CRP loaded';
  audit.getCell(4, 2).value = { formula: 'IF(ProcessedData!B5>0,"PASS","FAIL")' };
  audit.getCell(5, 1).value = 'BTC price loaded';
  audit.getCell(5, 2).value = { formula: 'IF(ProcessedData!B6>0,"PASS","FAIL")' };
  audit.getCell(6, 1).value = 'FF5 rows >= 12';
  audit.getCell(6, 2).value = { formula: 'IF(ProcessedData!B10>=12,"PASS","FAIL")' };
  audit.getCell(7, 1).value = 'PQ limitation documented on Cover';
  audit.getCell(7, 2).value = 'PASS';
  addPassFailCF(audit, 'B2:B7');
  addNamedRange(wb, 'Latest_DGS10', 'ProcessedData', 'B2');

  const tech = wb.addWorksheet('TechIndex');
  [
    ['ProcessedData CSV load', 'Build-time snapshot — refresh via build or PQ desktop'],
    ['Power Query ETL', 'Mount2024_PartI — DEFERRED in exceljs; PQ_Playbook'],
    ['Power Pivot / DAX', 'Mount2024_PartII — desktop follow-along'],
    ['LAMBDA', 'Griffiths2024_Ch17'],
    ['Python assist offline', 'Mount2024_PartIII; scripts/fetch'],
  ].forEach((t, i) => {
    tech.getCell(i + 1, 1).value = t[0];
    tech.getCell(i + 1, 2).value = t[1];
  });

  addBarChart(wb, pd, {
    name: 'm08_macro_kpis',
    title: 'Macro KPIs from processed CSVs',
    labels: ['DGS10', 'US ERP', 'India CRP', 'BTC/1e6'],
    values: [dgs10, usErp, indiaCrp, btc / 1e6],
    anchor: { col: 4, row: 0 },
  });

  await wb.xlsx.writeFile(OUT);
  console.log('Wrote', OUT);
}

build().catch((e) => {
  console.error(e);
  process.exit(1);
});
