/**
 * Shared exceljs helpers: colors, cover/sources, craft (names, validation, CF, charts).
 */
const { spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');
const ExcelJS = require('exceljs');

const BLUE = '0000FF';
const BLACK = '000000';
const GREEN = '008000';
const YELLOW = 'FFFF99';
const ROOT = path.join(__dirname, '../..');
const PYTHON = path.join(ROOT, '.venv/bin/python');

function inputFont() {
  return { color: { argb: BLUE }, bold: false };
}
function formulaFont() {
  return { color: { argb: BLACK } };
}
function crossFont() {
  return { color: { argb: GREEN } };
}

function styleInput(cell) {
  cell.font = inputFont();
  cell.fill = { type: 'pattern', pattern: 'solid', fgColor: { argb: YELLOW } };
}

function styleFormula(cell) {
  cell.font = formulaFont();
}

function styleCross(cell) {
  cell.font = crossFont();
}

async function createWorkbook() {
  const wb = new ExcelJS.Workbook();
  wb.creator = 'Excel Finance Portfolio';
  wb.created = new Date();
  wb.calcProperties = wb.calcProperties || {};
  wb.calcProperties.fullCalcOnLoad = true;
  return wb;
}

function addCover(wb, meta) {
  const ws = wb.addWorksheet('Cover');
  ws.getColumn(1).width = 28;
  ws.getColumn(2).width = 80;
  const rows = [
    ['Title', meta.title],
    ['Model ID', meta.id],
    ['Purpose', meta.purpose],
    ['Audience', 'Generalist finance / Excel skill demonstration'],
    ['Excel version', 'Microsoft 365 (recommended)'],
    ['Standards', 'standards/MODELING.md — blue inputs, black formulas, green cross-sheet'],
    ['Not investment advice', 'Educational demonstration only. No recommendation to buy/sell.'],
    ['Primary citations', meta.citations],
    ['Data as-of', meta.dataAsOf || 'See Sources sheet'],
    ['Limitations', meta.limitations || ''],
    ['Deferred / plan notes', meta.deferred || 'See TechIndex for stretch items (e.g. Heston).'],
  ];
  rows.forEach((r, i) => {
    ws.getCell(i + 1, 1).value = r[0];
    ws.getCell(i + 1, 1).font = { bold: true };
    ws.getCell(i + 1, 2).value = r[1];
  });
  return ws;
}

function addSourcesHeader(ws) {
  const headers = ['Item', 'Value', 'Unit', 'Source', 'AsOf', 'URL', 'MethodNote', 'CitationKey'];
  headers.forEach((h, i) => {
    const c = ws.getCell(1, i + 1);
    c.value = h;
    c.font = { bold: true };
  });
  [28, 16, 12, 28, 14, 50, 40, 22].forEach((w, i) => {
    ws.getColumn(i + 1).width = w;
  });
}

function addSourceRow(ws, row, data) {
  data.forEach((v, i) => {
    const cell = ws.getCell(row, i + 1);
    cell.value = v;
    if (i === 1 && typeof v === 'number') styleInput(cell);
  });
}

/** Define a workbook named range on a single cell address like 'WACC'!$B$11 */
function addNamedRange(wb, name, sheetName, cellAddress) {
  // exceljs DefinedNames.add(locStr, name) — location first
  const addr = cellAddress.startsWith('$') ? cellAddress : `$${cellAddress.replace(/([A-Z]+)(\d+)/i, '$$$1$$$2')}`;
  const loc = `${sheetName}!${addr.includes('$') ? addr : `$${addr}`}`;
  // normalize A1 -> $A$1
  const m = cellAddress.replace(/\$/g, '').match(/^([A-Za-z]+)(\d+)$/);
  const locNorm = m ? `${sheetName}!$${m[1].toUpperCase()}$${m[2]}` : loc;
  wb.definedNames.add(locNorm, name);
}

/** Dropdown validation on a cell */
function addListValidation(ws, cellRef, formulaeList) {
  ws.getCell(cellRef).dataValidation = {
    type: 'list',
    allowBlank: true,
    formulae: [formulaeList],
    showErrorMessage: true,
    errorTitle: 'Invalid',
    error: 'Choose from the list',
  };
}

/** Conditional formatting for PASS/FAIL text in a range */
function addPassFailCF(ws, ref) {
  ws.addConditionalFormatting({
    ref,
    rules: [
      {
        type: 'containsText',
        operator: 'containsText',
        text: 'PASS',
        priority: 1,
        style: { fill: { type: 'pattern', pattern: 'solid', bgColor: { argb: 'FFC6EFCE' } } },
      },
      {
        type: 'containsText',
        operator: 'containsText',
        text: 'FAIL',
        priority: 2,
        style: { fill: { type: 'pattern', pattern: 'solid', bgColor: { argb: 'FFFFC7CE' } } },
      },
    ],
  });
}

/**
 * Embed a bar-chart PNG (exceljs cannot create native Excel chart objects).
 * opts: { title, ylabel, labels, values, anchor: { col, row }, width?, height? }
 * Returns true if image embedded.
 */
function addBarChart(wb, ws, opts) {
  const labels = opts.labels || [];
  const values = opts.values || [];
  if (!labels.length || labels.length !== values.length) return false;
  const outDir = path.join(ROOT, 'data/processed/charts');
  fs.mkdirSync(outDir, { recursive: true });
  const safe = (opts.name || 'chart').replace(/[^\w.-]+/g, '_');
  const pngPath = path.join(outDir, `${safe}.png`);
  const r = spawnSync(
    PYTHON,
    [
      path.join(__dirname, 'make_chart_png.py'),
      '--out',
      pngPath,
      '--title',
      opts.title || '',
      '--ylabel',
      opts.ylabel || '',
      '--data',
      JSON.stringify({ labels, values }),
    ],
    { encoding: 'utf8' }
  );
  if (r.status !== 0 || !fs.existsSync(pngPath)) {
    ws.getCell(opts.noteCell || 'A50').value =
      `Chart image unavailable: ${(r.stderr || r.stdout || '').slice(0, 200)}`;
    return false;
  }
  const imgId = wb.addImage({ filename: pngPath, extension: 'png' });
  const col = (opts.anchor && opts.anchor.col) || 4;
  const row = (opts.anchor && opts.anchor.row) || 1;
  ws.addImage(imgId, {
    tl: { col, row },
    ext: { width: opts.width || 480, height: opts.height || 240 },
  });
  return true;
}

function addLambdaLibSheet(wb, extras = []) {
  const ws = wb.addWorksheet('LambdaLib');
  ws.getColumn(1).width = 28;
  ws.getColumn(2).width = 72;
  ws.getCell(1, 1).value = 'LET / LAMBDA library (Microsoft 365)';
  ws.getCell(1, 1).font = { bold: true };
  ws.getCell(2, 1).value =
    'Griffiths2024_Ch17: define via Formulas → Name Manager, or evaluate inline. Cells below show patterns.';
  ws.getCell(4, 1).value = 'WACC_LAMBDA pattern';
  ws.getCell(4, 2).value =
    '=LAMBDA(re,rd,t,wd, we*re+(1-we)*rd*(1-t))  with we=1-wd — register as named LAMBDA';
  ws.getCell(5, 1).value = 'Demo LET WACC pieces';
  ws.getCell(5, 2).value = { formula: 'LET(rf,0.05,erp,0.0442,beta,1.05,rf+beta*erp)' };
  styleFormula(ws.getCell(5, 2));
  ws.getCell(5, 2).numFmt = '0.00%';
  ws.getCell(6, 1).value = 'BS_CALL_LAMBDA pattern';
  ws.getCell(6, 2).value =
    '=LAMBDA(S,K,r,q,sig,T, LET(d1,(LN(S/K)+(r-q+0.5*sig^2)*T)/(sig*SQRT(T)), d2,d1-sig*SQRT(T), S*EXP(-q*T)*NORM.S.DIST(d1,TRUE)-K*EXP(-r*T)*NORM.S.DIST(d2,TRUE)))';
  ws.getCell(7, 1).value = 'Citation';
  ws.getCell(7, 2).value = 'Griffiths2024_Ch17';
  extras.forEach((e, i) => {
    ws.getCell(9 + i, 1).value = e[0];
    ws.getCell(9 + i, 2).value = e[1];
  });
  return ws;
}

module.exports = {
  ExcelJS,
  BLUE,
  BLACK,
  GREEN,
  YELLOW,
  styleInput,
  styleFormula,
  styleCross,
  createWorkbook,
  addCover,
  addSourcesHeader,
  addSourceRow,
  addNamedRange,
  addListValidation,
  addPassFailCF,
  addBarChart,
  addLambdaLibSheet,
};
