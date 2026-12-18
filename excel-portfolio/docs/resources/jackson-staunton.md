# Jackson & Staunton — Advanced Modelling in Finance Using Excel and VBA

## Bibliographic header

| Field | Value |
|---|---|
| Title | Advanced Modelling in Finance Using Excel and VBA |
| Authors | Mary Jackson, Mike Staunton |
| Year | 2001 |
| Publisher | John Wiley & Sons |
| ISBN | 0-471-49922-6 |
| Pages | 278 |
| Citation key | `Jackson2001` |

## Purpose for this portfolio

Primary source for **equities portfolio math**, **binomial option trees**, **Black–Scholes + Greeks**, **Monte Carlo with variance reduction**, **implied vol / smile**, and **term-structure / bond-option models**. VBA UDFs demonstrate how numerical finance moves into spreadsheet functions.

## Chapter-by-chapter map

### Part One — Advanced Modelling in Excel

| Ch | Title | Techniques | Portfolio use |
|---|---|---|---|
| 1 | Introduction | Asset-price assumptions, numerical methods overview | Framing |
| 2 | Advanced Excel functions | FREQUENCY, QUARTILE, normals, lookups, Data Tables, Solver, regression, Goal Seek, matrix algebra (`MMULT`, `MINVERSE`) | Model 01 sensitivity tables; Model 04 matrix covar |
| 3 | Introduction to VBA | Objects, macros, control structures, Solver frontier macro | Optional VBA paste-ins |
| 4 | VBA user-defined functions | Array UDFs, portfolio variance, binomial tree UDFs | Model 02 / 04 function patterns |

### Part Two — Equities

| Ch | Title | Techniques | Portfolio use |
|---|---|---|---|
| 5 | Intro to equities | Setup | — |
| 6 | Portfolio optimisation | Mean/variance, Solver efficient points, Huang–Litzenberger frontier, risk-free + risky mix | **Model 04** |
| 7 | Asset pricing | Single-index model, beta estimation, CAPM, Var-Cov matrices, VaR, horizon wealth, lognormal moments | **Model 01 WACC beta; Model 04 VaR** |
| 8 | Performance & attribution | Active/passive, style analysis, rolling style, confidence intervals | Model 04 stretch |

### Part Three — Options on Equities

| Ch | Title | Techniques | Portfolio use |
|---|---|---|---|
| 9 | Intro to equity options | BS genesis, hedge portfolios, risk-neutral, one-step binomial, put-call parity, dividends, Americans | Model 02 theory sheet |
| 10 | Binomial trees | Jarrow–Rudd, CRR, convergence, Leisen–Reimer, American CRR | **Model 02 core** |
| 11 | Black–Scholes | Spreadsheet BS, FX/commodities, Greeks, hedge portfolios, formal derivation | **Model 02 core** |
| 12 | Other numerical methods | Monte Carlo, antithetic, quasi-random, Greeks in MC, numerical integration | **Model 01 Monte Carlo; Model 02** |
| 13 | Non-normal & implied vol | Alt distributions, implied vol, skewness/kurtosis, volatility smile | **Model 02 IV / smile** |

### Part Four — Options on Bonds

| Ch | Title | Techniques | Portfolio use |
|---|---|---|---|
| 14 | Bond options intro | Term structure, YTM, Black bond option, duration/convexity | Yield-curve vignette |
| 15 | Interest rate models | Vasicek, CIR, European options on zeros/coupons | Advanced stretch |
| 16 | Matching the term structure | Log-normal/normal trees, Black–Derman–Toy | Advanced stretch |

### Appendix

Forecasting, ARIMA, splines, eigenvalues — supporting numerics.

## Technique index

`PortfolioMeanVariance`, `EfficientFrontier`, `CAPM`, `BetaRegression`, `VaR`, `CRR`, `LeisenReimer`, `BlackScholes`, `Greeks`, `MonteCarlo`, `Antithetic`, `QuasiRandom`, `ImpliedVol`, `VolSmile`, `Vasicek`, `CIR`, `BDT`, `DataTables`, `Solver`, `MatrixAlgebra`, `VBA_UDF`

## Algorithms worth implementing

1. **CRR tree** (Ch.10) — `u = exp(σ√Δt)`, `d = 1/u`, risk-neutral `p*`; American via early-exercise check.
2. **Leisen–Reimer** (Ch.10) — improved convergence for Europeans.
3. **BS closed form + Greeks** (Ch.11) — `d1`, `d2`, Δ, Γ, Θ, ν, ρ.
4. **Implied vol** (Ch.13) — Newton / Goal Seek on BS price.
5. **MC with antithetics** (Ch.12) — pair `Z` and `−Z` for European payoff mean.
6. **Efficient frontier via Solver** (Ch.6) — min variance s.t. target return.

## Citation keys

`Jackson2001_Ch2` … `Jackson2001_Ch16`, `Jackson2001_App`

## Gaps / caveats

- Published 2001: Excel UI and VBA patterns are dated; prefer modern dynamic arrays / `LAMBDA` (Griffiths) for new builds; keep Jackson for *numerical finance* content.
- Assumes lognormal returns; smile chapter is introductory vs Rouah’s model-free / Heston treatment.
- Bond-option section is useful conceptually but secondary to equity/vol flagships.
