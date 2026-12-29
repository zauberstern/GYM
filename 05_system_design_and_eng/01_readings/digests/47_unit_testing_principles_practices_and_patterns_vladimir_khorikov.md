# Reading Guide: Unit Testing Principles, Practices, and Patterns (Vladimir Khorikov)

- **Work:** *Unit Testing: Principles, Practices, and Patterns*: Vladimir Khorikov
- **Track / Course:** `SYS-601`
- **Why it is on the list:** The 4 Pillars of a good test, Classical vs. London schools & refactoring resistance
- **Format & Scope:** `PDF` · `305 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Many '90% coverage' test suites become a net negative: breaking on every harmless refactor (false positives) while still letting real production regressions slip through.

---

## 2. Main ideas

1. **Four Pillars Framework:** Optimize every test for (1) Protection against regressions, (2) **Resistance to refactoring** (test observable behavior, not internal mocks), (3) Fast feedback, and (4) Maintainability.
2. **Humble Object & Functional Core:** Separate complex domain logic (pure unit tests, zero mocks) from out-of-process controllers (targeted integration tests; mock only unmanaged external dependencies).

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Classical (Detroit) vs. London (Mockist) School** | Classical tests real collaborating domain objects, delivering high refactoring resistance. | London school isolates every class with mocks, causing brittle tests coupled to internal call sequences. | Classical school for domain core; mocks strictly at unmanaged external boundaries (SMTP, payment gateways). |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** The Four Pillars of a Valuable Unit Test
- [ ] **02.** Classical vs. London School of Unit Testing
- [ ] **03.** Mocks vs. Stubs & Managed vs. Unmanaged Dependencies
- [ ] **04.** Refactoring Toward the Humble Object / Functional Core Pattern
- [ ] **05.** Integration Testing Databases Without Brittle Mocks

---

## 5. Recall questions

<!-- Q: According to Khorikov, which external dependencies should you mock vs. test with real instances in integration tests? -->
<!-- A: Use real instances for *managed* out-of-process dependencies you own (like your application's PostgreSQL DB); mock only *unmanaged* external dependencies visible to third parties (like an email provider or Stripe API). -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
