# Griffiths — Excel Cookbook

## Bibliographic header

| Field | Value |
|---|---|
| Title | Excel Cookbook: Recipes for Mastering Microsoft Excel |
| Author | Dawn Griffiths |
| Year | 2024 |
| Publisher | O’Reilly Media |
| ISBN | 978-1-098-14332-9 |
| Pages | 591 |
| Citation key | `Griffiths2024` |

## Purpose for this portfolio

Modern Excel **craft layer**: dynamic arrays, statistical/financial analysis, PivotTables, charts, What-If/Solver, Power Query, Power Pivot, **LET/LAMBDA**, VBA. Every flagship workbook should show several recipes from this book.

## Chapter-by-chapter map (portfolio-relevant)

| Ch | Title | Portfolio tags |
|---|---|---|
| 1 | Workbooks, worksheets, cells | Themes, styles, custom formats, protection, CF |
| 2 | References & structured data | Abs/rel refs, names, dynamic named ranges, validation, Tables |
| 3 | Using formulas | Arrays, spill refs, auditing, circular refs, calc mode |
| 4 | Math & engineering | Matrices, combinatorics — tree/MC helpers |
| 5–6 | Text; Dates/times | Cleaning; yearfrac / business days for deal timing |
| 7 | Array, logic, lookup | `FILTER`/`SORT`/`UNIQUE`, `XLOOKUP`, `INDEX`/`MATCH` |
| 8 | Statistical analysis | Frequencies, outliers, distributions, regression |
| 9 | Analysis ToolPak | Desc stats, covar, regression, ANOVA, Fourier |
| 10 | Financial analysis | Amortization, NPV/IRR, stocks data types, **beta**, Forecast Sheet |
| 11 | PivotTables | Aggregation, calculated fields/items |
| 12–13 | Charts; graphics/sparklines/3D maps | Football-field / tornado presentation |
| 14 | What-If analysis | Data Tables, Scenario Manager, **Solver** (frontier, calibration) |
| 15 | Power Query | ETL for SEC/FRED/CSV refresh |
| 16 | Power Pivot & Data Model | DAX measures for Model 08 |
| 17 | LET, LAMBDA, helpers | **Reusable WACC, BS, IV functions without VBA** |
| 18 | Developer / VBA / controls | Optional macros, UDFs, UserForms |

## Technique index

`DynamicArrays`, `FILTER_SORT_UNIQUE`, `XLOOKUP`, `Tables`, `NamedRanges`, `DataValidation`, `FormulaAuditing`, `AnalysisToolPak`, `Regression`, `LoanAmortization`, `NPV_IRR`, `StockDataTypes`, `Beta`, `ForecastSheet`, `PivotTables`, `Charts`, `DataTables`, `Solver`, `PowerQuery`, `PowerPivot`, `DAX`, `LET`, `LAMBDA`, `VBA`

## Algorithms / recipes worth implementing

1. **`LAMBDA` library** — `WACC(`, `BlackScholesCall(`, `NormDist(` wrappers (Ch.17).
2. **Solver efficient frontier / calibration** (Ch.14 + Jackson Ch.6).
3. **Power Query refresh** of `data/processed/*.csv` (Ch.15).
4. **Beta via regression** (Ch.10 / ToolPak Ch.9).
5. **Tornado / football-field charts** (Ch.12) for valuation summary.

## Citation keys

`Griffiths2024_Ch01` … `Griffiths2024_Ch18`

## Gaps / caveats

- Recipe book—not finance theory; always cite Holden/Jackson/Rouah/Damodaran for *why*.
- Stock data types require Microsoft 365 connected experience—document fallback to CSV.
- Python-in-Excel is Mount’s territory more than this book’s.
