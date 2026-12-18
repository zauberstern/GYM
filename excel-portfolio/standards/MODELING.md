# Modeling Standards

Conventions for all portfolio workbooks. Aligns with Wall Street Prep color coding and FAST Standard structural principles.

## Color coding (font)

| Cell type | Font color | Hex | Rule |
|---|---|---|---|
| Hard-coded inputs | Blue | `0000FF` | Numbers typed by the analyst |
| Formulas (same sheet) | Black | `000000` | Calculations referencing this sheet only |
| Cross-sheet references | Green | `008000` | Formulas that pull from another sheet |
| External workbook links | Red | `FF0000` | Links outside this file |

Optional: light-yellow fill (`FFFF99`) on input cells for scanability (Holden Ready-To-Build convention).

## Sheet layout (every model)

1. **Cover** — purpose, audience, Excel version (Microsoft 365), limitations, not-investment-advice
2. **Sources** — every material input: Value | Unit | Source | As-of | URL | Method note | CitationKey
3. **Assumptions** — drivers grouped by commercial area (revenue, costs, capital, financing, valuation)
4. Calculation sheets — time across columns; one consistent formula per row
5. **Audit** — balance checks, circular-ref notes, reconciliation of dual methods
6. **TechIndex** — technique → resource citation map for that workbook

## Naming

- Sheet names: PascalCase, short (`WACC`, `FCFF`, `Comps`)
- Named ranges for key outputs (`EquityValue_FCFF`, `WACC_Point`)
- Citation keys: `AuthorYear_ChNN` (e.g. `Holden2015_Ch10`)

## Audit checklist

- [ ] No hardcoded numbers inside formula blocks (except constants like 365, 1e-8)
- [ ] Sources sheet covers every Assumptions blue cell
- [ ] Balance sheet balances each period (Assets = L+E)
- [ ] Cash flow statement ties to Δ cash on balance sheet
- [ ] Dual methods reconcile within documented tolerance
- [ ] Cover states data as-of dates and Excel version

## Excel version

Primary target: **Microsoft 365** (dynamic arrays, `LET`, `LAMBDA`, `XLOOKUP`).
Classic formulas preferred where LibreOffice headless QA is needed.

## References

- Wall Street Prep, Financial Modeling Guide — color coding
- FAST Standard 02c (July 2019) — structure, imports/exports
