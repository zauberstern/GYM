# DBS-701: Database Systems

| Group | Units | Planned hours | Result decided by | Evidence tier |
| :--- | :---: | :---: | :--- | :--- |
| Core | `10` | `300h` | Public engine repository, the Elle checker and recorded defences | B (public artifact with a recorded defence) |

---

## I. Scope, Technical Nuance & Engineering Discipline

1. **Storage & Concurrency Physics:** Building a production-grade database engine requires mastering the RUM Conjecture (Read/Update/Memory trade-offs), slotted-page binary layouts, Lehman-Yao B-Link concurrency, LSM leveled vs. size-tiered compaction stalls under Zipfian skew, and ARIES/WAL recovery under torn pages and Linux `fsyncgate` EIO faults.
2. **Formal Specification Before Systems Code:** Concurrency and consensus protocols fail on 1-in-10,000,000 interleavings. Every distributed or isolation state machine is first model-checked exhaustively in **TLA+ / PlusCal** (*Practical TLA+*), implemented with hardware-accurate ARM64 `Acquire`/`Release` atomics (*Rust Atomics and Locks*, zero false sharing), and tortured under a **100,000-seed Deterministic Simulation Testing (DST)** harness.
3. **Scope Discipline (Ship v0.1 First):** An embedded, crash-safe, formally verified Rust LSM+MVCC/SSI engine shipped publicly with honest YCSB benchmarks beats an unfinished distributed SQL prototype.

---

## II. Course materials

| Stage | Directory / Artifact | Purpose |
| :--- | :--- | :--- |
| **1. Readings** | [`01_readings/digests/00_INDEX.md`](01_readings/digests/00_INDEX.md) · [`01_readings/DBMS_CANON_PAPERS_AND_COURSES.md`](01_readings/DBMS_CANON_PAPERS_AND_COURSES.md) | 4 reading guides (Petrov *Database Internals*, *DuckDB in Action*, Mara Bos *Rust Atomics & Locks*, Hillel Wayne *Practical TLA+*) + CMU 15-445/15-721 |
| **2. Lectures** | [`02_lectures/`](02_lectures/) | 1-page subsystem RFCs, binary page diagrams, and formal TLA+ invariants |
| **3. Recitations** | [`03_recitations/INTERNALS_AND_PAPER_DRILLS.md`](03_recitations/INTERNALS_AND_PAPER_DRILLS.md) | Closed-book ARIES traces, isolation anomaly proofs (`G0-G2`), and RUM derivations |
| **4. Assignments** | [`04_assignments/DBMS_PROJECT_AND_OSS_CONTRIBUTIONS.md`](04_assignments/DBMS_PROJECT_AND_OSS_CONTRIBUTIONS.md) | 6-phase Rust DBMS Project build + upstream DB OSS PR ladder |
| **5. Exams** | [`05_exams/CORRECTNESS_AND_BENCHMARK_REVIEW.md`](05_exams/CORRECTNESS_AND_BENCHMARK_REVIEW.md) | Review checklist (pass bar items first, stretch items after): DST, Elle SSI, TLA+ TLC, Miri/Loom, and DuckDB/RocksDB bake-off |

---

## III. Release plan

| Release | When | Engine scope (separate repository) | Optional upstream work |
| :--- | :---: | :--- | :--- |
| **v0.1 (pass bar)** | Quarters 1 to 3, 300 hours | Crash-safe Rust key-value engine: write-ahead log, LSM-tree, MVCC snapshot reads, and a deterministic simulation harness that CI runs on fixed seeds | None required. The bar is the engine and its 2 recorded defences |
| **v0.1 stretch** | Same window, only if ahead of plan | TLA+ specification of the commit protocol checked with TLC, serializable isolation checked with Elle, YCSB benchmark write-up against SQLite and RocksDB with hardware and method stated | Pull requests in `Apache DataFusion`, `DuckDB`, `Limbo` or `PostgreSQL`. Tests, reproducers and bug fixes count |
| **v0.2 (outside this course)** | After the core | Vectorized columnar SQL execution, a Selinger-style join optimizer, Raft replication | One performance or feature pull request with a reproducible benchmark |

**Somebody else's checker.** The engine's transaction histories are checked in CI by Elle, the Jepsen project's consistency checker, at the isolation level the engine claims. The pass bar needs zero anomalies. This moves the check up from the advanced problems into the bar.

**Why the scope is this size.** CMU's 15-445 gives a full semester (about 180 hours at 12 hours a week) to four projects on a prepared teaching codebase. A from-scratch engine in 300 hours has room for a key-value store with recovery and tests, and not for a SQL layer, consensus and a formal proof as well. The larger items are kept as stretch work so that the pass bar is something that can be finished and shown.

---

## IV. Completion and outside assessment

- **Pass bar:** Public storage engine repository whose CI runs crash-recovery and deterministic simulation tests and an Elle history check with zero anomalies at the claimed isolation level, plus 2 recorded 60-minute defences: in each, the public beacon picks a subsystem, which is explained and then changed and tested live; plus one past exam from a public database systems course, picked by the public beacon from the registered list, sat closed-book in one recorded take and marked at 70% or higher against the published solutions.
- **Stretch:** A TLA+ specification checked with TLC, a reproducible benchmark write-up, and merged pull requests in an established open-source database.
- **Readiness check before the outside assessment:** 12 paper critiques and 6 engine subsystems with tests.
- **Recorded defences needed:** 2 on beacon-picked course material, 1 closed-book exam paper. Each is registered before it starts and published whether it passes or fails.
- **Pass mark for a defence:** The requested change compiles, and its named tests and the crash-recovery suite pass on camera inside the time limit.
- **Pass mark for the exam paper:** 70% or higher against the published solutions. The marked script is published with the recording so anyone can re-mark it. The papers the beacon picks from are listed in [`ledger/defence_bank.json`](../ledger/defence_bank.json).
- **Reading units and tests:** [`reading/DBS-701/`](../reading/DBS-701/README.md). Each core source is split into units with a closed-book test; `make reading` shows which are open.
- **Where the result is recorded:** [`ledger/external_proofs.json`](../ledger/external_proofs.json), with a link anyone can open. Units count as earned only once that link exists. See [`00_REQUIREMENTS.md`](../00_REQUIREMENTS.md).
- **Harder problems:** [`00_ADVANCED_PROBLEMS.md`](../00_ADVANCED_PROBLEMS.md#dbs-701).
