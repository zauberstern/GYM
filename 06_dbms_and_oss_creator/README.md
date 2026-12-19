<img src="../assets/sigils/accademia_ferri.png" align="right" width="84" alt="Accademia Ferri" />

# DBS-701: Database Internals, Formal Verification & Flagship Rust DBMS

| Priority | Credits | Target Hours | External Judge |
| :--- | :---: | :---: | :--- |
| `P0-#4` | `16` | `200h` | `>= 5` Merged Tier-1 DB OSS PRs + TLA+ TLC 0-Error Log + 100k-Seed DST |

---

## I. Scope, Technical Nuance & Engineering Discipline

1. **Storage & Concurrency Physics:** Building a production-grade database engine requires mastering the RUM Conjecture (Read/Update/Memory trade-offs), slotted-page binary layouts, Lehman-Yao B-Link concurrency, LSM leveled vs. size-tiered compaction stalls under Zipfian skew, and ARIES/WAL recovery under torn pages and Linux `fsyncgate` EIO faults.
2. **Formal Specification Before Systems Code:** Concurrency and consensus protocols fail on 1-in-10,000,000 interleavings. Every distributed or isolation state machine is first model-checked exhaustively in **TLA+ / PlusCal** (*Practical TLA+*), implemented with hardware-accurate ARM64 `Acquire`/`Release` atomics (*Rust Atomics and Locks*, zero false sharing), and tortured under a **100,000-seed Deterministic Simulation Testing (DST)** harness.
3. **Scope Discipline (Ship v0.1 First):** An embedded, crash-safe, formally verified Rust LSM+MVCC/SSI engine shipped publicly with honest YCSB benchmarks beats an unfinished distributed SQL prototype.

---

## II. Five-Stage Curriculum Map

| Stage | Directory / Artifact | Purpose |
| :--- | :--- | :--- |
| **1. Readings** | [`01_readings/digests/00_COMPENDIUM_INDEX.md`](01_readings/digests/00_COMPENDIUM_INDEX.md) · [`01_readings/DBMS_CANON_PAPERS_AND_COURSES.md`](01_readings/DBMS_CANON_PAPERS_AND_COURSES.md) | **4/4 (100%)** transformative digests (Petrov *Database Internals*, *DuckDB in Action*, Mara Bos *Rust Atomics & Locks*, Hillel Wayne *Practical TLA+*) + CMU 15-445/15-721 |
| **2. Lectures** | [`02_lectures/`](02_lectures/) | 1-page subsystem RFCs, binary page diagrams, and formal TLA+ invariants |
| **3. Recitations** | [`03_recitations/INTERNALS_AND_PAPER_DRILLS.md`](03_recitations/INTERNALS_AND_PAPER_DRILLS.md) | Closed-book ARIES traces, isolation anomaly proofs (`G0-G2`), and RUM derivations |
| **4. Assignments** | [`04_assignments/FLAGSHIP_DBMS_AND_OSS_CAPSTONES.md`](04_assignments/FLAGSHIP_DBMS_AND_OSS_CAPSTONES.md) | 6-phase Flagship Rust DBMS build + Tier-1 upstream DB OSS PR ladder |
| **5. Exams** | [`05_exams/JEPSEN_AND_BENCHMARK_AUDIT.md`](05_exams/JEPSEN_AND_BENCHMARK_AUDIT.md) | 5-Gate Audit: 100k DST, Elle SSI, TLA+ TLC, Miri/Loom, and DuckDB/RocksDB bake-off |

---

## III. Phased Release & Upstream OSS Plan

| Release | Window | Engine Scope (External Repository) | Parallel Upstream DB OSS Target |
| :--- | :---: | :--- | :--- |
| **v0.1 Core** | **Days 1-90** | Crash-safe Rust LSM-Tree + MVCC/SSI KV Engine + **TLA+ TLC Gate** + cache-aligned atomics + **100,000-seed DST Chaos Harness** + YCSB benchmarks vs. SQLite/RocksDB | Land **3-5 merged PRs** in `Apache DataFusion`, `DuckDB`, `Limbo`, or `PostgreSQL` (tests, fuzzers, bug fixes) |
| **v0.2 Expansion** | **Days 91+** | **Vectorized Columnar SQL Engine** (`2,048`-value chunks benchmarked against *DuckDB*) + Selinger `O(3^n)` DP Optimizer + TLA+-verified Raft consensus | Land **1+ flagship performance/feature PR** with reproducible Criterion/Google Benchmark proof |

---

## IV. Graduation & External Verification

- **External Proof Requirement ([`ledger/external_proofs.json`](../ledger/external_proofs.json)):** `>= 5` merged upstream PR URLs in Tier-1 DB repos + TLA+ TLC 0-error verification log + 100k-seed DST survival log + public v0.1 Show HN / technical release.
- **Advanced Depth Extensions:** [`00_ADVANCED_CHALLENGES_AND_NUANCE_BANK.md`](../00_ADVANCED_CHALLENGES_AND_NUANCE_BANK.md#2-dbs-701-database-internals--flagship-rust-dbms) (`fsyncgate` EIO Recovery, Zipfian L0 Write-Stall Forensics & SIREAD Predicate-Lock Phantom SSI).
