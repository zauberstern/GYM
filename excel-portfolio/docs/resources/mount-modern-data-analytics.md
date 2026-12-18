# Mount — Modern Data Analytics in Excel

## Bibliographic header

| Field | Value |
|---|---|
| Title | Modern Data Analytics in Excel: Using Power Query, Power Pivot, and More for Enhanced Data Analytics |
| Author | George Mount |
| Year | 2024 |
| Publisher | O’Reilly Media |
| ISBN | 978-1-098-14882-9 |
| Pages | 319 |
| Citation key | `Mount2024` |

## Purpose for this portfolio

**Modern Excel analytics stack**: Power Query ETL, Power Pivot / Data Model / DAX, dynamic arrays, predictive/AI primer, Python+Excel automation. Primary guide for **Model 08** and refreshable pipelines for Models 01–04.

## Chapter-by-chapter map

| Ch | Part | Focus | Portfolio use |
|---|---|---|---|
| 1 | I | Tables as portal to modern Excel | Structured tables in models |
| 2 | I | Power Query intro / simplifying transforms | ETL playbook |
| 3 | I | Data profiling & cleaning | Provenance / type hygiene |
| 4 | I | Combining queries (merge/append) | Multi-CSV folder load |
| 5 | I | Advanced PQ transforms | Production refresh patterns |
| 6 | II | Power Pivot / Data Model relationships | Model 08 desktop path |
| 7 | II | Load Data Model → Power BI (interop) | Optional BI export |
| 8 | II | Calculated columns | Star-schema enrichment |
| 9 | II | Measures / DAX basics | KPI measures |
| 10 | II | KPIs and reporting patterns | Dashboard KPIs |
| 11 | III | Dynamic array toolkit | Modern formula craft |
| 12 | III | Python with Excel automation | Offline fetch vs in-sheet Python |
| 13+ | III | Predictive / AI primer (as covered) | Forward-looking Excel limits |

*(Chapter titles paraphrased from Mount’s Part I–III structure and front-matter references; use book for exact headings.)*

## Technique index

`PowerQuery`, `ETL`, `DataProfiling`, `MergeAppend`, `PowerPivot`, `DataModel`, `DAX`, `KPI`, `DynamicArrays`, `PredictiveAnalytics`, `PythonExcel`, `PowerBI_Interop`, `ExcelTables`

## Algorithms / patterns worth implementing

1. **PQ: Folder of CSVs → typed tables** from `data/processed` (`Mount2024_Ch2`-`Ch5`).
2. **Data Model** relationships for Model 08 desktop follow-along (`Mount2024_Ch6`-`Ch10`).
3. **DAX measures** — YoY growth, latest ERP, latest DGS10 (`Mount2024_Ch9`).
4. **Python assist** — keep network in `scripts/fetch/`; Excel Python is sandboxed (`Mount2024_Ch12`).

## Citation keys

`Mount2024_Ch01` … `Mount2024_Ch12`; also `Mount2024_PartI`, `Mount2024_PartII`, `Mount2024_PartIII`

## Gaps / caveats

- Assumes Windows Microsoft 365 for full PQ/PP parity; Mac varies.
- exceljs cannot embed Data Model — Model 08 ships ProcessedData + playbook (**plan deviation**).
- Not a valuation theory source.
