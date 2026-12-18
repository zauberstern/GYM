# Case 07 — Structured Credit Waterfall

## Question

For a stylized loan pool with CPR/CDR/severity assumptions, do **12-period collateral cash flows** feed a full **fees → interest → principal waterfall**, do **OC/CE tests** behave, and do **Audit identities** hold — in the Allman reverse-engineering discipline?

## Algorithm (breadcrumbed)

1. Timing sheet from close / first pay (`Allman2009_Ch2`).
2. Collateral roll: interest, sched principal, prepay, default, recovery (`Allman2009_Ch3`).
3. Liability waterfall each period: fees → senior interest → mezz interest → principal (`Allman2009_Ch4-5`).
4. CE / OC test redirects narrative (`Allman2009_Ch6`).
5. Audit: collections identity; waterfall fully allocated (`Allman2009_Ch7`).
6. ProspectusNotes: citation placeholders for a public ABS deal (terms remain stylized until prospectus drop).

## Evidence for design choices

| Claim | Evidence |
|---|---|
| Prospectus → model is required for risk | Allman (2009) (`Allman2009`) |
| Priority of payments parses risk | Allman Ch.4–5 |

## Assumption register

| Input | Sensitivity |
|---|---|
| Beg balance, WAC | Interest / amortization |
| Monthly CPR / CDR / severity | Losses & CF |
| Fee rate, tranche coupons | Waterfall residuals |
| OC target | Pass/fail turbo narrative |

## Replication

```bash
node scripts/build/build_model_07.js
# Check: Audit collections PASS; waterfall across periods; CE sheet
```

## Limitations

- Stylized pool — not a live prospectus extract until user adds deal PDF terms.
- SEC ABS-EE asset-level optional future enhancement.

## Workbook

`models/07_Structured_Credit_Waterfall.xlsx`
