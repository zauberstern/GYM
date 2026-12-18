# Case 05 — India Equity Valuation

## Question

Using the same **multi-year FCFF / WACC / football-field** structure as Model 01, what equity value does an illustrative INR issuer produce when cost of equity uses **India rf + β × (mature ERP + India CRP)** from Damodaran July 2026?

## Algorithm (breadcrumbed)

1. Parse Damodaran country premia → India CRP (`DamodaranCtry2026`).
2. Set \(r_e = r_{f,India} + \beta(\text{mature ERP} + \text{CRP})\) (`DamodaranERP2026`, `Holden2015_Ch08`).
3. Build WACC with local \(r_d\) and tax (`Holden2015_Ch08`).
4. Five-year FCFF forecast + Gordon TV (`Holden2015_Ch10`, `Proctor2010_Ch9`).
5. Parallel simplified methods + comps PE for football field (`LiuNissimThomas2002`).
6. Sources cite RBI/NSE official paths only — no grey scrapers (`fetch_india_template.py`).

## Evidence for design choices

| Claim | Evidence |
|---|---|
| Country risk via Damodaran CRP | Damodaran July 2026 country file (`DamodaranCtry2026`) |
| Same valuation engine as US case | Holden five-method framing (`Holden2015_Ch10`) |

## Assumption register

| Input | Sensitivity |
|---|---|
| India G-sec rf (manual/official) | Entire CoE |
| India CRP from Damodaran | CoE / WACC |
| Growth, margin, reinvestment | FCFF path |
| Terminal g vs WACC | TV share of value |

## Replication

```bash
python scripts/fetch/fetch_damodaran.py
# Optionally fill data/processed/india_inputs_template.csv from RBI
node scripts/build/build_model_05.js
# Check: WACC > g PASS; FootballField methods populated
```

## Limitations

- Issuer financials are illustrative until replaced with official filings.
- NSE prices not auto-fetched (ToS); drop official archives under `data/raw/nse/` if needed.

## Workbook

`models/05_India_Equity_Valuation.xlsx`
