# Case 01: US Large-Cap Integrated Valuation (MSFT)

## Question

Given Microsoft’s latest SEC XBRL fundamentals, Damodaran’s July 2026 implied ERP, and the FRED 10-year Treasury yield, what equity values do **FCFF, FCFE, APV, DDM, and Residual Income** produce under a transparent driver set, and how do they compare to a **forward-PE comps** estimate?

## Algorithm (breadcrumbed)

1. **Ingest fundamentals** from SEC `companyfacts` (`SEC_EDGAR_API`) → `data/processed/sec_key_facts_MSFT.csv`.
2. **Cost of equity** \(r_e = r_f + \beta \times ERP\) with \(r_f\) = FRED `DGS10`, ERP = Damodaran US implied ERP 4.42% (`DamodaranERP2026`), β input documented on Sources (`Jackson2001_Ch7`, `Holden2015_Ch08`).
3. **WACC** with target weights and after-tax cost of debt (`Holden2015_Ch08`).
4. **Five-year explicit FCFF forecast** from revenue growth, EBIT margin, tax, DA, Capex, ΔNWC (`Proctor2010_Ch8-9`, `Holden2015_Ch10`).
5. **Terminal value** Gordon growth on Y5 FCFF; discount at WACC.
6. **Bridge to equity** EV − net debt (LT debt − cash, simplified).
7. **Parallel methods**: simplified FCFE, APV tax-shield add-on, Gordon DDM on forward EPS × payout, RI on book equity (`Holden2015_Ch10`).
8. **Comps**: price = forward PE × forward EPS: method ranked best empirically by Liu, Nissim & Thomas (2002) (`LiuNissimThomas2002`).
9. **Scenario / MC sheet**: discrete shocks to growth & margin (`Jackson2001_Ch12`).

## Evidence for design choices

| Claim | Evidence |
|---|---|
| DCF forecasts can track transaction values | Kaplan & Ruback (1995): HLT DCFs within ~10% of deal values on average (`KaplanRuback1995`) |
| Prefer forward earnings multiples | Liu et al. (2002): forward earnings beat historical earnings, CF, book, sales (`LiuNissimThomas2002`) |
| Use implied (not vibes) ERP | Damodaran July 2026: US implied ERP 4.42%; mature 4.17% after US default adj. (`DamodaranERP2026`) |

## Assumption register

See workbook `Assumptions` + `Sources`. Material blues: growth path, EBIT margin, Capex/Rev, β, payout, comps PE.

## Replication

```bash
source .venv/bin/activate
python scripts/fetch/fetch_all.py MSFT
node scripts/build/build_model_01.js
# Open models/01_US_Integrated_Valuation_MSFT.xlsx in Microsoft 365
# Check: WACC!B11, FootballField!B2:B7, Audit!B2 = PASS
```

## Limitations

- Methods will **not** perfectly equate under simplified FCFE/APV/RI, Holden equivalence needs fully consistent cash-flow identities; Audit sheet flags spreads.
- β is an input, not a live Fama–MacBeth regression in-sheet.
- Comps PE is illustrative for technique, not a live peer scrape.
- Capex intensity elevated (cloud/AI), sensitive; use MonteCarlo / Data Tables.

## Workbook

`models/01_US_Integrated_Valuation_MSFT.xlsx`
