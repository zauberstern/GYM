# Reading Guide: Elements of Programming Interviews in Python

- **Work:** *Elements of Programming Interviews in Python (EPI)*: Adnan Aziz, Tsung-Hsien Lee & Amit Prakash
- **Track / Course:** `ALG-601`
- **Why it is on the list:** Interview-calibrated algorithmic rigor, invariants & complexity proof drills
- **Format & Scope:** `PDF` · `432 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Knowing textbook algorithms passively fails under 45-minute live coding pressure where off-by-one boundary invariants, memory constraints, and unseen edge cases eliminate 95% of candidates.

---

## 2. Main ideas

1. **Invariant-First Problem Solving:** State loop invariants, base cases, and exact time/space complexity before coding; master bit manipulation, arrays/Dutch National Flag, linked-list pointer surgery, heaps, BSTs, DP state compression, and graph traversals.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Curated High-Density Problem Bank (EPI)** | Deeply teaches reusable proof patterns and Pythonic space optimizations. | Less breadth on modern competitive-programming topics (segment trees, flows, heavy-light decomposition). | Pair with `ALG-601` (advanced) ITMO/Codeforces stress-testing & CP-Algorithms. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Primitive Types, Bit Manipulation & Array Invariants
- [ ] **02.** Strings, Linked Lists, Stacks & Queues
- [ ] **03.** Binary Trees, Heaps & Binary Search Trees
- [ ] **04.** Searching, Hash Tables & Sorting Trade-Offs
- [ ] **05.** Recursion, Backtracking, Dynamic Programming & Greedy
- [ ] **06.** Graphs, Concurrency & Algorithmic Design Patterns

---

## 5. Recall questions

<!-- Q: How does the Dutch National Flag partitioning invariant achieve O(N) time and O(1) extra space? -->
<!-- A: It maintains four contiguous regions, less-than, equal-to, unclassified, and greater-than, using three pointers (`smaller`, `equal`, `larger`), shrinking the unclassified region by 1 on every iteration. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
