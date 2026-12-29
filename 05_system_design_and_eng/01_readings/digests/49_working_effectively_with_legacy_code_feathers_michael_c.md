# Reading Guide: Working effectively with legacy code (Feathers, Michael C)

- **Work:** *Working Effectively with Legacy Code*: Michael C. Feathers
- **Track / Course:** `SYS-601`
- **Why it is on the list:** Characterization tests, seams & safe surgical refactoring of untested production systems
- **Format & Scope:** `PDF` · `457 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Real-world engineers inherit massive revenue-generating codebases with zero tests ('Legacy Code = code without tests'). You need tests to refactor safely, yet you must refactor to get the code under test: the Legacy Code Dilemma.

---

## 2. Main ideas

1. **Seams & Characterization Tests:** Identify Seams (places where behavior can be altered without editing code in place), apply minimal dependency-breaking techniques (Extract Interface, Parameterize Constructor, Sprout Method/Class), lock down current behavior with Characterization Tests, and then refactor safely.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Sprout/Wrap Method vs. Full Structural Rewrite** | Delivers safe, tested incremental changes to live revenue systems without halting feature delivery. | Leaves legacy structure intact until enough seams accumulate for deeper cleanup. | Always prefer incremental seams + characterization tests over high-risk big-bang rewrites. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** The Legacy Code Dilemma & Mechanics of Safe Change
- [ ] **02.** Seams: Preprocessing, Link & Object Seams
- [ ] **03.** Characterization Tests (Locking Down Existing Behavior)
- [ ] **04.** Sprout Method, Sprout Class & Wrap Method Techniques
- [ ] **05.** Dependency-Breaking Catalog & Breaking Monster Classes

---

## 5. Recall questions

<!-- Q: What is a Characterization Test, and how does it differ from a normal unit test? -->
<!-- A: A Characterization Test documents and locks down what legacy code *actually does today* (bugs and all) rather than what a spec says it *should* do, creating a safety net against unintended regressions during refactoring. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
