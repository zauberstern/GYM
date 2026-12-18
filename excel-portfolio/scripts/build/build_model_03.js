/**
 * Model 03 — LBO Case (hypothetical private target seeded from Model 01 / SEC ratios)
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
  addBarChart,
} = require('./lib');

const ROOT = path.join(__dirname, '../..');
const OUT = path.join(ROOT, 'models/03_LBO_Case.xlsx');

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

/** Extract MSFT FY ratios for SeedFromM01 bridge */
function m01Ratios() {
  const facts = readCsv('data/processed/sec_key_facts_MSFT.csv');
  const byLabel = {};
  for (const r of facts) {
    if (!byLabel[r.label]) byLabel[r.label] = [];
    byLabel[r.label].push(r);
  }
  const last = (label) =>
    (byLabel[label] || []).sort((a, b) => a.end.localeCompare(b.end)).slice(-1)[0];
  const rev = num(last('Revenue')?.val);
  const opinc = num(last('OperatingIncome')?.val);
  const da = num(last('Depreciation')?.val);
  const capex = num(last('Capex')?.val);
  const revPrev = (byLabel.Revenue || [])
    .filter((r) => r.end.endsWith('-06-30'))
    .sort((a, b) => a.end.localeCompare(b.end))
    .slice(-2)[0];
  const revLast = (byLabel.Revenue || [])
    .filter((r) => r.end.endsWith('-06-30'))
    .sort((a, b) => a.end.localeCompare(b.end))
    .slice(-1)[0];
  const revGrowth = revPrev && revLast ? num(revLast.val) / num(revPrev.val) - 1 : 0.12;
  const ebitMargin = rev ? opinc / rev : 0.45;
  const ebitdaMargin = rev ? (opinc + da) / rev : 0.25;
  const daRev = rev ? da / rev : 0.07;
  const capexRev = rev ? capex / rev : 0.18;
  const dNwcRev = 0.02; // Model 01 Assumptions pattern
  return {
    revGrowth,
    ebitMargin,
    ebitdaMargin,
    daRev,
    capexRev,
    dNwcRev,
    revBn: rev / 1e9,
    fyEnd: revLast?.end || '2025-06-30',
  };
}

/** Simplified LBO IRR/MOIC for sensitivity precompute (mirrors OpsDebtReturns logic) */
function computeLboReturns(params) {
  const {
    entryEbitda,
    entryMult,
    exitMult,
    revY0,
    ebitdaMargin,
    revGrowth,
    dNwcRev,
    capexRev,
    daRev,
    taxRate,
    seniorMult,
    seniorRate,
    subMult,
    subRate,
    holdYears,
    txnFees,
    cashToBs,
    mgmtRoll,
  } = params;
  const purchaseEv = entryEbitda * entryMult;
  const seniorDebt = entryEbitda * seniorMult;
  const subDebt = entryEbitda * subMult;
  const totalUses = purchaseEv + txnFees + cashToBs;
  const sponsorEquity = totalUses - seniorDebt - subDebt - mgmtRoll;
  if (sponsorEquity <= 0) return { irr: -1, moic: 0 };

  let senior = seniorDebt;
  let sub = subDebt;
  let cash = cashToBs;
  let rev = revY0;
  let y5Ebitda = entryEbitda;

  for (let y = 1; y <= holdYears; y++) {
    rev *= 1 + revGrowth;
    const ebitda = rev * ebitdaMargin;
    if (y === holdYears) y5Ebitda = ebitda;
    const da = rev * daRev;
    const ebit = ebitda - da;
    const senInt = senior * seniorRate;
    const subInt = sub * subRate;
    const ebt = ebit - senInt - subInt;
    const tax = Math.max(ebt, 0) * taxRate;
    const ni = ebt - tax;
    const prevRev = rev / (1 + revGrowth);
    const dNwc = (rev - prevRev) * dNwcRev;
    const capex = rev * capexRev;
    const fcf = ni + da - capex - dNwc;
    const mandAmort = 0.02 * senior;
    const sweep = Math.max(0, Math.min(fcf - mandAmort, senior - mandAmort));
    senior = senior - mandAmort - sweep;
    cash = cash + fcf - mandAmort - sweep;
  }

  const exitEv = y5Ebitda * exitMult;
  const netDebt = senior + sub - cash;
  const exitEquity = exitEv - netDebt;
  const moic = exitEquity / sponsorEquity;
  const irr = Math.pow(moic, 1 / holdYears) - 1;
  return { irr, moic, sponsorEquity, exitEquity };
}

async function build() {
  const ratios = m01Ratios();
  const entryEbitda = 500;
  const revY0 = entryEbitda / ratios.ebitdaMargin;

  const wb = await createWorkbook();
  addCover(wb, {
    id: '03',
    title: 'LBO Case — Hypothetical Private Target',
    purpose:
      'Fully linked LBO: sources & uses, debt schedule with cash sweep, returns (IRR/MOIC), filled sensitivity grid, light IS/BS, and exit waterfall (Allman priority discipline adapted to PE).',
    citations: 'Proctor2010_Ch6-14; Holden2015_Ch13-14; Allman2009_Ch4-6; DamodaranERP2026; SEC_EDGAR_API',
    dataAsOf: `MSFT FY ratios bridge ${ratios.fyEnd}; hypothetical $500mm EBITDA scale`,
    limitations:
      'Private target is synthetic — MSFT ratios are educational analogies, not an MSFT LBO. Debt markets / sponsor terms are stylized assumptions.',
    deferred:
      'Revolver grid, covenant toggles, PIK/sub amort, and Excel native Data Table objects — follow TechIndex; sensitivity grid is build-time precompute.',
  });

  const src = wb.addWorksheet('Sources');
  addSourcesHeader(src);
  [
    ['Entry EBITDA', entryEbitda, '$mm', 'Hypothetical scale', 'demo', 'n/a', 'Fixed; margins seeded from MSFT FY ratios', 'Proctor2010_Ch13'],
    ['Entry multiple', 12, 'x EBITDA', 'Assumption', 'demo', 'n/a', 'Purchase EV / EBITDA', 'Holden2015_Ch14'],
    ['Exit multiple', 11, 'x EBITDA', 'Assumption', 'demo', 'n/a', 'Conservative exit', 'Proctor2010_Ch13'],
    ['Senior debt / EBITDA', 4.5, 'x', 'Assumption', 'demo', 'n/a', 'Structure convention educational', 'Allman2009_Ch4'],
    ['MSFT EBITDA margin (seed)', ratios.ebitdaMargin, 'decimal', 'SEC XBRL bridge', ratios.fyEnd, 'data/processed/sec_key_facts_MSFT.csv', '(OpInc+DA)/Rev', 'SEC_EDGAR_API'],
    ['MSFT revenue growth YoY (seed)', ratios.revGrowth, 'decimal', 'SEC XBRL bridge', ratios.fyEnd, 'data/processed/sec_key_facts_MSFT.csv', 'Latest FY annual Rev growth', 'Holden2015_Ch10'],
    ['Bridge from Model 01', 'Ratios only — not MSFT LBO', '', 'Model 01 / SEC', '2026-07', 'models/01_US_Integrated_Valuation_MSFT.xlsx', 'See SeedFromM01 sheet', 'Holden2015_Ch10'],
  ].forEach((r, i) => addSourceRow(src, i + 2, r));

  // ——— SeedFromM01 ———
  const seed = wb.addWorksheet('SeedFromM01');
  seed.getColumn(1).width = 32;
  seed.getColumn(2).width = 16;
  seed.getColumn(3).width = 16;
  seed.getColumn(4).width = 40;
  seed.getCell(1, 1).value = 'Model 01 / MSFT SEC ratio bridge → LBO Assumptions';
  seed.getCell(1, 1).font = { bold: true };
  seed.getCell(2, 1).value = 'Metric';
  seed.getCell(2, 2).value = 'MSFT FY source';
  seed.getCell(2, 3).value = 'LBO applied';
  seed.getCell(2, 4).value = 'Note';
  [2].forEach((r) => {
    for (let c = 1; c <= 4; c++) seed.getCell(r, c).font = { bold: true };
  });
  const bridgeRows = [
    ['Revenue growth', ratios.revGrowth, ratios.revGrowth, 'Latest FY YoY from SEC annual Rev'],
    ['EBIT margin (OpInc/Rev)', ratios.ebitMargin, ratios.ebitMargin, 'SEC OperatingIncome / Revenue'],
    ['EBITDA margin (OpInc+DA)/Rev', ratios.ebitdaMargin, ratios.ebitdaMargin, 'Used for Entry EBITDA → Rev Y0'],
    ['DA / Revenue', ratios.daRev, ratios.daRev, 'SEC Depreciation / Revenue'],
    ['Capex / Revenue', ratios.capexRev, ratios.capexRev, 'SEC Capex / Revenue'],
    ['ΔNWC / ΔRev', 0.02, ratios.dNwcRev, 'Model 01 Assumptions!B11 pattern'],
    ['Entry EBITDA ($mm)', 'n/a', entryEbitda, 'Hypothetical scale — not MSFT size'],
    ['Revenue Y0 ($mm)', ratios.revBn * 1000, revY0, '= Entry EBITDA / EBITDA margin'],
  ];
  bridgeRows.forEach((row, i) => {
    const r = 3 + i;
    seed.getCell(r, 1).value = row[0];
    seed.getCell(r, 2).value = typeof row[1] === 'number' ? row[1] : row[1];
    if (typeof row[1] === 'number') {
      styleInput(seed.getCell(r, 2));
      if (row[0].includes('margin') || row[0].includes('growth') || row[0].includes('/')) {
        seed.getCell(r, 2).numFmt = '0.00%';
      }
    }
    seed.getCell(r, 3).value = row[2];
    styleInput(seed.getCell(r, 3));
    if (typeof row[2] === 'number' && (row[0].includes('margin') || row[0].includes('growth') || row[0].includes('/'))) {
      seed.getCell(r, 3).numFmt = '0.00%';
    }
    seed.getCell(r, 4).value = row[3];
  });

  const ass = wb.addWorksheet('Assumptions');
  ass.getColumn(1).width = 36;
  ass.getColumn(2).width = 14;
  ass.getColumn(3).width = 44;
  ass.getCell(1, 1).value = 'Assumption register — seeded from SeedFromM01 / MSFT ratios';
  ass.getCell(1, 1).font = { bold: true };
  ass.getCell(22, 1).value = 'Register note';
  ass.getCell(22, 2).value =
    'All operating ratios link to SeedFromM01!C column. Entry EBITDA held at $500mm hypothetical scale. Not an MSFT LBO.';
  const a = (r, label, val, note) => {
    ass.getCell(r, 1).value = label;
    ass.getCell(r, 2).value = val;
    styleInput(ass.getCell(r, 2));
    ass.getCell(r, 3).value = note;
  };
  a(2, 'Entry EBITDA ($mm)', entryEbitda, 'Hypothetical scale');
  a(3, 'Entry EV / EBITDA', 12, '');
  a(4, 'Exit EV / EBITDA', 11, '');
  a(5, 'Revenue Y0 ($mm)', { formula: 'SeedFromM01!C10' }, 'Entry EBITDA / EBITDA margin');
  styleFormula(ass.getCell(5, 2));
  a(6, 'EBITDA margin', { formula: 'SeedFromM01!C5' }, 'From MSFT (OpInc+DA)/Rev');
  styleFormula(ass.getCell(6, 2));
  ass.getCell(6, 2).numFmt = '0.00%';
  a(7, 'Revenue growth', { formula: 'SeedFromM01!C3' }, 'MSFT FY YoY Rev growth');
  styleFormula(ass.getCell(7, 2));
  ass.getCell(7, 2).numFmt = '0.00%';
  a(8, 'ΔNWC / ΔRev', { formula: 'SeedFromM01!C8' }, '');
  styleFormula(ass.getCell(8, 2));
  ass.getCell(8, 2).numFmt = '0.00%';
  a(9, 'Capex / Rev', { formula: 'SeedFromM01!C7' }, '');
  styleFormula(ass.getCell(9, 2));
  ass.getCell(9, 2).numFmt = '0.00%';
  a(10, 'DA / Rev', { formula: 'SeedFromM01!C6' }, '');
  styleFormula(ass.getCell(10, 2));
  ass.getCell(10, 2).numFmt = '0.00%';
  a(11, 'Tax rate', 0.25, '');
  ass.getCell(11, 2).numFmt = '0.00%';
  a(12, 'Senior debt multiple', 4.5, 'x entry EBITDA');
  a(13, 'Senior interest rate', 0.07, '');
  ass.getCell(13, 2).numFmt = '0.00%';
  a(14, 'Sub debt multiple', 1.5, '');
  a(15, 'Sub interest rate', 0.1, '');
  ass.getCell(15, 2).numFmt = '0.00%';
  a(16, 'Hold period (years)', 5, '');
  a(17, 'Cash interest / PIK split sub', 1, '1=all cash');
  a(18, 'Mgmt rollover ($mm)', 50, '');
  a(19, 'Transaction fees ($mm)', 40, '');
  a(20, 'Cash to BS at close ($mm)', 25, '');
  a(21, 'Minimum cash ($mm)', 20, '');

  // Sources & Uses
  const su = wb.addWorksheet('SourcesUses');
  su.getColumn(1).width = 32;
  su.getColumn(2).width = 14;
  su.getCell(1, 1).value = 'Sources & Uses ($mm)';
  su.getCell(1, 1).font = { bold: true };
  su.getCell(3, 1).value = 'USES';
  su.getCell(3, 1).font = { bold: true };
  su.getCell(4, 1).value = 'Purchase enterprise value';
  su.getCell(4, 2).value = { formula: 'Assumptions!B2*Assumptions!B3' };
  su.getCell(5, 1).value = 'Transaction fees';
  su.getCell(5, 2).value = { formula: 'Assumptions!B19' };
  su.getCell(6, 1).value = 'Cash to balance sheet';
  su.getCell(6, 2).value = { formula: 'Assumptions!B20' };
  su.getCell(7, 1).value = 'Total uses';
  su.getCell(7, 2).value = { formula: 'B4+B5+B6' };
  su.getCell(9, 1).value = 'SOURCES';
  su.getCell(9, 1).font = { bold: true };
  su.getCell(10, 1).value = 'Senior debt';
  su.getCell(10, 2).value = { formula: 'Assumptions!B2*Assumptions!B12' };
  su.getCell(11, 1).value = 'Subordinated debt';
  su.getCell(11, 2).value = { formula: 'Assumptions!B2*Assumptions!B14' };
  su.getCell(12, 1).value = 'Management rollover';
  su.getCell(12, 2).value = { formula: 'Assumptions!B18' };
  su.getCell(13, 1).value = 'Sponsor equity (plug)';
  su.getCell(13, 2).value = { formula: 'B7-B10-B11-B12' };
  su.getCell(14, 1).value = 'Total sources';
  su.getCell(14, 2).value = { formula: 'B10+B11+B12+B13' };
  su.getCell(15, 1).value = 'Balance check (sources-uses)';
  su.getCell(15, 2).value = { formula: 'B14-B7' };
  for (let r = 4; r <= 15; r++) {
    if (su.getCell(r, 2).value) {
      styleFormula(su.getCell(r, 2));
      su.getCell(r, 2).numFmt = '#,##0.00';
    }
  }

  const ops = wb.addWorksheet('OpsDebtReturns');
  ops.getColumn(1).width = 32;
  for (let y = 0; y <= 5; y++) {
    ops.getCell(1, y + 2).value = y === 0 ? 'Close' : `Y${y}`;
    ops.getCell(1, y + 2).font = { bold: true };
  }
  ops.getCell(2, 1).value = 'Revenue';
  ops.getCell(2, 2).value = { formula: 'Assumptions!B5' };
  for (let y = 1; y <= 5; y++) {
    const prev = String.fromCharCode(66 + y - 1);
    ops.getCell(2, y + 2).value = { formula: `${prev}2*(1+Assumptions!$B$7)` };
  }
  ops.getCell(3, 1).value = 'EBITDA';
  for (let y = 0; y <= 5; y++) {
    const col = String.fromCharCode(66 + y);
    ops.getCell(3, y + 2).value = { formula: `${col}2*Assumptions!$B$6` };
  }
  ops.getCell(4, 1).value = 'DA';
  for (let y = 0; y <= 5; y++) {
    const col = String.fromCharCode(66 + y);
    ops.getCell(4, y + 2).value = { formula: `${col}2*Assumptions!$B$10` };
  }
  ops.getCell(5, 1).value = 'EBIT';
  for (let y = 0; y <= 5; y++) {
    const col = String.fromCharCode(66 + y);
    ops.getCell(5, y + 2).value = { formula: `${col}3-${col}4` };
  }
  ops.getCell(7, 1).value = 'Senior beg';
  ops.getCell(7, 2).value = { formula: 'SourcesUses!B10' };
  ops.getCell(8, 1).value = 'Sub beg';
  ops.getCell(8, 2).value = { formula: 'SourcesUses!B11' };
  ops.getCell(9, 1).value = 'Senior interest';
  ops.getCell(10, 1).value = 'Sub interest';
  ops.getCell(11, 1).value = 'EBT';
  ops.getCell(12, 1).value = 'Tax';
  ops.getCell(13, 1).value = 'Net income';
  ops.getCell(14, 1).value = 'ΔNWC';
  ops.getCell(15, 1).value = 'Capex';
  ops.getCell(16, 1).value = 'FCF before sweep';
  ops.getCell(17, 1).value = 'Mandatory amort senior (2%)';
  ops.getCell(18, 1).value = 'Cash sweep to senior';
  ops.getCell(19, 1).value = 'Senior end';
  ops.getCell(20, 1).value = 'Sub end';
  ops.getCell(21, 1).value = 'Cash beg';
  ops.getCell(22, 1).value = 'Cash end';
  ops.getCell(23, 1).value = 'Net debt end';
  ops.getCell(21, 2).value = { formula: 'Assumptions!B20' };

  for (let y = 0; y <= 5; y++) {
    const col = y + 2;
    const L = String.fromCharCode(66 + y);
    if (y === 0) {
      ops.getCell(9, col).value = 0;
      ops.getCell(10, col).value = 0;
      ops.getCell(11, col).value = { formula: `${L}5` };
      ops.getCell(12, col).value = 0;
      ops.getCell(13, col).value = { formula: `${L}11` };
      ops.getCell(14, col).value = 0;
      ops.getCell(15, col).value = 0;
      ops.getCell(16, col).value = 0;
      ops.getCell(17, col).value = 0;
      ops.getCell(18, col).value = 0;
      ops.getCell(19, col).value = { formula: `${L}7` };
      ops.getCell(20, col).value = { formula: `${L}8` };
      ops.getCell(22, col).value = { formula: `${L}21` };
      ops.getCell(23, col).value = { formula: `${L}19+${L}20-${L}22` };
    } else {
      const P = String.fromCharCode(66 + y - 1);
      ops.getCell(7, col).value = { formula: `${P}19` };
      ops.getCell(8, col).value = { formula: `${P}20` };
      ops.getCell(9, col).value = { formula: `${L}7*Assumptions!$B$13` };
      ops.getCell(10, col).value = { formula: `${L}8*Assumptions!$B$15` };
      ops.getCell(11, col).value = { formula: `${L}5-${L}9-${L}10` };
      ops.getCell(12, col).value = { formula: `MAX(${L}11,0)*Assumptions!$B$11` };
      ops.getCell(13, col).value = { formula: `${L}11-${L}12` };
      ops.getCell(14, col).value = { formula: `(${L}2-${P}2)*Assumptions!$B$8` };
      ops.getCell(15, col).value = { formula: `${L}2*Assumptions!$B$9` };
      ops.getCell(16, col).value = { formula: `${L}13+${L}4-${L}15-${L}14` };
      ops.getCell(17, col).value = { formula: `0.02*${L}7` };
      ops.getCell(18, col).value = { formula: `MAX(0,MIN(${L}16-${L}17,${L}7-${L}17))` };
      ops.getCell(19, col).value = { formula: `${L}7-${L}17-${L}18` };
      ops.getCell(20, col).value = { formula: `${L}8` };
      ops.getCell(21, col).value = { formula: `${P}22` };
      ops.getCell(22, col).value = { formula: `${L}21+${L}16-${L}17-${L}18` };
      ops.getCell(23, col).value = { formula: `${L}19+${L}20-${L}22` };
    }
  }

  for (let r = 2; r <= 23; r++) {
    for (let c = 2; c <= 7; c++) {
      if (ops.getCell(r, c).value !== null && ops.getCell(r, c).value !== undefined) {
        styleFormula(ops.getCell(r, c));
        ops.getCell(r, c).numFmt = '#,##0.00';
      }
    }
  }

  ops.getCell(25, 1).value = 'Exit EV';
  ops.getCell(25, 7).value = { formula: 'G3*Assumptions!B4' };
  ops.getCell(26, 1).value = 'Exit equity value (EV - net debt)';
  ops.getCell(26, 7).value = { formula: 'G25-G23' };
  ops.getCell(27, 1).value = 'Sponsor MOIC';
  ops.getCell(27, 2).value = { formula: 'G26/SourcesUses!B13' };
  ops.getCell(28, 1).value = 'Sponsor IRR';
  ops.getCell(28, 2).value = { formula: 'B27^(1/Assumptions!B16)-1' };
  styleFormula(ops.getCell(25, 7));
  styleFormula(ops.getCell(26, 7));
  styleFormula(ops.getCell(27, 2));
  styleFormula(ops.getCell(28, 2));
  ops.getCell(28, 2).numFmt = '0.00%';
  ops.getCell(27, 2).numFmt = '0.00';

  // Light IS linked to LBO forecast
  const is = wb.addWorksheet('IS');
  is.getColumn(1).width = 28;
  ['Close', 'Y1', 'Y2', 'Y3', 'Y4', 'Y5'].forEach((h, i) => {
    is.getCell(2, i + 2).value = h;
    is.getCell(2, i + 2).font = { bold: true };
  });
  is.getCell(1, 1).value = 'Income statement bridge ($mm) — linked to OpsDebtReturns';
  is.getCell(1, 1).font = { bold: true };
  const isRows = [
    ['Revenue', 'OpsDebtReturns!B2', 'OpsDebtReturns!C2', 'OpsDebtReturns!D2', 'OpsDebtReturns!E2', 'OpsDebtReturns!F2', 'OpsDebtReturns!G2'],
    ['EBITDA', 'OpsDebtReturns!B3', 'OpsDebtReturns!C3', 'OpsDebtReturns!D3', 'OpsDebtReturns!E3', 'OpsDebtReturns!F3', 'OpsDebtReturns!G3'],
    ['DA', 'OpsDebtReturns!B4', 'OpsDebtReturns!C4', 'OpsDebtReturns!D4', 'OpsDebtReturns!E4', 'OpsDebtReturns!F4', 'OpsDebtReturns!G4'],
    ['EBIT', 'OpsDebtReturns!B5', 'OpsDebtReturns!C5', 'OpsDebtReturns!D5', 'OpsDebtReturns!E5', 'OpsDebtReturns!F5', 'OpsDebtReturns!G5'],
    ['Interest', '=OpsDebtReturns!B9+OpsDebtReturns!B10', '=C9+C10', '=D9+D10', '=E9+E10', '=F9+F10', '=G9+G10'],
    ['EBT', 'OpsDebtReturns!B11', 'OpsDebtReturns!C11', 'OpsDebtReturns!D11', 'OpsDebtReturns!E11', 'OpsDebtReturns!F11', 'OpsDebtReturns!G11'],
    ['Tax', 'OpsDebtReturns!B12', 'OpsDebtReturns!C12', 'OpsDebtReturns!D12', 'OpsDebtReturns!E12', 'OpsDebtReturns!F12', 'OpsDebtReturns!G12'],
    ['Net income', 'OpsDebtReturns!B13', 'OpsDebtReturns!C13', 'OpsDebtReturns!D13', 'OpsDebtReturns!E13', 'OpsDebtReturns!F13', 'OpsDebtReturns!G13'],
  ];
  isRows.forEach((row, ri) => {
    is.getCell(3 + ri, 1).value = row[0];
    for (let c = 0; c < 6; c++) {
      const ref = row[c + 1];
      is.getCell(3 + ri, c + 2).value = ref.startsWith('=') ? { formula: ref.slice(1) } : { formula: ref };
      styleCross(is.getCell(3 + ri, c + 2));
      is.getCell(3 + ri, c + 2).numFmt = '#,##0.00';
    }
  });
  // Fix interest row formulas for Y1-Y5
  for (let c = 3; c <= 7; c++) {
    const L = String.fromCharCode(64 + c);
    is.getCell(7, c).value = { formula: `OpsDebtReturns!${L}9+OpsDebtReturns!${L}10` };
    styleCross(is.getCell(7, c));
    is.getCell(7, c).numFmt = '#,##0.00';
  }

  // Light BS
  const bs = wb.addWorksheet('BS');
  bs.getColumn(1).width = 28;
  bs.getCell(1, 1).value = 'Balance sheet bridge ($mm) — simplified, linked to ops';
  bs.getCell(1, 1).font = { bold: true };
  ['Close', 'Y1', 'Y2', 'Y3', 'Y4', 'Y5'].forEach((h, i) => {
    bs.getCell(2, i + 2).value = h;
  });
  bs.getCell(3, 1).value = 'Cash';
  bs.getCell(3, 2).value = { formula: 'OpsDebtReturns!B22' };
  for (let y = 1; y <= 5; y++) {
    const L = String.fromCharCode(66 + y);
    bs.getCell(3, y + 2).value = { formula: `OpsDebtReturns!${L}22` };
  }
  bs.getCell(4, 1).value = 'Net PP&E (proxy)';
  bs.getCell(4, 2).value = { formula: 'Assumptions!B5*0.5' };
  styleInput(bs.getCell(4, 2));
  for (let y = 1; y <= 5; y++) {
    const col = y + 2;
    const P = String.fromCharCode(64 + col - 1);
    const opsL = String.fromCharCode(66 + y);
    bs.getCell(4, col).value = { formula: `${P}4+OpsDebtReturns!${opsL}15-OpsDebtReturns!${opsL}4` };
  }
  bs.getCell(5, 1).value = 'Total assets';
  for (let c = 2; c <= 7; c++) {
    const L = String.fromCharCode(64 + c);
    bs.getCell(5, c).value = { formula: `${L}3+${L}4` };
  }
  bs.getCell(6, 1).value = 'Senior debt';
  bs.getCell(6, 2).value = { formula: 'OpsDebtReturns!B19' };
  for (let y = 1; y <= 5; y++) {
    bs.getCell(6, y + 2).value = { formula: `OpsDebtReturns!${String.fromCharCode(66 + y)}19` };
  }
  bs.getCell(7, 1).value = 'Sub debt';
  bs.getCell(7, 2).value = { formula: 'OpsDebtReturns!B20' };
  for (let y = 1; y <= 5; y++) {
    bs.getCell(7, y + 2).value = { formula: `OpsDebtReturns!${String.fromCharCode(66 + y)}20` };
  }
  bs.getCell(8, 1).value = 'Sponsor + mgmt equity';
  bs.getCell(8, 2).value = { formula: 'SourcesUses!B13+SourcesUses!B12' };
  for (let y = 1; y <= 5; y++) {
    const col = y + 2;
    const P = String.fromCharCode(64 + col - 1);
    bs.getCell(8, col).value = { formula: `${P}8+IS!${String.fromCharCode(66 + y)}10` };
  }
  bs.getCell(9, 1).value = 'Total L+E';
  for (let c = 2; c <= 7; c++) {
    const L = String.fromCharCode(64 + c);
    bs.getCell(9, c).value = { formula: `${L}6+${L}7+${L}8` };
  }
  bs.getCell(10, 1).value = 'Balance check (A - L&E)';
  for (let c = 2; c <= 7; c++) {
    const L = String.fromCharCode(64 + c);
    bs.getCell(10, c).value = { formula: `${L}5-${L}9` };
  }
  for (let r = 3; r <= 10; r++) {
    for (let c = 2; c <= 7; c++) {
      if (bs.getCell(r, c).value) {
        styleFormula(bs.getCell(r, c));
        bs.getCell(r, c).numFmt = '#,##0.00';
      }
    }
  }

  const wf = wb.addWorksheet('Waterfall');
  wf.getColumn(1).width = 40;
  wf.getCell(1, 1).value = 'Exit waterfall (Allman-style priority adapted to PE prefs)';
  wf.getCell(2, 1).value = 'Exit equity proceeds';
  wf.getCell(2, 2).value = { formula: 'OpsDebtReturns!G26' };
  styleCross(wf.getCell(2, 2));
  wf.getCell(3, 1).value = '1. Transaction fees / unpaid costs';
  wf.getCell(3, 2).value = 0;
  styleInput(wf.getCell(3, 2));
  wf.getCell(4, 1).value = '2. Senior / sub debt already netted in equity value';
  wf.getCell(4, 2).value = '(handled in OpsDebtReturns)';
  wf.getCell(5, 1).value = '3. Preferred / sponsor catch-up (assumed 100% to equity stack)';
  wf.getCell(6, 1).value = 'Mgmt ownership %';
  wf.getCell(6, 2).value = { formula: 'Assumptions!B18/(Assumptions!B18+SourcesUses!B13)' };
  wf.getCell(7, 1).value = 'Sponsor ownership %';
  wf.getCell(7, 2).value = { formula: '1-B6' };
  wf.getCell(8, 1).value = 'Mgmt proceeds';
  wf.getCell(8, 2).value = { formula: 'B2*B6' };
  wf.getCell(9, 1).value = 'Sponsor proceeds';
  wf.getCell(9, 2).value = { formula: 'B2*B7' };
  for (const r of [6, 7, 8, 9]) {
    styleFormula(wf.getCell(r, 2));
    if (r <= 7) wf.getCell(r, 2).numFmt = '0.00%';
    else wf.getCell(r, 2).numFmt = '#,##0.00';
  }

  // Sensitivity — precomputed grid
  const baseParams = {
    entryEbitda,
    entryMult: 12,
    exitMult: 11,
    revY0,
    ebitdaMargin: ratios.ebitdaMargin,
    revGrowth: ratios.revGrowth,
    dNwcRev: ratios.dNwcRev,
    capexRev: ratios.capexRev,
    daRev: ratios.daRev,
    taxRate: 0.25,
    seniorMult: 4.5,
    seniorRate: 0.07,
    subMult: 1.5,
    subRate: 0.1,
    holdYears: 5,
    txnFees: 40,
    cashToBs: 25,
    mgmtRoll: 50,
  };

  const sens = wb.addWorksheet('Sensitivity');
  sens.getColumn(1).width = 24;
  sens.getCell(1, 1).value = 'IRR sensitivity — entry × exit EV/EBITDA (precomputed at build; Data Table analogue)';
  sens.getCell(2, 1).value =
    'Griffiths2024_Ch14: values computed in build_model_03.js mirroring OpsDebtReturns. Re-run build after assumption changes.';
  const entryMults = [10, 11, 12, 13, 14];
  const exitMults = [9, 10, 11, 12, 13];
  sens.getCell(4, 1).value = 'Exit \\ Entry';
  entryMults.forEach((v, i) => {
    sens.getCell(4, i + 2).value = v;
    styleInput(sens.getCell(4, i + 2));
  });
  exitMults.forEach((exitM, i) => {
    const r = 5 + i;
    sens.getCell(r, 1).value = exitM;
    styleInput(sens.getCell(r, 1));
    entryMults.forEach((entryM, j) => {
      const { irr } = computeLboReturns({ ...baseParams, entryMult: entryM, exitMult: exitM });
      sens.getCell(r, j + 2).value = irr;
      styleInput(sens.getCell(r, j + 2));
      sens.getCell(r, j + 2).numFmt = '0.00%';
    });
  });
  sens.getCell(11, 1).value = 'Base case IRR (live)';
  sens.getCell(11, 2).value = { formula: 'OpsDebtReturns!B28' };
  styleCross(sens.getCell(11, 2));
  sens.getCell(11, 2).numFmt = '0.00%';
  sens.getCell(12, 1).value = 'Base case MOIC (live)';
  sens.getCell(12, 2).value = { formula: 'OpsDebtReturns!B27' };
  styleCross(sens.getCell(12, 2));

  // Leverage × growth tornado (MOIC)
  sens.getCell(14, 1).value = 'MOIC vs senior leverage × revenue growth';
  sens.getCell(14, 1).font = { bold: true };
  const levMults = [3.5, 4.0, 4.5, 5.0, 5.5];
  const growthRates = [0.05, 0.08, 0.11, 0.14, ratios.revGrowth];
  sens.getCell(15, 1).value = 'Growth \\ Lev';
  levMults.forEach((v, i) => {
    sens.getCell(15, i + 2).value = v;
    styleInput(sens.getCell(15, i + 2));
  });
  growthRates.forEach((g, i) => {
    const r = 16 + i;
    sens.getCell(r, 1).value = g;
    styleInput(sens.getCell(r, 1));
    sens.getCell(r, 1).numFmt = '0.00%';
    levMults.forEach((lev, j) => {
      const { moic } = computeLboReturns({ ...baseParams, seniorMult: lev, revGrowth: g });
      sens.getCell(r, j + 2).value = moic;
      styleInput(sens.getCell(r, j + 2));
      sens.getCell(r, j + 2).numFmt = '0.00';
    });
  });

  const audit = wb.addWorksheet('Audit');
  audit.getColumn(1).width = 40;
  audit.getColumn(2).width = 18;
  audit.getCell(1, 1).value = 'Audit checks';
  audit.getCell(1, 1).font = { bold: true };
  audit.getCell(2, 1).value = 'Sources = Uses';
  audit.getCell(2, 2).value = { formula: 'IF(ABS(SourcesUses!B15)<0.01,"PASS","FAIL")' };
  audit.getCell(3, 1).value = 'Senior debt non-negative Y5';
  audit.getCell(3, 2).value = { formula: 'IF(OpsDebtReturns!G19>=-0.01,"PASS","FAIL")' };
  audit.getCell(4, 1).value = 'Sponsor equity > 0';
  audit.getCell(4, 2).value = { formula: 'IF(SourcesUses!B13>0,"PASS","FAIL")' };
  audit.getCell(5, 1).value = 'BS balance Y5 abs check < 1';
  audit.getCell(5, 2).value = { formula: 'IF(ABS(BS!G10)<1,"PASS","FAIL")' };
  audit.getCell(6, 1).value = 'MOIC > 0';
  audit.getCell(6, 2).value = { formula: 'IF(OpsDebtReturns!B27>0,"PASS","FAIL")' };
  addPassFailCF(audit, 'B2:B6');

  addNamedRange(wb, 'Sponsor_IRR', 'OpsDebtReturns', 'B28');
  addNamedRange(wb, 'Entry_EBITDA', 'Assumptions', 'B2');

  const tech = wb.addWorksheet('TechIndex');
  tech.getColumn(1).width = 28;
  tech.getColumn(2).width = 50;
  [
    ['SeedFromM01 bridge', 'Holden2015_Ch10 — MSFT SEC ratios → LBO drivers'],
    ['Sources & Uses', 'Proctor2010_Ch6; Holden2015_Ch14'],
    ['Debt schedule / sweep', 'Proctor2010; Allman2009_Ch5'],
    ['Light IS/BS', 'Proctor2010_Ch8-9'],
    ['IRR / MOIC', 'Proctor2010_Ch13'],
    ['Waterfall priority', 'Allman2009_Ch4-6'],
    ['Sensitivity grids', 'Griffiths2024_Ch14 — build-time precompute'],
    ['Revolver / covenants', 'DEFERRED — Allman2009_Ch5'],
    ['Excel Data Table object', 'DEFERRED — use desktop What-If for live recalc'],
  ].forEach((t, i) => {
    tech.getCell(i + 2, 1).value = t[0];
    tech.getCell(i + 2, 2).value = t[1];
  });

  const irrAtExit11 = entryMults.map((entryM) =>
    computeLboReturns({ ...baseParams, entryMult: entryM, exitMult: 11 }).irr
  );
  addBarChart(wb, sens, {
    name: 'm03_irr_sensitivity',
    title: 'IRR vs entry multiple (exit=11x)',
    ylabel: 'IRR',
    labels: entryMults.map(String),
    values: irrAtExit11,
    anchor: { col: 7, row: 0 },
  });

  await wb.xlsx.writeFile(OUT);
  console.log('Wrote', OUT);
}

build().catch((e) => {
  console.error(e);
  process.exit(1);
});
