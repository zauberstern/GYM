# Reading Guide: PHP 8 Objects, Patterns, and Practice Mastering OO Enhancements, Design Patterns, and Essential Development Tools (Matt Zandstra)

- **Work:** *PHP 8 Objects, Patterns, and Practice (Complete Edition)*: Matt Zandstra
- **Track / Course:** `SYS-601`
- **Why it is on the list:** Comprehensive PHP 8 OO architecture, patterns & engineering tooling reference
- **Format & Scope:** `PDF` · `842 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Bridging the gap between ad-hoc PHP scripting and maintainable, strongly typed enterprise systems requires mastering both object design and automated delivery tooling.

---

## 2. Main ideas

1. **End-to-End PHP 8 Craft:** Synthesize strict PHP 8 typing, pragmatic GoF/enterprise patterns (Data Mapper, Strategy, Decorator), and automated CI/testing/static-analysis workflows.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Full-Stack OO Architecture vs. Lean Framework Conventions** | Maximizes framework independence and domain clarity. | Can duplicate abstractions already solved idiomatically by Symfony/Laravel. | Keep domain logic framework-agnostic while leveraging framework infrastructure at the edges. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Modern PHP 8 Object Model & Strict Typing
- [ ] **02.** OO Design Principles & Pattern Selection
- [ ] **03.** Enterprise Architecture & Persistence Patterns
- [ ] **04.** Composer, Static Analysis, PHPUnit & CI Automation

---

## 5. Recall questions

<!-- Q: How does the Data Mapper pattern differ from Active Record? -->
<!-- A: Active Record couples persistence methods (`save()`, `find()`) directly onto domain models (1:1 with tables), whereas Data Mapper keeps domain objects persistence-ignorant and delegates SQL mapping to a separate layer. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
