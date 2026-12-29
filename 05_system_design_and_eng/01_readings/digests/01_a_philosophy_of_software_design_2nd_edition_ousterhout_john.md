# Reading Guide: A Philosophy of Software Design, 2nd Edition (Ousterhout, John)

- **Work:** *A Philosophy of Software Design (2nd Ed.)*: John Ousterhout
- **Track / Course:** `SYS-601`
- **Why it is on the list:** Core software modularity & complexity-control monograph
- **Format & Scope:** `PDF` · `191 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Software projects rarely die from a single catastrophic bug; they suffocate under incremental **complexity** (change amplification, cognitive load, and unknown unknowns).
2. Tactical programming ('just get the ticket working') compounds technical debt faster than teams can refactor, while dogmatic over-decomposition ('shallow classes' with 5-line methods) pushes complexity into caller glue code.

---

## 2. Main ideas

1. **Deep Modules:** Maximize functionality hidden behind a simple, narrow interface; pull complexity downward into the implementation rather than leaking configuration knobs to callers.
2. **Information Hiding & Strategic Programming:** Invest 10–20% of design effort in clean abstractions, define errors out of existence where semantically sound, and write comments that capture *why* and non-obvious invariants rather than repeating code.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Deep Modules vs. Micro-Decomposition** | Slashes cognitive load and change amplification across call sites. | Over-generalizing too early creates speculative 'god modules' that resist legitimate domain splits. | Rule of Three + Domain-Driven bounded contexts. |
| **Define Errors Out of Existence** | Eliminates defensive boilerplate and rare crash paths in callers. | Dangerous if applied to financial/safety invariants where silent swallowing masks corruption. | Explicit Result/Error types at trust boundaries; fail-fast on invariant violation. |
| **Strategic Investment (10–20%)** | Compounds velocity over multi-year codebases. | Can slow early throwaway prototypes where product-market fit is still unvalidated. | Time-boxed spike → deliberate rewrite before production hardening. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Complexity Taxonomy: Change Amplification, Cognitive Load & Unknown Unknowns
- [ ] **02.** Strategic vs. Tactical Programming Economics
- [ ] **03.** Deep Modules, Interface Design & Information Hiding
- [ ] **04.** Pulling Complexity Downward & General-Purpose vs. Special-Purpose Design
- [ ] **05.** Defining Errors Out of Existence & Exception Aggregation
- [ ] **06.** Comments as Design Verification & Naming Precision

---

## 5. Recall questions

<!-- Q: What defines a 'deep module' in software design, and why do 'shallow modules' increase system complexity? -->
<!-- A: A deep module provides rich functionality behind a narrow, simple interface (e.g., Unix file I/O). Shallow modules have interfaces nearly as complex as their implementations, forcing callers to juggle extra abstractions without reducing cognitive load. -->

<!-- Q: When is 'defining errors out of existence' an anti-pattern? -->
<!-- A: When silencing or normalizing an error violates a hard correctness, security, or financial invariant (e.g., ledger debit failure or auth mismatch), turning a loud failure into silent data corruption. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
