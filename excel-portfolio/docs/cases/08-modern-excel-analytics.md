# Case 08 — Modern Excel Analytics

## Question

How do we present a **citation-grade analytics layer** over portfolio CSVs when exceljs **cannot embed** a full Power Query / Power Pivot Data Model binary — and still demonstrate Mount/Griffiths modern Excel practice?

## Algorithm (breadcrumbed)

1. Fetch spine writes `data/processed/*.csv` with provenance (`SEC_EDGAR_API`, `FRED`, `DamodaranERP2026`, `FrenchDataLibrary`, `CoinGeckoAPI`).
2. Build ships **ProcessedData** sheet (tables ready for PQ) + live **KPI_Rollup** values from those CSVs at build time (`Mount2024_Ch` / Part I–II).
3. **PQ_Playbook** documents desktop steps: Get Data → Folder → Data Model → DAX measures (`Mount2024_PartI-II`, `Griffiths2024_Ch15-16`).
4. Audit: KPI cells non-blank where fetch succeeded; Sources state plan deviation honestly.
5. LAMBDA cross-ref to Models 01–02 LambdaLib (`Griffiths2024_Ch17`).

## Evidence for design choices

| Claim | Evidence |
|---|---|
| PQ/PP are modern Excel ETL/model tools | Mount (2024); Griffiths Ch.15–16 |
| exceljs cannot reliably emit Data Model | Tooling limit — Cover Limitations (plan deviation) |

## Assumption register

| Input | Sensitivity |
|---|---|
| Freshness of `data/processed` | KPI values |
| Manual desktop PQ refresh | Dashboard beyond static KPI |

## Replication

```bash
python scripts/fetch/fetch_all.py MSFT
node scripts/build/build_model_08.js
# Optional (Windows M365): follow PQ_Playbook to load ProcessedData / folder into Data Model
# Check: Audit fetch freshness; KPI_Rollup populated
```

## Limitations

- **Plan deviation:** shipped file is ProcessedData + playbook, not an embedded Power Pivot model.
- Python-in-Excel cannot replace `scripts/fetch/` network calls (sandbox).

## Workbook

`models/08_Modern_Excel_Analytics.xlsx`
