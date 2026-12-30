# FIN-502: Finance & Investment

| Group | Units | Planned hours | Result decided by | Evidence tier |
| :--- | :---: | :---: | :--- | :--- |
| Core | `10` | `300h` | CFA Institute (proctored exam, in person) | A1 (proctored in person) |

---

## I. Scope, Technical Nuance & Failure Modes

1. **Accounting-to-Cash-Flow Realism:** Memorizing isolated ratios fails when comparing IFRS and US GAAP firms with differing lease capitalization, inventory methods (LIFO vs. FIFO), or capitalized R&D. Every Financial Statement Analysis topic is anchored back to free cash flow and balance-sheet integrity.
2. **Ethics as Disqualifying Weight:** Ethical and Professional Standards carries the single highest exam weight (`15-20%`) and acts as the CFA Institute's borderline tie-breaker; nuance lies in distinguishing mosaic theory from material nonpublic information and separating diligence from misrepresentation.
3. **Applied Modeling Integration:** Abstract formulas are grounded in runnable spreadsheets inside [`excel-portfolio/`](../excel-portfolio/README.md) and [`TIMED_BUILD_PLAYBOOK.md`](../excel-portfolio/TIMED_BUILD_PLAYBOOK.md), including Carl R. Bacon's GIPS return and Brinson-Fachler attribution models.

---

## II. Course materials

| Stage | Directory / Artifact | Purpose |
| :--- | :--- | :--- |
| **1. Readings** | [`01_readings/`](01_readings/) | CFA Institute curriculum readings and LOS reference notes |
| **2. Lectures** | [`02_lectures/`](02_lectures/) | Concise formula derivations and IFRS/US GAAP comparison notes |
| **3. Recitations** | [`03_recitations/ERROR_LOG_ANKI_TSV.md`](03_recitations/ERROR_LOG_ANKI_TSV.md) | Blind BA II Plus calculator drills and Ethics Standards I-VII case traps |
| **4. Assignments** | [`04_assignments/VALUATION_AND_QUANT_LABS.md`](04_assignments/VALUATION_AND_QUANT_LABS.md) | Applied Excel and Python valuation, fixed-income, and attribution labs |
| **5. Exams** | [`05_exams/MOCK_EXAM_SIMULATOR.md`](05_exams/MOCK_EXAM_SIMULATOR.md) | Proctored `2 x 135 min` timed full mock simulations |

---

## III. Topic Weighting & Mastery Matrix

| # | Topic Area | Weight | Priority Nuance |
| :-: | :--- | :---: | :--- |
| 1 | **Ethical & Professional Standards** | 15-20% | Standards I-VII edge cases, GIPS verification, soft-dollar boundaries |
| 2 | **Financial Statement Analysis (FSA)** | 11-14% | Deferred taxes, non-recurring adjustments, IFRS vs. US GAAP conversions |
| 3 | **Equity Investments** | 11-14% | Market microstructure, justified multiples, DDM and FCFE convergence |
| 4 | **Fixed Income** | 11-14% | Effective duration/convexity, OAS vs. Z-spread, securitized cash flows |
| 5 | **Portfolio Management** | 8-12% | CAPM/SML, Sharpe/Treynor/Information Ratio, IPS risk-capacity constraints |
| 6 | **Alternative Investments** | 7-10% | PE/VC fee waterfalls (hard/soft hurdles, catch-up, clawback) |
| 7 | **Quantitative Methods** | 6-9% | TVM, hypothesis testing power/p-values, regression diagnostics |
| 8 | **Economics & Corporate Issuers** | 12-18% | FX covered interest parity, monetary policy transmission, WACC & capital allocation |
| 9 | **Derivatives** | 5-8% | No-arbitrage put-call parity (`c + PV(X) = p + S`), forward vs. futures convexity |

---

## IV. Completion and outside assessment

- **Pass bar:** CFA Level I exam passed.
- **Readiness check before the outside assessment:** Two full mock exams at 70% or higher.
- **Reading units and tests:** [`reading/FIN-502/`](../reading/FIN-502/README.md). Each core source is split into units with a closed-book test; `make reading` shows which are open.
- **Where the result is recorded:** [`ledger/external_proofs.json`](../ledger/external_proofs.json), with a link anyone can open. Units count as earned only once that link exists. See [`00_REQUIREMENTS.md`](../00_REQUIREMENTS.md).
- **Harder problems:** [`00_ADVANCED_PROBLEMS.md`](../00_ADVANCED_PROBLEMS.md#fin-502).
