# Reading Guide: PHP 8 Objects, Patterns, and Practice Volume 2 Mastering Essential Development Tools (Matt Zandstra)

- **Work:** *PHP 8 Objects, Patterns, and Practice: Vol. 2 (Tooling, Testing & CI)*: Matt Zandstra
- **Track / Course:** `SYS-601`
- **Why it is on the list:** Professional PHP engineering lifecycle: Composer, standards, testing & automation
- **Format & Scope:** `PDF` · `356 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Code quality erodes rapidly without automated dependency management, static analysis, repeatable builds, and continuous verification.

---

## 2. Main ideas

1. **Automated Delivery Discipline:** Standardize PSR autoloading/style, Composer lockfile hygiene, PHPUnit regression suites, static analysis (PHPStan/Psalm), and reproducible CI/CD pipelines.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Strict Static Analysis (PHPStan Level 8/9) in CI** | Eliminates entire classes of runtime null/type errors before deploy. | High initial onboarding cost on legacy untyped codebases. | Adopt incrementally via baseline files (`phpstan-baseline.neon`) while enforcing strict mode on new code. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Composer Dependency Resolution & PSR Standards
- [ ] **02.** Automated Testing with PHPUnit & Coverage Discipline
- [ ] **03.** Static Analysis, Coding Standards & Automated Refactoring
- [ ] **04.** Continuous Integration & Zero-Downtime Deployment Pipelines

---

## 5. Recall questions

<!-- Q: Why should `composer.lock` always be committed for applications but omitted for reusable libraries? -->
<!-- A: Applications need bit-for-bit reproducible dependency versions across dev/CI/prod, whereas libraries must test against the range of compatible versions declared in `composer.json`. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
