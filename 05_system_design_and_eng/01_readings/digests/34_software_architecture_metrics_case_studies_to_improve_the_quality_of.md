# Reading Guide: Software Architecture Metrics Case Studies to Improve the Quality of Your Architecture (TruePDF) (Christian Ciceri, Dave Farley, Neal Ford etc.)

- **Work:** *Software Architecture Metrics*: Christian Ciceri, Dave Farley, Neal Ford, Andrew Harmel-Law, Michael Keeling, Carola Lilienthal et al.
- **Track / Course:** `SYS-601`
- **Why it is on the list:** Quantitative architectural fitness functions, DORA metrics & coupling measurement
- **Format & Scope:** `PDF` · `218 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Architecture discussions devolve into subjective aesthetic debates ('this feels messy') while structural decay (cyclic dependencies, rising lead time, change-failure rate) goes unmeasured until delivery grinds to a halt.

---

## 2. Main ideas

1. **Automated Architectural Fitness Functions:** Measure what predicts delivery health: DORA metrics (Deployment Frequency, Lead Time, CFR, MTTR), module coupling/cohesion, cyclic dependency gates, and latency/error-budget SLOs enforced in CI.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Quantitative Architecture Metrics** | Grounds refactoring investments in objective evidence. | Subject to Goodhart's Law, if turned into individual KPIs (e.g., lines of code or raw coverage %), engineers game the metric and destroy real quality. | Use metrics strictly as team-level diagnostic sensors paired with qualitative design reviews. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Goal-Question-Metric (GQM) & Avoiding Goodhart's Law
- [ ] **02.** DORA Flow Metrics & Delivery Stability
- [ ] **03.** Structural Metrics: Coupling, Cohesion & Modularity Maturity
- [ ] **04.** Automated Architectural Fitness Functions in CI
- [ ] **05.** Operational Observability & SLO Error Budgets

---

## 5. Recall questions

<!-- Q: What is an Architectural Fitness Function and why should it run in CI? -->
<!-- A: It is an automated objective test verifying a structural or operational invariant (e.g., 'domain layer never imports infrastructure' or 'p99 latency < 50ms'), preventing silent architectural drift on every pull request. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
