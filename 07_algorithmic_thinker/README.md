# ALG-601: Algorithms & Problem Solving

| Group | Units | Planned hours | Result decided by | Evidence tier |
| :--- | :---: | :---: | :--- | :--- |
| Core | `10` | `300h` | Codeforces rated contests and a recorded closed-book exam | A2 (account-bound result with a recorded defence) |

---

## I. Scope, Algorithmic Nuance & Systems Transfer

1. **Proof-First Derivation Over Pattern Memorization:** Memorizing 500 static solutions fails on novel constraints. Every problem begins with complexity sizing (`N <= 10^5 -> O(N log N)`), explicit loop invariants, exchange arguments, or state-space DAG formulations before writing a line of code.
2. **Hardware-Aware Constant Factors & Adversarial Robustness:** Real systems and rated contests punish naive Big-O. Covers cache-friendly Eytzinger binary search, Fenwick vs. Segment Tree constant factors, randomized `splitmix64` hashing against `O(N^2)` anti-hash killers, and C++20 `ASan`/`UBSan` randomized differential stress-testing (`stress_kit/stress.sh`).
3. **Direct Database & Systems Synergy:** Every algorithmic pillar maps to a real production primitive: Selinger subset DP (SQL join ordering), Tarjan SCC / cycle detection (deadlock and SSI detection), Bloom/HLL sketches (SSTable filtering and cardinality estimation), and external merge sort (`O(N/B log_{M/B} N/B)` I/O bounds).

---

## II. Course materials

| Stage | Directory / Artifact | Purpose |
| :--- | :--- | :--- |
| **1. Readings** | [`01_readings/digests/00_INDEX.md`](01_readings/digests/00_INDEX.md) · [`01_readings/ALGO_CANON_AND_PROOFS.md`](01_readings/ALGO_CANON_AND_PROOFS.md) | 2 reading guides (*Competitive Programming 4, Books 1 & 2*) + MIT 6.006/6.046, Kleinberg-Tardos, La Rocca, *EPI in Python* |
| **2. Lectures** | [`02_lectures/INVARIANT_DERIVATION_TEMPLATE.md`](02_lectures/INVARIANT_DERIVATION_TEMPLATE.md) · [`02_lectures/ADVANCED_CONTEST_TOPICS.md`](02_lectures/ADVANCED_CONTEST_TOPICS.md) | Formal invariant derivation templates and Phase II Russian/ITMO Olympiad syllabus |
| **3. Recitations** | [`03_recitations/INVARIANT_AND_ERROR_LOG.md`](03_recitations/INVARIANT_AND_ERROR_LOG.md) | 20-minute struggle-first drills + blind spaced re-solves (`D+1 -> D+4 -> D+14`) |
| **4. Assignments** | [`04_assignments/ALGORITHM_PROJECTS.md`](04_assignments/ALGORITHM_PROJECTS.md) · [`04_assignments/stress_kit/stress.sh`](04_assignments/stress_kit/stress.sh) | Systems DS capstones (Bloom/HLL, Selinger DP, 10GB External Sort, Lock-Free SkipList) + C++20 ASan/UBSan stress kit |
| **5. Exams** | [`05_exams/TIMED_HACKERRANK_AND_OA_SIMULATOR.md`](05_exams/TIMED_HACKERRANK_AND_OA_SIMULATOR.md) · [`05_exams/CODEFORCES_AND_ICPC_UPSOLVE_LOG.md`](05_exams/CODEFORCES_AND_ICPC_UPSOLVE_LOG.md) | Timed 90m HackerRank OAs + 180m ICPC Final Exam + `+2` Upsolve Log |

---

## III. Topic progression

| Weeks | Pillar | Core Proof Technique | Systems / DBMS Transfer |
| :-: | :--- | :--- | :--- |
| **1-2** | **Invariants, Two-Pointers & Binary Search on Answer** | Monotonicity (`False -> True` transition) | LSM SSTable scans, rate-limiter sliding windows |
| **3-4** | **Trees, Heaps, Fenwick & Segment Trees** | Lazy propagation, amortized `O(log N)` | B+Tree page splits, top-K execution |
| **5-6** | **Graphs, Shortest Paths, Tarjan SCC & UFDS** | Cut property, Dijkstra relaxation, low-link | Deadlock waits-for graph, SSI cycle detection |
| **7-8** | **Dynamic Programming & Greedy Exchange** | Optimal substructure, topological state DAGs | Selinger `O(3^n)` SQL join-order optimizer |
| **9-10** | **Stringology, Hashing & Probabilistic Sketches** | KMP, Suffix Arrays, Bloom/Cuckoo/HLL | SSTable Bloom filters, cardinality estimation |
| **11-12** | **ICPC Hard Problems (`CP4 Book 2`)** | Dinic Max-Flow/Min-Cut, HLD, Geometry, Sprague-Grundy | Zero-hint derivation verified via `stress.sh` |

**Why the bar is 1600.** Codeforces titles are Specialist at 1400, Expert at 1600 and Candidate Master at 1900. The earlier bar of 1400 after 10 contests was the entry of the Specialist band, and a benchmark against university programmes found it too low for the course this plan ranks first. The bar is now Expert over at least 20 rated contests, which makes a lucky streak much less likely to carry it, and the budget rose from 180 to 300 hours: 180 in quarters 1 and 2, and 120 in quarter 4. There is no solid published data on hours needed per rating band, so the budget is a judgement. If the rating is below 1600 after 20 contests the course stays open; the bar does not drop. A rating is bound to an account and not to a person, so the course also needs one recorded defence and one closed-book exam paper from a public algorithms course.

---

## IV. Completion and outside assessment

- **Pass bar:** Public handle with at least 20 rated contests and a rating of 1600 or higher (Expert), plus one past exam from a public algorithms course, picked by the public beacon from the registered list, sat closed-book in one recorded take and marked at 70% or higher against the published solutions.
- **Stretch:** Rating of 1900 or higher (Candidate Master).
- **Readiness check before the outside assessment:** 8 timed 90-minute problem sets at 2 of 3 solved or better.
- **Recorded defences needed:** 1 on beacon-picked course material, 1 closed-book exam paper. Each is registered before it starts and published whether it passes or fails.
- **Pass mark for a defence:** The picked problem is solved on camera and its stated check passes inside the time limit: an accepted verdict from the public judge, or the stress test against a brute-force solution.
- **Pass mark for the exam paper:** 70% or higher against the published solutions. The marked script is published with the recording so anyone can re-mark it. The papers the beacon picks from are listed in [`ledger/defence_bank.json`](../ledger/defence_bank.json).
- **Reading units and tests:** [`reading/ALG-601/`](../reading/ALG-601/README.md). Each core source is split into units with a closed-book test; `make reading` shows which are open.
- **Where the result is recorded:** [`ledger/external_proofs.json`](../ledger/external_proofs.json), with a link anyone can open. Units count as earned only once that link exists. See [`00_REQUIREMENTS.md`](../00_REQUIREMENTS.md).
- **Harder problems:** [`00_ADVANCED_PROBLEMS.md`](../00_ADVANCED_PROBLEMS.md#alg-601).
