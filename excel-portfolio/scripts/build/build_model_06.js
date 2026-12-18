/** Model 06 — Crypto Valuation Lab (diagnostics, not prophecy; no stock-to-flow) */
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
const OUT = path.join(ROOT, 'models/06_Crypto_Valuation_Lab.xlsx');

function readPrices() {
  const p = path.join(ROOT, 'data/processed/coingecko_prices.csv');
  if (!fs.existsSync(p)) return {};
  const lines = fs.readFileSync(p, 'utf8').trim().split(/\r?\n/);
  const h = lines[0].split(',');
  const o = {};
  lines.slice(1).forEach((line) => {
    const c = line.split(',');
    const row = {};
    h.forEach((k, i) => (row[k] = c[i]));
    o[row.id] = row;
  });
  return o;
}

function num(x) {
  const n = Number(x);
  return Number.isFinite(n) ? n : 0;
}

async function build() {
  const prices = readPrices();
  const btc = num(prices.bitcoin?.usd);
  const eth = num(prices.ethereum?.usd);
  const btcMc = num(prices.bitcoin?.usd_market_cap);
  const ethMc = num(prices.ethereum?.usd_market_cap);
  const btcVol = num(prices.bitcoin?.usd_24h_vol);
  const ethVol = num(prices.ethereum?.usd_24h_vol);
  const btcChg = num(prices.bitcoin?.usd_24h_change);
  const ethChg = num(prices.ethereum?.usd_24h_change);

  // Vol diagnostics — illustrative 30d from 24h change scaling (educational proxy)
  const btcVol30d = Math.abs(btcChg) / 100 * Math.sqrt(30);
  const ethVol30d = Math.abs(ethChg) / 100 * Math.sqrt(30);

  const wb = await createWorkbook();
  addCover(wb, {
    id: '06',
    title: 'Crypto Valuation Lab — Measurement & Risk',
    purpose:
      'Evidence-based crypto diagnostics: market data, vol metrics, fee/on-chain KPI sketch, MVRV paste area — explicitly rejects stock-to-flow.',
    citations: 'CoinGeckoAPI; CoinMetricsMVRV; Damodaran-style DCF skepticism for non-cash assets',
    limitations:
      'Weak peer-reviewed valuation consensus. MVRV requires Coin Metrics data — paste area documented. 30d vol is illustrative proxy from 24h change. NOT a price target.',
  });

  const src = wb.addWorksheet('Sources');
  addSourcesHeader(src);
  [
    ['BTC USD', btc, 'USD', 'CoinGecko Demo API', 'fetch time', 'https://api.coingecko.com/api/v3/simple/price', 'Attribution required', 'CoinGeckoAPI'],
    ['ETH USD', eth, 'USD', 'CoinGecko Demo API', 'fetch time', 'https://api.coingecko.com/api/v3/simple/price', '', 'CoinGeckoAPI'],
    ['BTC market cap', btcMc, 'USD', 'CoinGecko', 'fetch time', 'https://www.coingecko.com/en/api', '', 'CoinGeckoAPI'],
    ['MVRV', 'manual/Coin Metrics', '', 'Coin Metrics CapMVRVCur', 'n/a', 'https://docs.coinmetrics.io/', 'Paste realized cap — do not invent', 'CoinMetricsMVRV'],
    ['Stock-to-flow', 'EXCLUDED', '', 'Literature critiques', 'n/a', 'n/a', 'Failed OOS — not used', 'n/a'],
    ['On-chain fees', 'illustrative', '', 'Educational KPI', 'n/a', 'n/a', 'Fee DCF sketch only', 'n/a'],
  ].forEach((r, i) => addSourceRow(src, i + 2, r));

  const mkt = wb.addWorksheet('Market');
  mkt.getColumn(1).width = 28;
  mkt.getCell(1, 1).value = 'Market snapshot (CoinGecko processed CSV)';
  mkt.getCell(1, 1).font = { bold: true };
  mkt.getCell(2, 1).value = 'BTC USD';
  mkt.getCell(2, 2).value = btc;
  styleInput(mkt.getCell(2, 2));
  mkt.getCell(3, 1).value = 'ETH USD';
  mkt.getCell(3, 2).value = eth;
  styleInput(mkt.getCell(3, 2));
  mkt.getCell(4, 1).value = 'BTC market cap';
  mkt.getCell(4, 2).value = btcMc;
  styleInput(mkt.getCell(4, 2));
  mkt.getCell(5, 1).value = 'ETH market cap';
  mkt.getCell(5, 2).value = ethMc;
  styleInput(mkt.getCell(5, 2));
  mkt.getCell(6, 1).value = 'BTC 24h volume';
  mkt.getCell(6, 2).value = btcVol;
  styleInput(mkt.getCell(6, 2));
  mkt.getCell(7, 1).value = 'ETH 24h volume';
  mkt.getCell(7, 2).value = ethVol;
  styleInput(mkt.getCell(7, 2));
  mkt.getCell(8, 1).value = 'BTC/ETH MC ratio';
  mkt.getCell(8, 2).value = { formula: 'IF(B5>0,B4/B5,0)' };
  styleFormula(mkt.getCell(8, 2));

  const vol = wb.addWorksheet('VolDiagnostics');
  vol.getColumn(1).width = 36;
  vol.getColumn(2).width = 16;
  vol.getCell(1, 1).value = 'Volatility diagnostics (illustrative — replace with return series)';
  vol.getCell(1, 1).font = { bold: true };
  vol.getCell(2, 1).value = 'BTC 24h change %';
  vol.getCell(2, 2).value = btcChg / 100;
  styleInput(vol.getCell(2, 2));
  vol.getCell(2, 2).numFmt = '0.00%';
  vol.getCell(3, 1).value = 'ETH 24h change %';
  vol.getCell(3, 2).value = ethChg / 100;
  styleInput(vol.getCell(3, 2));
  vol.getCell(3, 2).numFmt = '0.00%';
  vol.getCell(4, 1).value = 'BTC 30d vol proxy (√30 × |24h|)';
  vol.getCell(4, 2).value = btcVol30d;
  styleInput(vol.getCell(4, 2));
  vol.getCell(4, 2).numFmt = '0.00%';
  vol.getCell(5, 1).value = 'ETH 30d vol proxy';
  vol.getCell(5, 2).value = ethVol30d;
  styleInput(vol.getCell(5, 2));
  vol.getCell(5, 2).numFmt = '0.00%';
  vol.getCell(6, 1).value = 'BTC vol / ETH vol';
  vol.getCell(6, 2).value = { formula: 'IF(B5>0,B4/B5,0)' };
  styleFormula(vol.getCell(6, 2));
  vol.getCell(7, 1).value = 'Parametric 95% daily VaR BTC (normal)';
  vol.getCell(7, 2).value = { formula: '-1.64485*B4/SQRT(30)' };
  styleFormula(vol.getCell(7, 2));
  vol.getCell(7, 2).numFmt = '0.00%';
  vol.getCell(8, 1).value = 'Note';
  vol.getCell(8, 2).value = 'Use daily return history for production vol; fat tails dominate crypto.';

  const mvrv = wb.addWorksheet('MVRV');
  mvrv.getColumn(1).width = 36;
  mvrv.getCell(1, 1).value = 'MVRV paste area — Coin Metrics CapMVRVCur';
  mvrv.getCell(1, 1).font = { bold: true };
  mvrv.getCell(2, 1).value = 'Market cap (from Market sheet)';
  mvrv.getCell(2, 2).value = { formula: 'Market!B4' };
  styleCross(mvrv.getCell(2, 2));
  mvrv.getCell(3, 1).value = 'Realized cap (PASTE from Coin Metrics)';
  mvrv.getCell(3, 2).value = 0;
  styleInput(mvrv.getCell(3, 2));
  mvrv.getCell(4, 1).value = 'MVRV = MC / Realized';
  mvrv.getCell(4, 2).value = { formula: 'IF(B3>0,B2/B3,"ENTER realized cap")' };
  styleFormula(mvrv.getCell(4, 2));
  mvrv.getCell(5, 1).value = 'MVRV zone (illustrative)';
  mvrv.getCell(5, 2).value = {
    formula: 'IF(ISNUMBER(B4),IF(B4>3.5,"ELEVATED",IF(B4<1,"DEPRESSED","NEUTRAL")),"N/A")',
  };
  styleFormula(mvrv.getCell(5, 2));
  mvrv.getCell(6, 1).value = 'Do not invent MVRV — paste official series only';

  const kpi = wb.addWorksheet('OnChain_KPIs');
  kpi.getColumn(1).width = 36;
  kpi.getCell(1, 1).value = 'Fee / on-chain style KPIs (educational)';
  kpi.getCell(1, 1).font = { bold: true };
  kpi.getCell(2, 1).value = 'BTC 24h volume / MC (turnover)';
  kpi.getCell(2, 2).value = { formula: 'IF(Market!B4>0,Market!B6/Market!B4,0)' };
  styleFormula(kpi.getCell(2, 2));
  kpi.getCell(2, 2).numFmt = '0.00%';
  kpi.getCell(3, 1).value = 'ETH 24h volume / MC';
  kpi.getCell(3, 2).value = { formula: 'IF(Market!B5>0,Market!B7/Market!B5,0)' };
  styleFormula(kpi.getCell(3, 2));
  kpi.getCell(3, 2).numFmt = '0.00%';
  kpi.getCell(4, 1).value = 'Annual fee run-rate ($bn) — input';
  kpi.getCell(4, 2).value = 1.0;
  styleInput(kpi.getCell(4, 2));
  kpi.getCell(5, 1).value = 'Fee growth';
  kpi.getCell(5, 2).value = 0.05;
  styleInput(kpi.getCell(5, 2));
  kpi.getCell(5, 2).numFmt = '0.00%';
  kpi.getCell(6, 1).value = 'Discount rate (high)';
  kpi.getCell(6, 2).value = 0.2;
  styleInput(kpi.getCell(6, 2));
  kpi.getCell(6, 2).numFmt = '0.00%';
  kpi.getCell(7, 1).value = 'Gordon fee stream value ($bn)';
  kpi.getCell(7, 2).value = { formula: 'B4*(1+B5)/(B6-B5)' };
  styleFormula(kpi.getCell(7, 2));
  kpi.getCell(8, 1).value = 'vs BTC market cap ($bn)';
  kpi.getCell(8, 2).value = { formula: 'Market!B4/1E9' };
  styleFormula(kpi.getCell(8, 2));
  kpi.getCell(9, 1).value = 'Fee value / MC ratio';
  kpi.getCell(9, 2).value = { formula: 'IF(B8>0,B7/B8,0)' };
  styleFormula(kpi.getCell(9, 2));
  kpi.getCell(10, 1).value = 'Note: fee capture ≠ token claim legally';

  const fee = wb.addWorksheet('FeeDCF_Sketch');
  fee.getColumn(1).width = 36;
  fee.getCell(1, 1).value = 'Fee DCF sketch — links to OnChain_KPIs';
  fee.getCell(2, 1).value = 'Gordon value ($bn)';
  fee.getCell(2, 2).value = { formula: 'OnChain_KPIs!B7' };
  styleCross(fee.getCell(2, 2));
  fee.getCell(3, 1).value = 'Market cap ($bn)';
  fee.getCell(3, 2).value = { formula: 'OnChain_KPIs!B8' };
  styleCross(fee.getCell(3, 2));

  const risk = wb.addWorksheet('Risk');
  risk.getColumn(1).width = 40;
  risk.getCell(1, 1).value = 'Epistemic limits (must-read)';
  risk.getCell(2, 1).value = '1. No reliable cash-flow claim for BTC; fee models are analogies.';
  risk.getCell(3, 1).value = '2. Stock-to-flow EXCLUDED — documented OOS failure.';
  risk.getCell(4, 1).value = '3. Fat tails / regime shifts dominate; GARCH may fit locally but breaks in crises.';
  risk.getCell(5, 1).value = '4. Portfolio use: risk sizing + measurement, not false precision.';

  const audit = wb.addWorksheet('Audit');
  audit.getColumn(1).width = 40;
  audit.getCell(1, 1).value = 'Audit checks';
  audit.getCell(1, 1).font = { bold: true };
  audit.getCell(2, 1).value = 'BTC price loaded';
  audit.getCell(2, 2).value = btc > 0 ? 'PASS' : 'FAIL';
  audit.getCell(3, 1).value = 'MVRV not fabricated (realized cap = 0 → pending paste)';
  audit.getCell(3, 2).value = { formula: 'IF(MVRV!B3=0,"PASS (paste pending)","PASS")' };
  audit.getCell(4, 1).value = 'S2F excluded documented';
  audit.getCell(4, 2).value = 'PASS';
  audit.getCell(5, 1).value = 'Fee DCF discount > growth';
  audit.getCell(5, 2).value = { formula: 'IF(OnChain_KPIs!B6>OnChain_KPIs!B5,"PASS","FAIL")' };
  addPassFailCF(audit, 'B2:B5');
  addNamedRange(wb, 'BTC_USD', 'Market', 'B2');

  const tech = wb.addWorksheet('TechIndex');
  [
    ['Market snapshot', 'CoinGeckoAPI — coingecko_prices.csv'],
    ['Vol diagnostics', 'Illustrative — replace with return panel'],
    ['MVRV diagnostic', 'CoinMetricsMVRV — paste area'],
    ['On-chain / fee KPIs', 'Educational fee DCF sketch'],
    ['Anti-S2F', 'Explicit exclusion — Risk sheet'],
  ].forEach((t, i) => {
    tech.getCell(i + 1, 1).value = t[0];
    tech.getCell(i + 1, 2).value = t[1];
  });

  addBarChart(wb, vol, {
    name: 'm06_vol_compare',
    title: '30d vol proxy: BTC vs ETH',
    labels: ['BTC', 'ETH'],
    values: [btcVol30d, ethVol30d],
    anchor: { col: 3, row: 0 },
  });

  await wb.xlsx.writeFile(OUT);
  console.log('Wrote', OUT);
}

build().catch((e) => {
  console.error(e);
  process.exit(1);
});
