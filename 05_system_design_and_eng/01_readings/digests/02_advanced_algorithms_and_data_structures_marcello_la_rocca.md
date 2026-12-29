# Reading Guide: Advanced Algorithms and Data Structures (Marcello La Rocca)

- **Work:** *Advanced Algorithms and Data Structures*: Marcello La Rocca
- **Track / Course:** `ALG-601`
- **Why it is on the list:** Applied post-CLRS data structures for spatial, probabilistic & optimization workloads
- **Format & Scope:** `PDF` · `769 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Standard hash maps and balanced BSTs break down under modern systems workloads: nearest-neighbor geospatial queries, memory-constrained membership testing, fuzzy string matching, and NP-hard combinatorial scheduling.
2. Engineers often reach for brute-force scans or external SaaS dependencies when a specialized in-memory structure solves the problem in microseconds with bounded memory.

---

## 2. Main ideas

1. **Priority & Probabilistic Structures:** D-way heaps for cache-friendly priority queues, Treaps (randomized BST + heap), and Bloom filters for sub-linear memory membership checks.
2. **Spatial & Multi-Dimensional Indexing:** k-d trees, SS-trees, and R-tree intuition for range and k-NN queries in high-throughput search and mapping.
3. **Metaheuristics & Graph Optimization:** Simulated annealing, genetic algorithms, and gradient-free search when exact dynamic programming is intractable.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Bloom Filters** | Orders-of-magnitude memory reduction with O(k) lookup; zero false negatives. | Non-zero false positives; standard Bloom filters cannot delete items (requires Counting/Cuckoo variants). | Cuckoo filters, Quotient filters, or exact HashSet when RAM is abundant. |
| **k-d Trees / Spatial Trees** | Sub-linear nearest-neighbor search in low dimensions (2D–10D). | Suffers the 'curse of dimensionality' above ~20D, degrading toward O(N) linear scans. | HNSW (Hierarchical Navigable Small World) or IVF-PQ for high-dimensional vector search. |
| **Metaheuristics (Simulated Annealing / GA)** | Finds strong feasible solutions to NP-hard routing/scheduling problems. | No optimality guarantee; sensitive to cooling schedules and hyperparameter tuning. | ILP/SAT/SMT solvers (OR-Tools, Z3) for medium-sized exact instances. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Cache-Friendly Priority Queues (D-Way Heaps) & Treaps
- [ ] **02.** Probabilistic Membership: Bloom Filters & False-Positive Sizing
- [ ] **03.** Prefix & String Indexing: Tries, Radix Trees & Disjoint Sets
- [ ] **04.** Spatial Partitioning: k-d Trees, SS-Trees & Nearest-Neighbor Search
- [ ] **05.** Graph Search, Shortest Paths & Planar Embedding
- [ ] **06.** Metaheuristics: Gradient Descent, Simulated Annealing & Genetic Algorithms

---

## 5. Recall questions

<!-- Q: Why do k-d trees degrade on 128-dimensional embeddings, and what replaces them in production? -->
<!-- A: In high dimensions, almost all points are nearly equidistant and hyperspheres intersect nearly every axis-aligned hyperplane, forcing the search to visit most leaves (~O(N)). Production systems use approximate nearest-neighbor indexes like HNSW or IVF-PQ. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
