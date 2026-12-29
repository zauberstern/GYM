# Reading Guide: Seriously Good Software - Code that Works, Survives, and Wins (Java). (Marco Faella)

- **Work:** *Seriously Good Software: Code That Works, Survives, and Wins*: Marco Faella
- **Track / Course:** `SYS-601`
- **Why it is on the list:** Multi-dimensional software quality trade-offs (Time, Space, Readability, Reliability, Thread Safety)
- **Format & Scope:** `PDF` · `330 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Engineers optimize blindly along one axis (usually raw speed or clever brevity) without realizing how every design choice trades off CPU time, memory footprint, readability, contract reliability, and concurrency safety.

---

## 2. Main ideas

1. **Quality-Axis Engineering:** Re-implement the same core abstraction (e.g., a connected-component water container network) across distinct optimization targets: proving concretely how data-structure choices shift O(1)/O(α(N))/O(N) costs and memory bytes per object.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Time-Optimal vs. Space-Optimal Implementations** | Caching/union-find accelerates queries to near-O(1). | Adds pointer/object-header memory overhead and invalidation complexity. | Profile actual bottleneck first; pick the simplest structure that meets p99 + memory budgets. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Software Quality Taxonomy: Functional vs. Non-Functional Axes
- [ ] **02.** Time Complexity Optimization (Union-Find & Amortized Costs)
- [ ] **03.** Space Efficiency & Memory-Layout Compression
- [ ] **04.** Design-by-Contract: Preconditions, Postconditions & Invariants
- [ ] **05.** Readability, Maintainability & Defensive Thread Safety

---

## 5. Recall questions

<!-- Q: Why does optimizing for minimum memory footprint often conflict with both readability and CPU speed? -->
<!-- A: Bit-packing and flat primitive arrays eliminate object headers and pointers (saving 5–10× RAM), but require bitwise encoding/decoding logic and lose type-safe domain abstractions. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
