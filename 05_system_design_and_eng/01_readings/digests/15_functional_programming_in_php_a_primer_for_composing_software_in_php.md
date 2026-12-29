# Reading Guide: Functional Programming in PHP A Primer for Composing Software in PHP (Michael Bruno Lochemem)

- **Work:** *Functional Programming in PHP*: Michael Bruno
- **Track / Course:** `SYS-601`
- **Why it is on the list:** Pure functions, immutability & algebraic composition in PHP
- **Format & Scope:** `PDF` · `169 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Mutable shared state, hidden side effects, and null-returning chains in legacy PHP applications cause non-deterministic bugs and tangled test suites.

---

## 2. Main ideas

1. **Pure Composition:** Separate deterministic domain transformations from I/O edges using immutable value objects (`readonly`), higher-order pipelines (`map`/`filter`/`reduce`), and explicit Option/Result-style error handling.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Functional Composition in PHP** | Dramatically improves predictability and unit-testability. | PHP lacks native tail-call optimization and concise algebraic data types, so deep functional abstractions can incur call-stack overhead and alienate idiomatic PHP teams. | Pragmatic hybrid: immutable DTOs + pure domain services + standard PHP 8.x syntax. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Pure Functions, Referential Transparency & Immutability
- [ ] **02.** Higher-Order Functions, Closures & Collection Pipelines
- [ ] **03.** Currying, Partial Application & Function Composition
- [ ] **04.** Safe Error Handling Without Null-Pointer Cascades
- [ ] **05.** Isolating Side Effects at Architectural Boundaries

---

## 5. Recall questions

<!-- Q: Why must deep recursion be avoided when applying functional patterns in PHP? -->
<!-- A: PHP's Zend Engine does not guarantee Tail-Call Optimization (TCO), so recursive list processing overflows the call stack on large inputs; use iterative generators or collection pipelines instead. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
