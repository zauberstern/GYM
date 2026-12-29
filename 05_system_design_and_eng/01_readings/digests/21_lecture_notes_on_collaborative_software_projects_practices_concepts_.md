# Reading Guide: Lecture Notes on Collaborative Software Projects Practices, Concepts, and Key Events for Designing, Managing, and Prototyping… (Alejandra J Magana)

- **Work:** *Lecture Notes on Collaborative Software Projects*: Academic Software Engineering Monograph
- **Track / Course:** `SYS-601`
- **Why it is on the list:** Team engineering workflows, version-control hygiene & delivery rituals
- **Format & Scope:** `PDF` · `190 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Technically strong solo programmers frequently fail in multi-engineer codebases due to merge conflicts, unreviewed mega-PRs, ambiguous specs, and broken release cadence.

---

## 2. Main ideas

1. **Small-Batch Collaborative Engineering:** Enforce trunk-based/short-lived branches, atomic PRs, clear Definition-of-Done criteria, structured design reviews, and continuous integration gates.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Trunk-Based Development vs. Long-Lived Feature Branches** | Eliminates merge hell and accelerates feedback. | Requires feature flags and strong automated test coverage to keep `main` deployable. | Short-lived PR branches (<2 days) + feature flags. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Requirements Clarification & Scope Decomposition
- [ ] **02.** Branching Strategies, Code Review & Merge Discipline
- [ ] **03.** Issue Tracking, Estimation & Risk Visibility
- [ ] **04.** Continuous Integration, Release Management & Retrospectives

---

## 5. Recall questions

<!-- Q: Why do 2,000-line pull requests systematically lower codebase quality? -->
<!-- A: Reviewer attention saturates past ~200–400 lines, shifting reviews from architectural defect detection to rubber-stamping ('LGTM') while increasing merge-conflict risk. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
