# Rouah & Vainberg — Option Pricing Models and Volatility Using Excel-VBA

## Bibliographic header

| Field | Value |
|---|---|
| Title | Option Pricing Models and Volatility Using Excel-VBA |
| Authors | Fabrice Douglas Rouah, Gregory Vainberg |
| Year | 2007 |
| Publisher | John Wiley & Sons |
| ISBN | 978-0-471-79464-6 |
| Pages | 458 |
| Citation key | `Rouah2007` |

## Purpose for this portfolio

Deepest **options + volatility** implementation guide in the prep set: lattices beyond CRR, Gram-Charlier, **Heston**, HN-GARCH, Greeks, exotics, parameter estimation, **implied vol**, **model-free IV / VIX construction**, model-free higher moments, volatility returns / variance swaps.

## Chapter-by-chapter map

### Mathematical preliminaries

| Ch | Title | Techniques | Portfolio use |
|---|---|---|---|
| 1 | Complex numbers, roots, Nelder–Mead, cubic splines | Numerics toolkit | Heston / IV solvers |
| 2 | Numerical integration | Accurate quadrature for CF integrals | Heston pricing |

### Option pricing

| Ch | Title | Techniques | Portfolio use |
|---|---|---|---|
| 3 | Lattice methods | Binomial/trinomial, implied trees, flexible binomial, LR, Edgeworth, adapted mesh | **Model 02** |
| 4 | BS, Gram-Charlier, Practitioner BS | Skewness/kurtosis; DVF regression IV into BS | Model 02 smile |
| 5 | Heston (1993) | Stochastic vol; complex integral call price | Model 02 stretch |
| 6 | Heston–Nandi GARCH | Discrete-time SV; GARCH(1,1) forecast; vol term structure | Model 02 / crypto vol |
| 7 | Greeks | Closed form + tree + finite differences | **Model 02** |
| 8 | Exotics | Barriers (tree issues), Asian, lookback, digitals | Model 02 vignette |
| 9 | Parameter estimation | Loss-function calibration to market prices | Model 02 calibration |

### Volatility and higher moments

| Ch | Title | Techniques | Portfolio use |
|---|---|---|---|
| 10 | Implied volatility | Root-finding; smile from Heston/GC | **Model 02** |
| 11 | Model-free implied volatility | Whole cross-section; truncation/discretization bias; **VIX-style** | **Model 02 core** |
| 12 | Model-free higher moments | Skew/kurtosis integrals + interp/extrap | Model 02 |
| 13 | Volatility returns | Straddles, zero-beta straddles, delta-hedged gains, variance swaps | Model 02 / Taleb bridge |

Appendices: VBA primer; CD with IBM/Intel option data (historical sample; do not treat as live).

## Technique index

`ComplexNumerics`, `NumericalIntegration`, `BinomialTree`, `TrinomialTree`, `LeisenReimer`, `GramCharlier`, `PractitionerBS`, `Heston`, `HestonNandiGARCH`, `Greeks`, `FiniteDifferenceGreeks`, `BarrierOptions`, `AsianOptions`, `Lookback`, `DigitalOptions`, `Calibration`, `ImpliedVol`, `ModelFreeIV`, `VIX`, `ModelFreeMoments`, `VarianceSwap`, `DeltaHedgedGains`

## Algorithms worth implementing

1. **Implied vol** (Ch.10) — Brent/Newton on BS price residual.
2. **Model-free IV** (Ch.11) — integral of OTM option prices over strikes; bias controls.
3. **VIX-style estimator** (Ch.11) — discrete MFIV on listed strikes.
4. **CRR / LR / barrier trees** (Ch.3, 8).
5. **Heston call** (Ch.5) — characteristic function + numerical integration (optional stretch).
6. **Finite-difference Greeks** (Ch.7) — bump-and-reprice vs closed form.

## Citation keys

`Rouah2007_Ch01` … `Rouah2007_Ch13`; primary: `Rouah2007_Ch03`, `Rouah2007_Ch10`, `Rouah2007_Ch11`

## Gaps / caveats

- Equity options focus; intentionally excludes interest-rate options.
- 2007 code/Excel UI; rebuild with modern Excel + optional VBA paste-ins.
- Live vol surfaces need commercial chains—portfolio uses synthetic + documented free snapshots.
- CD option dumps are stale; treat as method demos only.
