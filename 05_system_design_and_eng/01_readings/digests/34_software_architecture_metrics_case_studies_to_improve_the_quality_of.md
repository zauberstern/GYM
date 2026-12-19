# Transformative Digest: Software Architecture Metrics Case Studies to Improve the Quality of Your Architecture (TruePDF) (Christian Ciceri, Dave Farley, Neal Ford etc.)

- **Canonical Work:** *Software Architecture Metrics*: Christian Ciceri, Dave Farley, Neal Ford, Andrew Harmel-Law, Michael Keeling, Carola Lilienthal et al.
- **Track / Course:** `SYS-601`
- **Curricular Role:** Quantitative architectural fitness functions, DORA metrics & coupling measurement
- **Format & Scope:** `PDF` · `218 pages` (raw file locally gitignored; never tracked)
- **Public Distribution Notice:** 100% original transformative synthesis & trade-off analysis: zero verbatim excerpts, exercises, or publisher copy.

---

## I. Problem Space (What Breaks Without This)

1. Architecture discussions devolve into subjective aesthetic debates ('this feels messy') while structural decay (cyclic dependencies, rising lead time, change-failure rate) goes unmeasured until delivery grinds to a halt.

---

## II. Solution Space (Core Mental Models, Mechanisms & Invariants)

1. **Automated Architectural Fitness Functions:** Measure what predicts delivery health: DORA metrics (Deployment Frequency, Lead Time, CFR, MTTR), module coupling/cohesion, cyclic dependency gates, and latency/error-budget SLOs enforced in CI.

---

## III. End-to-End Trade-Off Matrix (Pros, Cons, Failure Modes & Alternatives)

| Dimension / Mechanism | Pros (Where It Shines) | Cons & Blind Spots (Where It Fails) | Alternatives / Complements |
| :--- | :--- | :--- | :--- |
| **Quantitative Architecture Metrics** | Grounds refactoring investments in objective evidence. | Subject to Goodhart's Law, if turned into individual KPIs (e.g., lines of code or raw coverage %), engineers game the metric and destroy real quality. | Use metrics strictly as team-level diagnostic sensors paired with qualitative design reviews. |

---

## IV. Non-Verbatim Thematic Mastery Map

*(Pretest-First: Before starting each unit, write 2 falsifiable questions it must answer. Check off only after closed-book Feynman recall.)*

- [ ] **Unit 01 , ** Goal-Question-Metric (GQM) & Avoiding Goodhart's Law
- [ ] **Unit 02 , ** DORA Flow Metrics & Delivery Stability
- [ ] **Unit 03 , ** Structural Metrics: Coupling, Cohesion & Modularity Maturity
- [ ] **Unit 04 , ** Automated Architectural Fitness Functions in CI
- [ ] **Unit 05 , ** Operational Observability & SLO Error Budgets

---

## V. Adversarial Oral Defense & FSRS Active-Recall Cards

<!-- Q: What is an Architectural Fitness Function and why should it run in CI? -->
<!-- A: It is an automated objective test verifying a structural or operational invariant (e.g., 'domain layer never imports infrastructure' or 'p99 latency < 50ms'), preventing silent architectural drift on every pull request. -->

---

## VI. Personal Feynman Synthesis & Field Notes
*(Add your own closed-book invariants, production benchmarks, or extra `<!-- Q: ... --><!-- A: ... -->` cards below, then run `make sync`.)*
