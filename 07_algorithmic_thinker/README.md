<img src="../assets/sigils/accademia_euclidea.png" align="right" width="84" alt="Accademia Euclidea" />

# ALG-601 / ALG-801: Algorithmic Reasoning & Competitive Programming

| Priority | Credits | Target Hours | External Judge |
| :--- | :---: | :---: | :--- |
| `P0-#1` | `12` | `100h` | Public Codeforces Rated Profile (`>= 1900` Core / `>= 2100` Titan) + Stress-Test Logs |

---

## I. Scope, Algorithmic Nuance & Systems Transfer

1. **Proof-First Derivation Over Pattern Memorization:** Memorizing 500 static solutions fails on novel constraints. Every problem begins with complexity sizing (`N <= 10^5 -> O(N log N)`), explicit loop invariants, exchange arguments, or state-space DAG formulations before writing a line of code.
2. **Hardware-Aware Constant Factors & Adversarial Robustness:** Real systems and elite contests punish naive Big-O. Covers cache-friendly Eytzinger binary search, Fenwick vs. Segment Tree constant factors, randomized `splitmix64` hashing against `O(N^2)` anti-hash killers, and C++20 `ASan`/`UBSan` randomized differential stress-testing (`stress_kit/stress.sh`).
3. **Direct Database & Systems Synergy:** Every algorithmic pillar maps to a real production primitive: Selinger subset DP (SQL join ordering), Tarjan SCC / cycle detection (deadlock and SSI detection), Bloom/HLL sketches (SSTable filtering and cardinality estimation), and external merge sort (`O(N/B log_{M/B} N/B)` I/O bounds).

---

## II. Five-Stage Curriculum Map

| Stage | Directory / Artifact | Purpose |
| :--- | :--- | :--- |
| **1. Readings** | [`01_readings/digests/00_COMPENDIUM_INDEX.md`](01_readings/digests/00_COMPENDIUM_INDEX.md) · [`01_readings/ALGO_CANON_AND_PROOFS.md`](01_readings/ALGO_CANON_AND_PROOFS.md) | **2/2 (100%)** transformative digests (*Competitive Programming 4, Books 1 & 2*) + MIT 6.006/6.046, Kleinberg-Tardos, La Rocca, *EPI in Python* |
| **2. Lectures** | [`02_lectures/INVARIANT_DERIVATION_TEMPLATE.md`](02_lectures/INVARIANT_DERIVATION_TEMPLATE.md) · [`02_lectures/ALG_801_ITMO_OLYMPIAD_GAUNTLET.md`](02_lectures/ALG_801_ITMO_OLYMPIAD_GAUNTLET.md) | Formal invariant derivation templates and Phase II Russian/ITMO Olympiad syllabus |
| **3. Recitations** | [`03_recitations/INVARIANT_AND_ERROR_LOG.md`](03_recitations/INVARIANT_AND_ERROR_LOG.md) | 20-minute struggle-first drills + blind spaced re-solves (`D+1 -> D+4 -> D+14`) |
| **4. Assignments** | [`04_assignments/ALGO_CAPSTONES_AND_DECORE_REPO.md`](04_assignments/ALGO_CAPSTONES_AND_DECORE_REPO.md) · [`04_assignments/stress_kit/stress.sh`](04_assignments/stress_kit/stress.sh) | Systems DS capstones (Bloom/HLL, Selinger DP, 10GB External Sort, Lock-Free SkipList) + C++20 ASan/UBSan stress kit |
| **5. Exams** | [`05_exams/TIMED_HACKERRANK_AND_OA_SIMULATOR.md`](05_exams/TIMED_HACKERRANK_AND_OA_SIMULATOR.md) · [`05_exams/CODEFORCES_AND_ICPC_UPSOLVE_LOG.md`](05_exams/CODEFORCES_AND_ICPC_UPSOLVE_LOG.md) | Timed 90m HackerRank OAs + 180m ICPC Hard-Wall Boss Exam + `+2` Upsolve Log |

---

## III. 12-Week Mastery Progression

| Weeks | Pillar | Core Proof Technique | Systems / DBMS Transfer |
| :-: | :--- | :--- | :--- |
| **1-2** | **Invariants, Two-Pointers & Binary Search on Answer** | Monotonicity (`False -> True` transition) | LSM SSTable scans, rate-limiter sliding windows |
| **3-4** | **Trees, Heaps, Fenwick & Segment Trees** | Lazy propagation, amortized `O(log N)` | B+Tree page splits, top-K execution |
| **5-6** | **Graphs, Shortest Paths, Tarjan SCC & UFDS** | Cut property, Dijkstra relaxation, low-link | Deadlock waits-for graph, SSI cycle detection |
| **7-8** | **Dynamic Programming & Greedy Exchange** | Optimal substructure, topological state DAGs | Selinger `O(3^n)` SQL join-order optimizer |
| **9-10** | **Stringology, Hashing & Probabilistic Sketches** | KMP, Suffix Arrays, Bloom/Cuckoo/HLL | SSTable Bloom filters, cardinality estimation |
| **11-12** | **ICPC Hard-Wall Escalation (`CP4 Book 2`)** | Dinic Max-Flow/Min-Cut, HLD, Geometry, Sprague-Grundy | Zero-hint derivation verified via `stress.sh` |

---

## IV. Graduation & External Verification

- **External Proof Requirement ([`ledger/external_proofs.json`](../ledger/external_proofs.json)):** Public Codeforces rated profile reaching Candidate Master (`1900+`, Core) / Master (`2100+`, Titan) + `>= 8` timed 90m OAs (`>= 2.5/3`) + ASan/UBSan `stress.sh` verification logs.
- **Advanced Depth Extensions:** [`00_ADVANCED_CHALLENGES_AND_NUANCE_BANK.md`](../00_ADVANCED_CHALLENGES_AND_NUANCE_BANK.md#4-alg-601--alg-801-algorithmic-thinker--icpc-gauntlet) (Eytzinger Cache-Friendly Search & Adversarial `O(N^2)` Anti-Hash Killer Construction).
