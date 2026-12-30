# Excel Finance Portfolio

Evidence-driven Excel and quantitative finance portfolio: live `.xlsx` models, citation-grade methodology writeups, and digests of prep resources.

**Not investment advice.** Models are educational demonstrations of technique and evidence trails.

**Course:** this folder is `FIN-501` Financial Modeling in Excel. The workbooks in `models/` are built by scripts and serve as reference solutions. The course result is four unedited recordings of timed builds from a blank sheet; see [`TIMED_BUILD_PLAYBOOK.md`](TIMED_BUILD_PLAYBOOK.md).

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
npm install

# Fetch evidence spine (optional FRED_API_KEY for FRED)
python scripts/fetch/fetch_all.py

# Build main workbooks
node scripts/build/build_all.js
```

## Layout

| Path | Contents |
|---|---|
| `docs/resources/` | Digests + technique index (`00-INDEX.md`) |
| `docs/cases/` | Per-model methodology + citations |
| `docs/sample_outputs.md` | Expected Audit / check cells after rebuild |
| `docs/coverage_checklist.md` | Remediation sign-off matrix |
| `docs/bibliography.md` | Master citation keys |
| `standards/MODELING.md` | Color codes, sheet layout, audit checklist |
| `data/` | Raw / processed / provenance |
| `scripts/fetch/` | SEC, FRED, Damodaran, French, Treasury, VIX, CoinGecko |
| `scripts/build/` | exceljs workbook generators + chart PNGs |
| `scripts/qa/` | LibreOffice classic-formula smoke |
| `models/` | Generated `.xlsx` files |
| `code/vba/` | Optional paste-ins (empty by default: see README) |
| `resources/` | Source books (local reference) |

## Models (shipped)

1. **US Integrated Valuation**: five methods, linked IS/BS/CFS, WACC, beta methods, comps, antithetic MC, real-options vignette, `LambdaLib`
2. **Options & Volatility Lab**: CRR (N-aligned) + Leisen–Reimer, BS + FD Greeks, IV, MFIV + moments, exotic vignette, VIX series, hedging
3. **LBO Case**: Model 01 ratio seed, sources & uses, debt schedule, filled sensitivity, light IS/BS, waterfall
4. **Portfolio & Risk**: FF5 factors, frontier points, style analysis, VaR
5. **India Equity**: Model 01–shaped engine + parsed Damodaran CRP
6. **Crypto Lab**: vol / MVRV paste / fee KPIs; **no S2F**
7. **Structured Credit**: prospectus discipline, 12-period waterfall + CE
8. **Modern Excel Analytics**: `ProcessedData` KPIs from CSVs + PQ playbook (**plan deviation**: exceljs cannot embed Power Query / Data Model)

See `docs/cases/` for evidence trails and `docs/resources/00-INDEX.md` for the technique scorecard.

## Reading

Reading units and tests: [`reading/FIN-501/`](../reading/FIN-501/README.md). Each core source is split into units with a closed-book test; `make reading` shows which are open.

## Explicitly deferred

- Heston characteristic-function pricing
- Live commercial option chains / full vol surface
- Interactive NSE scraping
- Native Excel chart *objects* (we embed build-time PNG charts instead)
- Embedded PQ M / Power Pivot inside generated xlsx

## Excel version

**Microsoft 365** recommended (`LET`, `LAMBDA`, full recalc). LibreOffice smoke is optional and does not certify LAMBDA sheets.
