# Case 03 — LBO Case

## Question

For a hypothetical private target with given entry EBITDA and leverage, what **sponsor IRR/MOIC** emerges after a five-year hold with cash sweep, how do proceeds split in a simplified **exit waterfall**, and how does IRR move across an **entry×exit multiple** sensitivity grid?

## Algorithm (breadcrumbed)

1. **Seed operating ratios** from Model 01 / SEC-derived margins where available (`Holden2015_Ch10` bridge; Sources).
2. **Sources & Uses** — EV = EBITDA × entry multiple; debt = EBITDA × leverage; sponsor equity plugs (`Proctor2010`, `Holden2015_Ch14`).
3. **Operating forecast** — revenue growth, margin, WC, Capex (`Proctor2010_Ch2-9`).
4. **Debt schedule** — interest, mandatory amort, excess cash sweep to senior (`Allman2009_Ch5`).
5. **Light IS/BS bridge** for exit year clarity (`Proctor2010_Ch8`).
6. **Exit** — exit EV = exit multiple × Y5 EBITDA; equity = EV − net debt.
7. **Returns** — MOIC, IRR (`Proctor2010_Ch13`).
8. **Waterfall** — ownership split mgmt vs sponsor (`Allman2009_Ch4`, `Proctor2010_Ch14`).
9. **Sensitivity** — filled entry/exit multiple grid of IRR (`Griffiths2024_Ch14`).

## Evidence for design choices

| Claim | Evidence |
|---|---|
| Reverse-engineer cash priority, not ratings alone | Allman (2009) preface / Ch.1 (`Allman2009`) |
| LBO returns need explicit debt schedule | Proctor valuation / capital chapters (`Proctor2010_Ch13`) |

## Assumption register

| Input | Demo | Sensitivity |
|---|---|---|
| Entry EBITDA | $500mm | Scales EV and debt |
| Entry / exit EV/EBITDA | 12× / 11× | Dominant IRR driver (see Sensitivity sheet) |
| Senior / sub leverage | 4.5× / 1.5× | Interest & sweep capacity |
| Revenue growth, EBITDA margin | 8% / 25% | FCF and deleveraging speed |
| Tax, Capex/Rev, ΔNWC/ΔRev | 25% / 4% / 5% | FCF |
| Hold period | 5 years | IRR compounding |

Not an LBO of MSFT — ratios are educational analogies only.

## Replication

```bash
node scripts/build/build_model_01.js   # produces ratio seed inputs if used
node scripts/build/build_model_03.js
# Open models/03_LBO_Case.xlsx
# Check: Audit Sources=Uses PASS; OpsDebtReturns!B28 IRR; Sensitivity grid filled
```

## Limitations

- Synthetic target; financing terms stylized; no revolver grid, covenants, or PIK toggle complexity.
- Sensitivity grid is formula-approximated IRR surface (not Excel Data Table object).

## Workbook

`models/03_LBO_Case.xlsx`
