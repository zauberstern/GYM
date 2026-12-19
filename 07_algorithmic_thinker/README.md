<img src="../assets/sigils/accademia_euclidea.jpg" align="right" width="92" alt="Collegium Algorithmae" />

# 🧩 Track 7 (P0-d): First-Principles Algorithmic Thinker

> **Philosophy:** Do **not** memorize 500 LeetCode solutions. Master **invariants, problem reductions, amortized bounds, and state-space modeling** so you can derive optimal solutions to *unseen* HackerRank SWE challenges, Staff coding rounds, and real DBMS/systems bottlenecks under time pressure.

---

## 5-Stage Mastery Architecture

| Stage | Folder | Purpose |
| :--- | :--- | :--- |
| **1. Readings** | [`01_readings/digests/00_COMPENDIUM_INDEX.md`](01_readings/digests/00_COMPENDIUM_INDEX.md) · [`ALGO_CANON_AND_PROOFS.md`](01_readings/ALGO_CANON_AND_PROOFS.md) | **2/2 (100%)** Transformative Digests: *Competitive Programming 4 (Book 1 & Book 2)* + MIT 6.006/6.046, Kleinberg-Tardos, La Rocca, *EPI in Python* |
| **2. Lectures** | [`02_lectures/`](02_lectures/) | Invariant derivation templates + **Phase II Russian ICPC Gauntlet** ([ALG_801_ITMO_OLYMPIAD_GAUNTLET.md](02_lectures/ALG_801_ITMO_OLYMPIAD_GAUNTLET.md)) |
| **3. Recitations** | [`03_recitations/INVARIANT_AND_ERROR_LOG.md`](03_recitations/INVARIANT_AND_ERROR_LOG.md) | 20-min struggle-first timed drills + Spaced Re-Solve Log (`1d → 4d → 14d`) |
| **4. Assignments** | [`04_assignments/ALGO_CAPSTONES_AND_DECORE_REPO.md`](04_assignments/ALGO_CAPSTONES_AND_DECORE_REPO.md) | Systems-grade DS builds + **C++20 Russian Stress-Test Kit** ([stress_kit/stress.sh](04_assignments/stress_kit/stress.sh)) |
| **5. Exams** | [`05_exams/TIMED_HACKERRANK_AND_OA_SIMULATOR.md`](05_exams/TIMED_HACKERRANK_AND_OA_SIMULATOR.md) | Proctored 90m HackerRank OAs + **Codeforces/AtCoder/ICPC `+2` Upsolve Log** ([CODEFORCES_AND_ICPC_UPSOLVE_LOG.md](05_exams/CODEFORCES_AND_ICPC_UPSOLVE_LOG.md)) |

---

## 12-Week First-Principles Mastery Ladder

| Weeks | Algorithmic Pillar | Core Mental Model / Proof Technique | Direct Systems / DBMS Synergy |
| :-: | :--- | :--- | :--- |
| **1–2** | **Invariants, Two-Pointers, Sliding Window & Binary Search on Answer** | Monotonicity proofs (`f(x)` transitions `False → True` once) | LSM-Tree SSTable range scans, rate-limiter windows |
| **3–4** | **Trees, Heaps, Tries & Order-Statistic Structures** | Subtree decomposition, lazy propagation, amortized `O(log n)` | B+Tree splits, prefix compression, top-K query execution |
| **5–6** | **Graphs, Shortest Paths, SCCs & Union-Find** | Cut property, Dijkstra relaxation invariant, Tarjan low-link | Deadlock detection (waits-for graph), SSI cycle detection |
| **7–8** | **Dynamic Programming (State-Space DAGs) & Greedy Exchange** | Optimal substructure, topological state ordering, exchange proofs | SQL Cost-Based Query Optimizer (Selinger DP join ordering!) |
| **9–10** | **Strings, Hashing & Probabilistic Data Structures** | Rolling hash, KMP/Z-function, Bloom/Cuckoo/HyperLogLog/Count-Min | SSTable Bloom filters, cardinality estimation in SQL planners |
| **11–12** | **Interleaved Mastery & ICPC Hard-Wall Escalation** | *CP4 Book 1* zero-hint timed synthesis → *CP4 Book 2* (`ALG-801`: Dinic Max-Flow/Min-Cut, Suffix Arrays, HLD, Geometry, Sprague-Grundy) + `stress.sh` verification | Zero-hint derivation + clean bug-free first compile under ASan/UBSan |
