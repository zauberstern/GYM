# Transformative Digest: Working effectively with legacy code (Feathers, Michael C)

- **Canonical Work:** *Working Effectively with Legacy Code*: Michael C. Feathers
- **Track / Course:** `SYS-601`
- **Curricular Role:** Characterization tests, seams & safe surgical refactoring of untested production systems
- **Format & Scope:** `PDF` · `457 pages` (raw file locally gitignored; never tracked)
- **Public Distribution Notice:** 100% original transformative synthesis & trade-off analysis: zero verbatim excerpts, exercises, or publisher copy.

---

## I. Problem Space (What Breaks Without This)

1. Real-world engineers inherit massive revenue-generating codebases with zero tests ('Legacy Code = code without tests'). You need tests to refactor safely, yet you must refactor to get the code under test: the Legacy Code Dilemma.

---

## II. Solution Space (Core Mental Models, Mechanisms & Invariants)

1. **Seams & Characterization Tests:** Identify Seams (places where behavior can be altered without editing code in place), apply minimal dependency-breaking techniques (Extract Interface, Parameterize Constructor, Sprout Method/Class), lock down current behavior with Characterization Tests, and then refactor safely.

---

## III. End-to-End Trade-Off Matrix (Pros, Cons, Failure Modes & Alternatives)

| Dimension / Mechanism | Pros (Where It Shines) | Cons & Blind Spots (Where It Fails) | Alternatives / Complements |
| :--- | :--- | :--- | :--- |
| **Sprout/Wrap Method vs. Full Structural Rewrite** | Delivers safe, tested incremental changes to live revenue systems without halting feature delivery. | Leaves legacy structure intact until enough seams accumulate for deeper cleanup. | Always prefer incremental seams + characterization tests over high-risk big-bang rewrites. |

---

## IV. Non-Verbatim Thematic Mastery Map

*(Pretest-First: Before starting each unit, write 2 falsifiable questions it must answer. Check off only after closed-book Feynman recall.)*

- [ ] **Unit 01 , ** The Legacy Code Dilemma & Mechanics of Safe Change
- [ ] **Unit 02 , ** Seams: Preprocessing, Link & Object Seams
- [ ] **Unit 03 , ** Characterization Tests (Locking Down Existing Behavior)
- [ ] **Unit 04 , ** Sprout Method, Sprout Class & Wrap Method Techniques
- [ ] **Unit 05 , ** Dependency-Breaking Catalog & Breaking Monster Classes

---

## V. Adversarial Oral Defense & FSRS Active-Recall Cards

<!-- Q: What is a Characterization Test, and how does it differ from a normal unit test? -->
<!-- A: A Characterization Test documents and locks down what legacy code *actually does today* (bugs and all) rather than what a spec says it *should* do, creating a safety net against unintended regressions during refactoring. -->

---

## VI. Personal Feynman Synthesis & Field Notes
*(Add your own closed-book invariants, production benchmarks, or extra `<!-- Q: ... --><!-- A: ... -->` cards below, then run `make sync`.)*
