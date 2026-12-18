# Case 04 — Portfolio Optimization & Risk

## Question

Given a small asset universe and (optionally) Fama–French factor context, what are portfolio **mean, volatility, Sharpe, and parametric VaR**, which **frontier points** minimize variance for target returns, and how does a simple **style / factor exposure** block read using French FF5?

## Algorithm (breadcrumbed)

1. Load asset expected returns, vols, and correlation matrix (`Jackson2001_Ch6`).
2. Compute \(w^\top\mu\) and \(w^\top\Sigma w\) with Excel formulas (`Jackson2001_Ch6`).
3. Sharpe vs \(r_f\); parametric 95% VaR under normality (`Jackson2001_Ch7`).
4. **Efficient points**: grid of target returns → min-variance weights (analytical 2-fund or Solver instructions) (`Jackson2001_Ch6`, `Griffiths2024_Ch14`).
5. Ingest `french_ff5_monthly_tail.csv` (`FrenchDataLibrary`, `FamaFrench2015`).
6. **Style / factor block**: regress demo portfolio excess returns on Mkt-RF, SMB, HML (and RMW/CMA if present) — coefficients as style weights (`Jackson2001_Ch8`).
7. Audit: weights sum to 1; variance ≥ 0; VaR defined.

## Evidence for design choices

| Claim | Evidence |
|---|---|
| Mean–variance frontier via Solver / HL | Jackson Ch.6 (`Jackson2001_Ch6`) |
| FF5 factors | Fama & French (2015) (`FamaFrench2015`) |
| Style analysis | Jackson Ch.8 (`Jackson2001_Ch8`) |

## Assumption register

| Input | Sensitivity |
|---|---|
| Asset E[r], σ, correlations | Frontier shape |
| Weights | Sharpe / VaR |
| \(r_f\) | Sharpe |
| FF5 sample window | Style betas stability |

## Replication

```bash
python scripts/fetch/fetch_french.py
node scripts/build/build_model_04.js
# Check: Audit weight sum PASS; Frontier table; Style sheet uses French CSV
```

## Limitations

- Four-asset demo; not a live ETF universe.
- Normal VaR understates fat tails.
- Style block uses short FF5 tail — illustrative, not institutional attribution.

## Workbook

`models/04_Portfolio_Risk.xlsx`
