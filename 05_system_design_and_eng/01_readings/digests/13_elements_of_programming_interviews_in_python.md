# Transformative Digest: Elements of Programming Interviews in Python

- **Canonical Work:** *Elements of Programming Interviews in Python (EPI)*: Adnan Aziz, Tsung-Hsien Lee & Amit Prakash
- **Track / Course:** `ALG-601`
- **Curricular Role:** Interview-calibrated algorithmic rigor, invariants & complexity proof drills
- **Format & Scope:** `PDF` · `432 pages` (raw file locally gitignored; never tracked)
- **Public Distribution Notice:** 100% original transformative synthesis & trade-off analysis: zero verbatim excerpts, exercises, or publisher copy.

---

## I. Problem Space (What Breaks Without This)

1. Knowing textbook algorithms passively fails under 45-minute live coding pressure where off-by-one boundary invariants, memory constraints, and unseen edge cases eliminate 95% of candidates.

---

## II. Solution Space (Core Mental Models, Mechanisms & Invariants)

1. **Invariant-First Problem Solving:** State loop invariants, base cases, and exact time/space complexity before coding; master bit manipulation, arrays/Dutch National Flag, linked-list pointer surgery, heaps, BSTs, DP state compression, and graph traversals.

---

## III. End-to-End Trade-Off Matrix (Pros, Cons, Failure Modes & Alternatives)

| Dimension / Mechanism | Pros (Where It Shines) | Cons & Blind Spots (Where It Fails) | Alternatives / Complements |
| :--- | :--- | :--- | :--- |
| **Curated High-Density Problem Bank (EPI)** | Deeply teaches reusable proof patterns and Pythonic space optimizations. | Less breadth on modern competitive-programming topics (segment trees, flows, heavy-light decomposition). | Pair with `ALG-801` ITMO/Codeforces stress-testing & CP-Algorithms. |

---

## IV. Non-Verbatim Thematic Mastery Map

*(Pretest-First: Before starting each unit, write 2 falsifiable questions it must answer. Check off only after closed-book Feynman recall.)*

- [ ] **Unit 01 , ** Primitive Types, Bit Manipulation & Array Invariants
- [ ] **Unit 02 , ** Strings, Linked Lists, Stacks & Queues
- [ ] **Unit 03 , ** Binary Trees, Heaps & Binary Search Trees
- [ ] **Unit 04 , ** Searching, Hash Tables & Sorting Trade-Offs
- [ ] **Unit 05 , ** Recursion, Backtracking, Dynamic Programming & Greedy
- [ ] **Unit 06 , ** Graphs, Concurrency & Algorithmic Design Patterns

---

## V. Adversarial Oral Defense & FSRS Active-Recall Cards

<!-- Q: How does the Dutch National Flag partitioning invariant achieve O(N) time and O(1) extra space? -->
<!-- A: It maintains four contiguous regions, less-than, equal-to, unclassified, and greater-than, using three pointers (`smaller`, `equal`, `larger`), shrinking the unclassified region by 1 on every iteration. -->

---

## VI. Personal Feynman Synthesis & Field Notes
*(Add your own closed-book invariants, production benchmarks, or extra `<!-- Q: ... --><!-- A: ... -->` cards below, then run `make sync`.)*
