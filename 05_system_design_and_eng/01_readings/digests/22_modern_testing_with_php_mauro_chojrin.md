# Reading Guide: Modern Testing with PHP (Mauro Chojrin)

- **Work:** *Modern Testing with PHP*: Mauro Chojrin
- **Track / Course:** `SYS-601`
- **Why it is on the list:** Automated PHPUnit/Pest testing strategy, test doubles & refactoring safety nets
- **Format & Scope:** `PDF` · `187 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Untested legacy PHP services turn every production deploy into a manual regression gamble, while over-mocked test suites break on every internal refactor.

---

## 2. Main ideas

1. **Behavior-Driven Verification:** Combine fast unit tests for pure domain logic with targeted integration tests against real databases/HTTP boundaries, using stubs/fakes judiciously.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **High-Coverage Integration Tests vs. Pure Unit Tests** | Integration tests catch SQL/serialization bugs mocks miss. | Slower execution and flakier setup if shared state isn't isolated per transaction. | Test Pyramid / Honeycomb: pure domain unit tests + containerized DB integration tests. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Testing Fundamentals & Deterministic Assertions
- [ ] **02.** Test Doubles: Dummies, Stubs, Spies, Mocks & Fakes
- [ ] **03.** Testing Database, HTTP & External Service Boundaries
- [ ] **04.** Test-Driven Refactoring of Legacy Code
- [ ] **05.** CI Pipelines, Static Analysis & Coverage Discipline

---

## 5. Recall questions

<!-- Q: What is the practical difference between a Stub and a Mock in unit testing? -->
<!-- A: A Stub supplies canned indirect inputs to the system under test (state verification), whereas a Mock asserts that specific outbound interactions/calls occurred (behavior verification, which can over-couple tests to implementation details). -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
