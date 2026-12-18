# Sample outputs — expected Audit / key cells

Rebuild: `node scripts/build/build_all.js`. Open workbooks in **Microsoft 365** and allow full recalc (`fullCalcOnLoad` is set). LibreOffice may not evaluate `LAMBDA`/`LET`/`NORM.S.DIST` the same way — see `scripts/qa/libreoffice_smoke.sh`.

Tolerances: numeric cells ±1% relative unless noted; PASS/FAIL strings exact after recalc.

## Model 01 — US Integrated Valuation (MSFT)

| Check | Location | Expected |
|---|---|---|
| WACC > g | Audit | **PASS** |
| Methods within band | Audit | **PASS** or documented spread |
| Named `WACC_Point` | WACC!B11 | ~8–12% (depends on Damodaran/FRED fetch) |
| Antithetic MC mean | MonteCarlo | Scaled near FootballField FCFF |
| LambdaLib LET demo | LambdaLib!B5 | Finite % |

## Model 02 — Options & Volatility Lab

| Check | Location | Expected |
|---|---|---|
| Put-call parity | Audit!B2 | **PASS** |
| FD Δ vs analytic | Audit!B3 | **PASS** (\|FD−Δ\| < 1e-3) |
| Digital recon | Audit!B4 | **PASS** |
| VIX loaded | Audit!B7 | **PASS** (Sources!B10 ≈ latest CBOE) |
| N aligned | Audit!B8 | **PASS** |
| LR vs BS | LeisenReimer!B9 | ≪ CRR N=5 gap; small at N≈51 |

## Model 03 — LBO Case

| Check | Location | Expected |
|---|---|---|
| Sources = Uses | Audit | **PASS** |
| BS balance Y5 | Audit | **PASS** |
| Base MOIC / IRR | OpsDebtReturns | MOIC ≈ 2–3×; IRR ≈ 20–25% (seeded ratios) |
| Sensitivity grid | Sensitivity!B5:F9 | Filled IRRs (not blank) |

## Model 04 — Portfolio & Risk

| Check | Location | Expected |
|---|---|---|
| Weights sum | Audit | **PASS** |
| FF5 rows | Factors / Audit | ≥12 months from `french_ff5_monthly_tail.csv` |
| Frontier points | EfficientFrontier | Multiple (σ, return) rows |
| Style betas | StyleAnalysis!B2:B7 | Finite OLS coefficients |

## Model 05 — India Equity

| Check | Location | Expected |
|---|---|---|
| CRP loaded | Audit / Assumptions | India CRP ≈ **2.72%** from `damodaran_india_crp.csv` |
| WACC > g | Audit | **PASS** |
| Equity > 0 | Audit | **PASS** |

## Model 06 — Crypto Lab

| Check | Location | Expected |
|---|---|---|
| BTC loaded | Audit | **PASS** |
| MVRV paste | Audit | **PASS (paste pending)** if realized cap = 0 |
| S2F excluded | Audit / Risk | **PASS** / documented |

## Model 07 — Structured Credit

| Check | Location | Expected |
|---|---|---|
| 12 periods | Audit!B6 | **PASS** |
| Waterfall P1 & P12 | Audit | **PASS** |
| Senior bal ≥ 0 P12 | Audit | **PASS** |

## Model 08 — Modern Excel Analytics

| Check | Location | Expected |
|---|---|---|
| DGS10 / ERP / CRP / BTC | Audit | **PASS** when CSVs present |
| PQ limitation | Cover | States **plan deviation**: no embedded PQ/Data Model via exceljs |
| ProcessedData | Sheet | Live values from `data/processed/*.csv` snapshot |

## Deferred (must remain labeled — not “Done”)

- Heston CF pricing
- Live commercial option chains
- Interactive NSE scrape
- Embedded Power Query M / Power Pivot Data Model inside generated xlsx
