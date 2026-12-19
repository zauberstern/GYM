# Resource Index — Technique → Book → Portfolio Model

Cross-map for building and reviewing portfolio artifacts. Digests live alongside this file.

## Resources

| Digest | Key | Primary role |
|---|---|---|
| [jackson-staunton.md](jackson-staunton.md) | `Jackson2001` | Portfolio math, trees, BS, MC, smile |
| [holden-corporate-finance.md](holden-corporate-finance.md) | `Holden2015` | Five-method valuation, CoE, real options |
| [proctor-financial-models.md](proctor-financial-models.md) | `Proctor2010` | 3-statement engine, FCF, cap table |
| [rouah-vainberg-options-vol.md](rouah-vainberg-options-vol.md) | `Rouah2007` | Advanced options, MFIV, Heston |
| [taleb-dynamic-hedging.md](taleb-dynamic-hedging.md) | `Taleb1997` | Discrete hedging / liquidity realism |
| [allman-reverse-engineering.md](allman-reverse-engineering.md) | `Allman2009` | Waterfalls, CE, prospectus discipline |
| [griffiths-excel-cookbook.md](griffiths-excel-cookbook.md) | `Griffiths2024` | Modern Excel craft |
| [mount-modern-data-analytics.md](mount-modern-data-analytics.md) | `Mount2024` | PQ / PP / DAX / Python assist |
| [09-bacon-portfolio-performance-attribution.md](09-bacon-portfolio-performance-attribution.md) | `Bacon2023` | TWRR/MWRR, GIPS, Information/Sortino & Brinson-Fachler multi-period attribution |

## Technique → implementation

| Technique | Book chapters | Models | Status |
|---|---|---|---|
| Three-statement + FCF | Proctor 2–9; Holden 17 | **01**, **03**, **05** | Done (simplified linked IS/BS/CFS) |
| Five-method valuation (APV/FCFE/FCFF/DDM/RI) | Holden 10 | **01** | Done (tolerances on Audit) |
| WACC / CAPM / beta methods | Holden 8; Jackson 7; Griffiths 10 | **01**, **05** | Done (Beta sheet + CRP on 05) |
| Comps / forward earnings multiples | Liu et al. 2002; Holden | **01** | Done (illustrative PE) |
| Monte Carlo + antithetics | Jackson 12 | **01** | Done |
| Real-options vignette | Holden 22 | **01** | Done (scorecard sheet) |
| CRR / LR trees | Jackson 10; Rouah 3 | **02** | Done |
| Black–Scholes + FD Greeks | Jackson 11; Rouah 7 | **02** | Done |
| Implied vol | Jackson 13; Rouah 10 | **02** | Done (+ GoalSeek note) |
| Model-free IV + higher moments | Rouah 11 | **02** | Done |
| Exotic vignette | Jackson 12 | **02** | Done (digital / barrier) |
| CBOE VIX series | CBOE / FRED fallback | **02** | Done (`fetch_vix.py`) |
| Discrete hedging | Taleb; Boyle–Emanuel; Leland | **02** | Done |
| Heston CF | Rouah 5 | 02 | **Deferred** (TechIndex) |
| Live option chains | — | 02 | **Deferred** (honest limit) |
| LBO / sources-uses / returns / sensitivity | Proctor; Holden; Allman | **03** | Done (filled grid) |
| Liability waterfall / CE | Allman 4–6 | **03**, **07** | Done (07 = 12 periods) |
| Mean-variance frontier / VaR / style / Brinson-Fachler attribution | Jackson 6–8; Bacon 2–5; FF5 | **04** | Done (extend w/ GIPS TWRR + Carino linking) |
| Country risk premium | Damodaran CRP | **05** | Done (parsed) |
| Crypto diagnostics (MVRV etc.) | External; not S2F | **06** | Done |
| Structured reverse engineer | Allman 1–8 | **07** | Done |
| ProcessedData KPI dashboard | Mount / Griffiths | **08** | Done — **PQ/Data Model = plan deviation** (desktop follow-along only) |
| LET / LAMBDA libraries | Griffiths 17 | **01**, **02** | Done (`LambdaLib`) |
| Named ranges / validation / CF / charts | MODELING.md | 01–08 | Done (charts = embedded PNG) |
| Solver optimization | Griffiths 14; Jackson 6 | 02, 04 | Documented (desktop Solver) |

## Model build order

1. Digests (this folder)  
2. Fetch spine (`scripts/fetch/`)  
3. Model 01 → 02 → 03  
4. Models 04–08 (Phase 3)

## Copyright note

Digests paraphrase structure and techniques for portfolio engineering. Do not reproduce long copyrighted passages or publisher CD/workbook binaries.
