# Reading Guide: Competitive Programming 4 - Book 1 (Steven Halim, Felix Halim, Suhendry Effendy)

- **Work:** *Competitive Programming 4: Book 1 (The Lower Bound of Programming Contests)*: Steven Halim, Felix Halim & Suhendry Effendy
- **Track / Course:** `ALG-601`
- **Why it is on the list:** Systematic IOI/ICPC core repertoire: linear structures, trees, divide & conquer, DP & core graphs
- **Format & Scope:** `PDF` · `329 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Random LeetCode grinding produces brittle pattern-matching: candidates recognize memorized prompts but crumble on unseen ICPC/Codeforces/Quant-OA problems requiring exact asymptotic sizing, Fenwick/Segment Trees, or state-compressed DP.

---

## 2. Main ideas

1. **Complexity-First Classification:** Map problem constraints (`N <= 10^5` → `O(N log N)`, `N <= 20` → `O(2^N)` bitmask DP) immediately to battle-tested templates: Union-Find, Fenwick (BIT), Segment Trees with Lazy Propagation, Complete Search with Pruning, Classic DP, and Graph Traversals (SCC, Articulation Points, MST, Dijkstra/Bellman-Ford/Floyd-Warshall).

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Structured ICPC Reading List (CP4 Book 1) vs. Random Problem Grinding** | Eliminates blind spots systematically across every foundational ICPC topic with verified worst-case bounds. | High volume; passively reading templates without coding + stress-testing against brute force yields zero contest speed. | Implement every structure from blank file + verify with `stress_kit/stress.sh` (ASan/UBSan). |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Asymptotic Sizing, I/O Discipline & Ad-Hoc Implementation Rigor
- [ ] **02.** Non-Linear & Custom Structures: UFDS, Fenwick Tree & Segment Tree
- [ ] **03.** Complete Search, Bitmask Pruning, Divide & Conquer & Binary Search on Answer
- [ ] **04.** Dynamic Programming: Knapsack, LIS, Range DP, Bitmask DP & DAG DP
- [ ] **05.** Graph Foundations: Tarjan SCC, Bridges/Articulation Points, MST & Shortest Paths

---

## 5. Recall questions

<!-- Q: When should you choose a Fenwick Tree (Binary Indexed Tree) over a Segment Tree in timed contests? -->
<!-- A: Choose a Fenwick Tree when you only need point updates and invertible prefix range queries (like sum/XOR), it is ~10 lines of code with tiny constant factor. Use a Segment Tree for non-invertible range queries (min/max/GCD) or lazy range updates. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
