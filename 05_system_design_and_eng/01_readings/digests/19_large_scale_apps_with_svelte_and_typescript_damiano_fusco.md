# Reading Guide: Large Scale Apps with Svelte and TypeScript (Damiano Fusco)

- **Work:** *Large Scale Apps with Svelte and TypeScript*: Damiano Fusco
- **Track / Course:** `SYS-601`
- **Why it is on the list:** Compiled reactive frontend architecture, state boundaries & modular scaling
- **Format & Scope:** `PDF` · `272 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Frontend codebases rot as team size grows: global mutable stores become untraceable, API contracts drift from UI components, and virtual-DOM re-render overhead bloats bundles.

---

## 2. Main ideas

1. **Compiler-Driven Reactivity + Clean Boundaries:** Pair Svelte's compile-time reactivity with strict TypeScript API clients, feature-sliced state stores, i18n discipline, and deterministic unit/component testing.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Svelte vs. React Ecosystem** | Smaller runtime bundle, less boilerplate, fine-grained compiled reactivity. | Smaller third-party component ecosystem and hiring pool than React. | Choose React for large enterprise hiring pools; Svelte/SvelteKit for lean, high-performance web apps. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Feature-Sliced Project Architecture & TypeScript Discipline
- [ ] **02.** Reactive Store Design & State Boundary Isolation
- [ ] **03.** Typed API Clients, Mocking & Error-State Modeling
- [ ] **04.** Reusable Component Systems, Accessibility & Internationalization
- [ ] **05.** Automated Testing & Production Bundle Optimization

---

## 5. Recall questions

<!-- Q: What architectural risk arises when UI components directly invoke `fetch()` against backend URLs? -->
<!-- A: It scatters URL formatting, auth headers, retry logic, and response parsing across presentation code; isolating a typed API client layer enables contract validation, centralized error handling, and deterministic mocking. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
