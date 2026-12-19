# Transformative Digest: Unit Testing Principles, Practices, and Patterns (Vladimir Khorikov)

- **Canonical Work:** *Unit Testing: Principles, Practices, and Patterns*: Vladimir Khorikov
- **Track / Course:** `SYS-601`
- **Curricular Role:** The 4 Pillars of a good test, Classical vs. London schools & refactoring resistance
- **Format & Scope:** `PDF` · `305 pages` (raw file locally gitignored; never tracked)
- **Public Distribution Notice:** 100% original transformative synthesis & trade-off analysis: zero verbatim excerpts, exercises, or publisher copy.

---

## I. Problem Space (What Breaks Without This)

1. Many '90% coverage' test suites become a net negative: breaking on every harmless refactor (false positives) while still letting real production regressions slip through.

---

## II. Solution Space (Core Mental Models, Mechanisms & Invariants)

1. **Four Pillars Framework:** Optimize every test for (1) Protection against regressions, (2) **Resistance to refactoring** (test observable behavior, not internal mocks), (3) Fast feedback, and (4) Maintainability.
2. **Humble Object & Functional Core:** Separate complex domain logic (pure unit tests, zero mocks) from out-of-process controllers (targeted integration tests; mock only unmanaged external dependencies).

---

## III. End-to-End Trade-Off Matrix (Pros, Cons, Failure Modes & Alternatives)

| Dimension / Mechanism | Pros (Where It Shines) | Cons & Blind Spots (Where It Fails) | Alternatives / Complements |
| :--- | :--- | :--- | :--- |
| **Classical (Detroit) vs. London (Mockist) School** | Classical tests real collaborating domain objects, delivering high refactoring resistance. | London school isolates every class with mocks, causing brittle tests coupled to internal call sequences. | Classical school for domain core; mocks strictly at unmanaged external boundaries (SMTP, payment gateways). |

---

## IV. Non-Verbatim Thematic Mastery Map

*(Pretest-First: Before starting each unit, write 2 falsifiable questions it must answer. Check off only after closed-book Feynman recall.)*

- [ ] **Unit 01 , ** The Four Pillars of a Valuable Unit Test
- [ ] **Unit 02 , ** Classical vs. London School of Unit Testing
- [ ] **Unit 03 , ** Mocks vs. Stubs & Managed vs. Unmanaged Dependencies
- [ ] **Unit 04 , ** Refactoring Toward the Humble Object / Functional Core Pattern
- [ ] **Unit 05 , ** Integration Testing Databases Without Brittle Mocks

---

## V. Adversarial Oral Defense & FSRS Active-Recall Cards

<!-- Q: According to Khorikov, which external dependencies should you mock vs. test with real instances in integration tests? -->
<!-- A: Use real instances for *managed* out-of-process dependencies you own (like your application's PostgreSQL DB); mock only *unmanaged* external dependencies visible to third parties (like an email provider or Stripe API). -->

---

## VI. Personal Feynman Synthesis & Field Notes
*(Add your own closed-book invariants, production benchmarks, or extra `<!-- Q: ... --><!-- A: ... -->` cards below, then run `make sync`.)*
