# Reading Guide: Effective TypeScript 83 Specific Ways to Improve Your TypeScript, 2nd Edition (Dan Vanderkam)

- **Work:** *Effective TypeScript: 83 Specific Ways to Improve Your TypeScript (2nd Ed.)*: Dan Vanderkam
- **Track / Course:** `SYS-601`
- **Why it is on the list:** Type-level engineering, structural typing & soundness discipline
- **Format & Scope:** `PDF` · `404 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Teams treat TypeScript as 'JavaScript with `any` annotations', losing compile-time invariants while fighting confusing structural-type errors, bloated union types, and slow IDE type-checking.

---

## 2. Main ideas

1. **Types as Sets of Values:** Reason about `never`, `unknown`, unions, intersections, and assignability via set theory.
2. **Make Invalid States Unrepresentable:** Replace bags of optional fields with discriminated unions, narrow types cleanly, prefer `unknown` over `any`, and validate external I/O boundaries at runtime (Zod/Valibot).

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Strict Type-Level Modeling (Discriminated Unions + Branded Types)** | Catches state-machine and unit-mismatch bugs at compile time. | Overly clever recursive conditional types destroy compiler performance and readability. | Keep domain types crisp and explicit; validate untrusted JSON at boundaries. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** TypeScript's Type System as Sets & Structural Typing
- [ ] **02.** Type Inference, Widening & Narrowing Discipline
- [ ] **03.** Making Invalid States Unrepresentable (Discriminated Unions)
- [ ] **04.** Taming `any` with `unknown`, Type Guards & Boundary Validation
- [ ] **05.** Generics, Mapped Types & Compiler Performance Hygiene

---

## 5. Recall questions

<!-- Q: Why is `unknown` strictly safer than `any` at API/JSON boundaries? -->
<!-- A: `any` disables type-checking in both directions and silently propagates unchecked values; `unknown` accepts any value but forces explicit narrowing or runtime schema validation before any property access. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
