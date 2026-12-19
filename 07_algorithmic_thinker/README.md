<img src="../assets/sigils/collegium_invariant.svg" align="right" width="68" alt="Collegium Algorithmae" />

# 🧩 Track 7 (P0-d): First-Principles Algorithmic Thinker

> **Philosophy:** Do **not** memorize 500 LeetCode solutions. Master **invariants, problem reductions, amortized bounds, and state-space modeling** so you can derive optimal solutions to *unseen* HackerRank SWE challenges, Staff coding rounds, and real DBMS/systems bottlenecks under time pressure.

---

## 5-Stage Mastery Architecture

| Stage | Folder | Purpose |
| :--- | :--- | :--- |
| **1. Readings** | [`01_readings/ALGO_CANON_AND_PROOFS.md`](01_readings/ALGO_CANON_AND_PROOFS.md) | MIT 6.006/6.046, Kleinberg-Tardos, La Rocca *Advanced Algorithms*, *EPI in Python* |
| **2. Lectures** | [`02_lectures/`](02_lectures/) | 1-page invariant derivation templates (Loop Invariants, Exchange Arguments, DP DAGs) |
| **3. Recitations** | [`03_recitations/INVARIANT_AND_ERROR_LOG.md`](03_recitations/INVARIANT_AND_ERROR_LOG.md) | 20-min struggle-first timed drills + Spaced Re-Solve Log (`1d → 4d → 14d`) |
| **4. Assignments** | [`04_assignments/ALGO_CAPSTONES_AND_DECORE_REPO.md`](04_assignments/ALGO_CAPSTONES_AND_DECORE_REPO.md) | Systems-grade data structure builds + public GitHub "Algorithmic Proofs" repo |
| **5. Exams** | [`05_exams/TIMED_HACKERRANK_AND_OA_SIMULATOR.md`](05_exams/TIMED_HACKERRANK_AND_OA_SIMULATOR.md) | Proctored 90-min HackerRank SWE OAs + 45-min Staff live coding mocks |

---

## 12-Week First-Principles Mastery Ladder

| Weeks | Algorithmic Pillar | Core Mental Model / Proof Technique | Direct Systems / DBMS Synergy |
| :-: | :--- | :--- | :--- |
| **1–2** | **Invariants, Two-Pointers, Sliding Window & Binary Search on Answer** | Monotonicity proofs (`f(x)` transitions `False → True` once) | LSM-Tree SSTable range scans, rate-limiter windows |
| **3–4** | **Trees, Heaps, Tries & Order-Statistic Structures** | Subtree decomposition, lazy propagation, amortized `O(log n)` | B+Tree splits, prefix compression, top-K query execution |
| **5–6** | **Graphs, Shortest Paths, SCCs & Union-Find** | Cut property, Dijkstra relaxation invariant, Tarjan low-link | Deadlock detection (waits-for graph), SSI cycle detection |
| **7–8** | **Dynamic Programming (State-Space DAGs) & Greedy Exchange** | Optimal substructure, topological state ordering, exchange proofs | SQL Cost-Based Query Optimizer (Selinger DP join ordering!) |
| **9–10** | **Strings, Hashing & Probabilistic Data Structures** | Rolling hash, KMP/Z-function, Bloom/Cuckoo/HyperLogLog/Count-Min | SSTable Bloom filters, cardinality estimation in SQL planners |
| **11–12** | **Interleaved Mastery & Speed Calibration** | Unseen mixed-topic HackerRank Hard / Staff rounds under clock | Zero-hint derivation + clean bug-free first compile |
