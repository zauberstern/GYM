# Holden — Excel Modeling in Corporate Finance (5th Global)

## Bibliographic header

| Field | Value |
|---|---|
| Title | Excel Modeling in Corporate Finance, Fifth Edition, Global Edition |
| Author | Craig W. Holden |
| Year | 2015 |
| Publisher | Pearson |
| ISBN | 978-1-292-05938-9 (print) |
| Pages | 230 |
| Citation key | `Holden2015` |

## Purpose for this portfolio

Canonical **corporate finance spreadsheet pedagogy**: TVM → valuation → capital structure → capital budgeting → financial planning → options/real options. **Chapter 10 five-method firm valuation equivalence** is the backbone of Model 01.

## Chapter-by-chapter map

### Part 1 — Time Value of Money (Ch.1–6)

Single cash flow, annuity, NPV constant/general discounting, loan amortization, lease vs buy. Techniques: timeline discounting, Excel `PV`/`FV`/`PMT`, sensitivity.

### Part 2 — Valuation (Ch.7–12)

| Ch | Title | Techniques | Portfolio use |
|---|---|---|---|
| 7 | Bond valuation | YTM, EAR/APR, duration, convexity, price sensitivity | Bond vignette |
| 8 | Cost of capital | Static CAPM & APT/ICAPM via **Fama–MacBeth** | **Model 01 WACC** |
| 9 | Stock valuation | Dividend discount model | Model 01 DDM |
| 10 | Firm & project valuation | **APV, FCFE, FCFF, DDM, Residual Income** — five equivalent methods for two-stage project | **Model 01 core** |
| 11–12 | Yield curve | Bills/strips, forwards, dynamic chart | Macro context |

### Part 3 — Capital Structure (Ch.13)

MM no tax / with tax; trade-off (tax shield vs distress). Feeds LBO capital-structure narrative (Model 03).

### Part 4 — Capital Budgeting (Ch.14–16)

Project NPV, WC, sensitivity, cost-reducing projects, break-even (accounting vs NPV).

### Part 5 — Financial Planning (Ch.17–19)

Full-scale Nike-style 10-K planning system, DuPont, life-cycle / Roth vs traditional.

### Part 6 — International (Ch.20)

Four parity conditions; FX forecasting.

### Part 7 — Options & Corporate Finance (Ch.21–24)

| Ch | Title | Techniques | Portfolio use |
|---|---|---|---|
| 21 | Binomial option pricing | Single → multi-period → RN → American w/ dividends → 50-step full-scale | Model 02 |
| 22 | Real options | Abandon, expand, contract, choose, compound | Model 01 vignette / Model 03 |
| 23 | Black–Scholes | Continuous dividend, implied vol | Model 02 |
| 24 | Debt & equity valuation | Option analogy for levered equity | Model 03 conceptual |

### Part 8 — Excel Skills (Ch.25)

Spin buttons, Solver/Analysis ToolPak, conditional formatting, 2D/3D charts.

## Technique index

`TVM`, `BondDuration`, `CAPM_FamaMacBeth`, `APT`, `DDM`, `APV`, `FCFE`, `FCFF`, `ResidualIncome`, `YieldCurve`, `MM_CapitalStructure`, `ProjectNPV`, `BreakEven`, `FinancialPlanning`, `DuPont`, `BinomialOptions`, `RealOptions`, `BlackScholes`, `ImpliedVol`, `DebtEquityOption`

## Algorithms worth implementing

1. **Five equivalent valuations** (Ch.10) — same cash-flow forecast; APV / FCFE / FCFF / DDM / RI must reconcile (within rounding).
2. **Fama–MacBeth cost of capital** (Ch.8) — rolling cross-section / time-series beta → CoE.
3. **Two-stage FCFF** — explicit horizon + growing perpetuity terminal value.
4. **Full-scale binomial** (Ch.21) — 50-step RN American with discrete dividends.
5. **Real option to abandon/expand** (Ch.22) — NPV vs expanded NPV.

## Citation keys

`Holden2015_Ch01` … `Holden2015_Ch25`; primary: `Holden2015_Ch08`, `Holden2015_Ch10`, `Holden2015_Ch21`, `Holden2015_Ch22`

## Gaps / caveats

- Plain-vanilla Excel emphasis (intentionally little VBA)—pair with Jackson/Rouah for heavy numerics.
- Data examples are mid-2010s; refresh with live SEC/FRED/Damodaran feeds.
- “Ready-To-Build” companion files are copyrighted—**do not copy**; rebuild from first principles with citations.
