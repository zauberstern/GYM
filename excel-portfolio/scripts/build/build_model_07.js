/** Model 07 — Structured Credit Reverse Engineer (Allman) — 12-period waterfall */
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

const OUT = path.join(__dirname, '../../models/07_Structured_Credit_Waterfall.xlsx');
const PERIODS = 12;

async function build() {
  const wb = await createWorkbook();
  addCover(wb, {
    id: '07',
    title: 'Structured Credit — Prospectus → Waterfall',
    purpose:
      'Educational reverse-engineer: timing, collateral CF (CPR/CDR/severity), 12-period liability waterfall (fees → interest → principal), CE/OC test, audit.',
    citations: 'Allman2009_Ch1-8',
    limitations: 'Stylized pool — replace with public ABS prospectus / SEC ABS-EE sample for a live deal.',
  });

  const src = wb.addWorksheet('Sources');
  addSourcesHeader(src);
  addSourceRow(src, 2, ['Method', 'Allman reverse engineering', 'book', 'Allman 2009', '2009', 'n/a', 'Prospectus discipline', 'Allman2009']);

  const t = wb.addWorksheet('Timing');
  t.getColumn(1).width = 28;
  t.getCell(1, 1).value = 'Closing date';
  t.getCell(1, 2).value = new Date('2024-01-15');
  styleInput(t.getCell(1, 2));
  t.getCell(1, 2).numFmt = 'yyyy-mm-dd';
  t.getCell(2, 1).value = 'First pay date';
  t.getCell(2, 2).value = new Date('2024-02-15');
  styleInput(t.getCell(2, 2));
  t.getCell(2, 2).numFmt = 'yyyy-mm-dd';
  t.getCell(3, 1).value = 'Periods';
  t.getCell(3, 2).value = PERIODS;
  styleInput(t.getCell(3, 2));

  const coll = wb.addWorksheet('Collateral');
  coll.getColumn(1).width = 28;
  coll.getCell(1, 1).value = 'Beg balance';
  coll.getCell(1, 2).value = 100000000;
  styleInput(coll.getCell(1, 2));
  coll.getCell(2, 1).value = 'WAC';
  coll.getCell(2, 2).value = 0.06;
  styleInput(coll.getCell(2, 2));
  coll.getCell(3, 1).value = 'Monthly CPR';
  coll.getCell(3, 2).value = 0.015;
  styleInput(coll.getCell(3, 2));
  coll.getCell(4, 1).value = 'Monthly CDR';
  coll.getCell(4, 2).value = 0.002;
  styleInput(coll.getCell(4, 2));
  coll.getCell(5, 1).value = 'Severity';
  coll.getCell(5, 2).value = 0.4;
  styleInput(coll.getCell(5, 2));
  coll.getCell(6, 1).value = 'Sched amort factor';
  coll.getCell(6, 2).value = 0.01;
  styleInput(coll.getCell(6, 2));

  coll.getCell(8, 1).value = 'Period';
  ['Beg', 'Interest', 'SchedPrin', 'Prepay', 'Default', 'Recovery', 'Loss', 'End', 'Collections'].forEach((h, i) => {
    coll.getCell(8, i + 2).value = h;
  });
  for (let p = 1; p <= PERIODS; p++) {
    const r = 8 + p;
    coll.getCell(r, 1).value = p;
    if (p === 1) coll.getCell(r, 2).value = { formula: 'Collateral!$B$1' };
    else coll.getCell(r, 2).value = { formula: `I${r - 1}` };
    coll.getCell(r, 3).value = { formula: `B${r}*Collateral!$B$2/12` };
    coll.getCell(r, 4).value = { formula: `B${r}*Collateral!$B$6` };
    coll.getCell(r, 5).value = { formula: `(B${r}-D${r})*Collateral!$B$3` };
    coll.getCell(r, 6).value = { formula: `(B${r}-D${r}-E${r})*Collateral!$B$4` };
    coll.getCell(r, 7).value = { formula: `F${r}*(1-Collateral!$B$5)` };
    coll.getCell(r, 8).value = { formula: `C${r}+D${r}+E${r}+G${r}` };
    coll.getCell(r, 9).value = { formula: `B${r}-D${r}-E${r}-F${r}` };
    coll.getCell(r, 10).value = { formula: `C${r}+D${r}+E${r}+G${r}` };
    for (let c = 2; c <= 10; c++) {
      styleFormula(coll.getCell(r, c));
      coll.getCell(r, c).numFmt = '#,##0.00';
    }
  }

  // Liability stacks (constant for stylized deal)
  const wf = wb.addWorksheet('Waterfall');
  wf.getColumn(1).width = 22;
  const wfHeaders = [
    'Period',
    'Available',
    'Fees',
    'Sen int due',
    'Sen int paid',
    'Mezz int due',
    'Mezz int paid',
    'Principal avail',
    'Sen prin',
    'Mezz prin',
    'Residual',
    'Sen bal end',
    'Mezz bal end',
  ];
  wfHeaders.forEach((h, i) => {
    wf.getCell(1, i + 1).value = h;
    wf.getCell(1, i + 1).font = { bold: true };
  });

  wf.getCell(2, 1).value = 0;
  wf.getCell(2, 12).value = 50000000;
  styleInput(wf.getCell(2, 12));
  wf.getCell(2, 13).value = 15000000;
  styleInput(wf.getCell(2, 13));

  const feeRate = 0.005;
  const senIntRate = 0.048 / 12;
  const mezzIntRate = 0.09 / 12;

  for (let p = 1; p <= PERIODS; p++) {
    const r = 2 + p;
    const collR = 8 + p;
    wf.getCell(r, 1).value = p;
    wf.getCell(r, 2).value = { formula: `Collateral!J${collR}` };
    wf.getCell(r, 3).value = { formula: `Collateral!B${collR}*${feeRate}/12` };
    wf.getCell(r, 4).value = { formula: `${String.fromCharCode(64 + 12)}${r - 1}*${senIntRate}` };
    wf.getCell(r, 5).value = { formula: `MIN(D${r},MAX(0,B${r}-C${r}))` };
    wf.getCell(r, 6).value = { formula: `${String.fromCharCode(64 + 13)}${r - 1}*${mezzIntRate}` };
    wf.getCell(r, 7).value = { formula: `MIN(F${r},MAX(0,B${r}-C${r}-E${r}))` };
    wf.getCell(r, 8).value = { formula: `MAX(0,B${r}-C${r}-E${r}-G${r})` };
    wf.getCell(r, 9).value = { formula: `MIN(H${r}*0.8,${String.fromCharCode(64 + 12)}${r - 1})` };
    wf.getCell(r, 10).value = { formula: `MIN(H${r}-I${r},${String.fromCharCode(64 + 13)}${r - 1})` };
    wf.getCell(r, 11).value = { formula: `B${r}-C${r}-E${r}-G${r}-I${r}-J${r}` };
    wf.getCell(r, 12).value = { formula: `${String.fromCharCode(64 + 12)}${r - 1}-I${r}` };
    wf.getCell(r, 13).value = { formula: `${String.fromCharCode(64 + 13)}${r - 1}-J${r}` };
    for (let c = 2; c <= 13; c++) {
      styleFormula(wf.getCell(r, c));
      wf.getCell(r, c).numFmt = '#,##0.00';
    }
  }

  const ce = wb.addWorksheet('CE');
  ce.getColumn(1).width = 28;
  ce.getCell(1, 1).value = 'OC target %';
  ce.getCell(1, 2).value = 0.05;
  styleInput(ce.getCell(1, 2));
  ce.getCell(2, 1).value = 'OC by period';
  ce.getCell(2, 1).font = { bold: true };
  for (let p = 1; p <= PERIODS; p++) {
    const r = 2 + p;
    const collR = 8 + p;
    const wfR = 2 + p;
    ce.getCell(r, 1).value = `P${p}`;
    ce.getCell(r, 2).value = {
      formula: `(Collateral!I${collR}-(Waterfall!L${wfR}+Waterfall!M${wfR}))/(Collateral!I${collR})`,
    };
    styleFormula(ce.getCell(r, 2));
    ce.getCell(r, 2).numFmt = '0.00%';
    ce.getCell(r, 3).value = { formula: `IF(B${r}>=CE!$B$1,"PASS","TURBO")` };
    styleFormula(ce.getCell(r, 3));
  }

  const audit = wb.addWorksheet('Audit');
  audit.getColumn(1).width = 44;
  audit.getColumn(2).width = 18;
  audit.getCell(1, 1).value = 'Audit checks';
  audit.getCell(1, 1).font = { bold: true };
  audit.getCell(2, 1).value = 'Collections identity P1';
  audit.getCell(2, 2).value = {
    formula: 'IF(ABS(Collateral!J9-(Collateral!C9+Collateral!D9+Collateral!E9+Collateral!G9))<0.01,"PASS","FAIL")',
  };
  audit.getCell(3, 1).value = 'Waterfall fully allocated P1';
  audit.getCell(3, 2).value = {
    formula: 'IF(ABS(Waterfall!K3-(Waterfall!B3-Waterfall!C3-Waterfall!E3-Waterfall!G3-Waterfall!I3-Waterfall!J3))<0.01,"PASS","FAIL")',
  };
  audit.getCell(4, 1).value = 'Waterfall fully allocated P12';
  audit.getCell(4, 2).value = {
    formula: 'IF(ABS(Waterfall!K14-(Waterfall!B14-Waterfall!C14-Waterfall!E14-Waterfall!G14-Waterfall!I14-Waterfall!J14))<0.01,"PASS","FAIL")',
  };
  audit.getCell(5, 1).value = 'Senior balance non-negative P12';
  audit.getCell(5, 2).value = { formula: 'IF(Waterfall!L14>=0,"PASS","FAIL")' };
  audit.getCell(6, 1).value = 'All 12 periods linked';
  audit.getCell(6, 2).value = { formula: 'IF(COUNT(Waterfall!A3:A14)=12,"PASS","FAIL")' };
  audit.getCell(7, 1).value = 'Note';
  audit.getCell(7, 2).value = 'Allman2009: reverse-engineer cash priority from prospectus; stylized constants for demo.';
  addPassFailCF(audit, 'B2:B6');
  addNamedRange(wb, 'Senior_Bal_P12', 'Waterfall', 'L14');

  const tech = wb.addWorksheet('TechIndex');
  [
    ['Timing', 'Allman2009_Ch2'],
    ['Collateral CF (12 periods)', 'Allman2009_Ch3'],
    ['Waterfall (12 periods)', 'Allman2009_Ch4-5'],
    ['CE/OC rolling', 'Allman2009_Ch6'],
    ['Audit', 'Allman2009_Ch7'],
  ].forEach((x, i) => {
    tech.getCell(i + 1, 1).value = x[0];
    tech.getCell(i + 1, 2).value = x[1];
  });

  addBarChart(wb, wf, {
    name: 'm07_senior_balance',
    title: 'Senior balance path (illustrative amortizing)',
    ylabel: 'USD',
    labels: Array.from({ length: PERIODS }, (_, i) => `P${i + 1}`),
    values: Array.from({ length: PERIODS }, (_, i) => 50e6 * (1 - (i + 1) / (PERIODS + 2))),
    anchor: { col: 14, row: 0 },
  });
  wf.getCell(16, 1).value = 'Chart PNG is illustrative; live senior balances in column L.';

  await wb.xlsx.writeFile(OUT);
  console.log('Wrote', OUT);
}

build().catch((e) => {
  console.error(e);
  process.exit(1);
});
