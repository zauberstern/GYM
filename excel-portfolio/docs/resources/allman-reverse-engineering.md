# Allman — Reverse Engineering Deals on Wall Street with Microsoft Excel

## Bibliographic header

| Field | Value |
|---|---|
| Title | Reverse Engineering Deals on Wall Street with Microsoft Excel: A Step-by-Step Guide |
| Author | Keith A. Allman |
| Year | 2009 |
| Publisher | John Wiley & Sons |
| ISBN | 978-0-470-24205-6 |
| Pages | 225 |
| Citation key | `Allman2009` |

## Purpose for this portfolio

Gold standard for **prospectus → dynamic model**: dates/timing, collateral cash flows (delinquency, loss, prepay, recovery), **liability waterfall** (fees → interest → principal), credit enhancement, and **audit**. Directly drives Model 07 (structured credit) and the waterfall discipline in Model 03 (LBO prefs).

## Chapter-by-chapter map

| Ch | Title | Techniques | Portfolio use |
|---|---|---|---|
| 1 | Introduction | Transaction, documents, reverse-engineering process | Model 07 Cover |
| 2 | Dates and timing | Prospectus dates → model calendar; day-count | Model 07 Timing; Model 03 |
| 3 | Asset cash flow from prospectus | Amortization; delinquency; loss; prepayment; recovery; VBA loan-level engine | Model 07 AssetCF |
| 4 | Liabilities, fees, interest | Offered securities schedule; waterfall priority; senior/mezz interest | **Model 07 / Model 03 waterfall** |
| 5 | Principal & shifting priorities | Deal state; senior vs mezz principal; risk parsing | Model 07 |
| 6 | Credit enhancement | Excess spread, OC, CE tests | Model 07 CE |
| 7 | Auditing the model | Tie-outs, validation | **Audit sheet pattern** |
| 8 | Conclusion | MI, servicer advances; post-crisis motivation | Limitations |

Appendix: automatic range naming. CD: exercises + final model (copyrighted—rebuild).

## Technique index

`ProspectusReverseEngineer`, `DealTiming`, `LoanAmortization`, `Delinquency`, `LossCurve`, `Prepayment`, `Recovery`, `LiabilityWaterfall`, `FeeWaterfall`, `InterestWaterfall`, `PrincipalWaterfall`, `CreditEnhancement`, `Overcollateralization`, `ExcessSpread`, `ModelAudit`, `VBA_LoanLoop`

## Algorithms worth implementing

1. **Timing sheet** from prospectus dates (Ch.2).
2. **Asset CF engine** — beginning bal → interest → sched principal → prepay → default → recovery → ending bal (Ch.3).
3. **Waterfall** — ordered applications with residual tracking (Ch.4–5).
4. **CE / OC tests** that redirect cash when triggers breach (Ch.6).
5. **Audit** — identity checks (sources = uses of cash each period) (Ch.7).

## Citation keys

`Allman2009_Ch01` … `Allman2009_Ch08`

## Gaps / caveats

- Example is mortgage/structured; adapt carefully for corporate LBO prefs (different legal docs).
- Crisis-era motivation remains valid: **do not rely on ratings alone**—model cash.
- VBA loan loops are powerful but prefer transparent sheet formulas for portfolio auditability where scale allows; use VBA/Python for loan-level bulk.
- Do not redistribute CD binaries.
