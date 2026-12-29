# Reading Guide: Competitive Programming 4 - Book 2 (Steven Halim, Felix Halim, Suhendry Effendy)

- **Work:** *Competitive Programming 4: Book 2 (Advanced Topics)*: Steven Halim, Felix Halim & Suhendry Effendy
- **Track / Course:** `ALG-601` (advanced)
- **Why it is on the list:** Advanced contest reference: Flows, Number Theory, Stringology, Geometry & NP-Hard
- **Format & Scope:** `PDF` · `352 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Reaching Russian/ITMO-caliber algorithmic dominance (Codeforces 2100+ / top quant interviews) requires mastering the 'hard wall' topics that separate standard SWEs from true algorithmic thinkers: Max-Flow/Min-Cut reductions, Suffix Arrays, Computational Geometry, and Game Theory.

---

## 2. Main ideas

1. **Advanced Reductions & Mathematical Machinery:** Master Dinic's Max-Flow & Min-Cost Max-Flow, Sieve/Miller-Rabin/CRT/Combinatorics, KMP/Z-Algorithm/Aho-Corasick/Suffix Automaton, Convex Hull & Line-Sweep Geometry, Sprague-Grundy Nim Games, Heavy-Light Decomposition (HLD), and Meet-in-the-Middle.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Advanced ICPC Arsenal (CP4 Book 2)** | Unlocks the top 0.5% of contest problems and proves mathematical maturity. | Lower direct frequency in routine CRUD engineering interviews compared to Book 1; requires disciplined time-boxing so it doesn't starve `SYS-601` / `CLD-502`. | Deploy in Quarter 2–III (`ALG-601` (advanced) Assessment Weeks) with strict 25-minute derivation + stress-test discipline. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Mathematics: Prime Sieves, Modular Inverse, CRT, Matrix Exponentiation & Combinatorics
- [ ] **02.** String Processing: KMP, Rolling Hash, Suffix Arrays, LCP & Aho-Corasick
- [ ] **03.** Computational Geometry: Cross Products, Convex Hull & Line Sweep
- [ ] **04.** Network Flow: Dinic's Algorithm, Bipartite Matching & Min-Cut Reductions
- [ ] **05.** Advanced Trees & Graphs: LCA, Heavy-Light Decomposition (HLD) & Centroid Decomposition
- [ ] **06.** Combinatorial Game Theory (Sprague-Grundy), Meet-in-the-Middle & NP-Hard Pruning

---

## 5. Recall questions

<!-- Q: Why is Max-Flow / Min-Cut considered one of the most powerful modeling tools in competitive programming? -->
<!-- A: By the Max-Flow Min-Cut Theorem, any binary-partitioning optimization with unary assignment costs and pairwise disagreement penalties (e.g., Project Selection / Closure Problem) reduces directly to an `s-t` Min-Cut solvable in polynomial time via Dinic's algorithm. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
