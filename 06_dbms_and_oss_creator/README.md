<img src="../assets/sigils/collegium_iron_log.svg" align="right" width="68" alt="Collegium Databasorum" />

# 🗄️ Track 6 (P0-c): Database Internals, Tier-1 OSS & Flagship DBMS Creator

> **Mission:** Become an undeniable systems & database engineer by (1) landing serious merged PRs in tier-1 open-source databases and (2) building & launching your own **cutting-edge, research-backed DBMS** as a high-starred flagship GitHub repository.
> **Repo Rule:** Keep all external DBMS/OSS codebases in their own Git repositories (registered in `20_VENTURES_AND_GITHUB/portfolio_registry.yaml`). This folder holds your **curriculum, RFCs, paper digests, benchmark logs, OSS PR tracker, and launch playbooks**.

---

## 5-Stage Mastery Architecture

| Stage | Folder | Purpose |
| :--- | :--- | :--- |
| **1. Readings** | [`01_readings/DBMS_CANON_PAPERS_AND_COURSES.md`](01_readings/DBMS_CANON_PAPERS_AND_COURSES.md) | CMU 15-445/15-721, *Database Internals*, ARIES, LSM, MVCC/SSI, Vectorized Execution, DST |
| **2. Lectures** | [`02_lectures/`](02_lectures/) | 1-page Feynman RFCs & Mermaid architecture diagrams per subsystem |
| **3. Recitations** | [`03_recitations/INTERNALS_AND_PAPER_DRILLS.md`](03_recitations/INTERNALS_AND_PAPER_DRILLS.md) | Closed-book invariant drills, anomaly proofs (G0–G2), recovery traces |
| **4. Assignments** | [`04_assignments/FLAGSHIP_DBMS_AND_OSS_CAPSTONES.md`](04_assignments/FLAGSHIP_DBMS_AND_OSS_CAPSTONES.md) | 6-phase Flagship DBMS build + Tier-1 DB OSS PR ladder + GitHub Creator Launch |
| **5. Exams** | [`05_exams/JEPSEN_AND_BENCHMARK_AUDIT.md`](05_exams/JEPSEN_AND_BENCHMARK_AUDIT.md) | Deterministic Simulation Testing (DST) survival + YCSB/TPC-H benchmark defense |

---

## Ruthless v0.1 vs. v0.2 Scope Discipline (Anti-Scope-Creep Rule)
> **Rule:** Never attempt SQL + Raft + Vectorized Execution before launching a bulletproof core. **Small, zero-corruption, and publicly launched beats grand and half-finished.**

| Release | Window | Scope (Shippable Star-Magnet) | Parallel Tier-1 OSS Target | Public Proof-of-Work |
| :--- | :---: | :--- | :--- | :--- |
| **v0.1 Core (Ship First!)** | **Season I–II (Days 1–90)** | **Embedded Crash-Safe LSM-Tree + MVCC/SSI KV Engine** (Rust) + **100,000-seed DST Chaos Harness** + Live Compaction Visualizer + YCSB Benchmarks vs SQLite/RocksDB | Build upstream repo (`DataFusion` / `Limbo` / `DuckDB` / `Postgres`); land **3–5 real PRs** (SQLLogicTests, fuzzers, bug fixes) | **Show HN / r/rust / r/Database v0.1 Launch** + Devlog *"100k Simulated Crashes in 4 Seconds"* |
| **v0.2 Expansion (Post-AWS)** | **Season III (Days 91+)** | **Vectorized Columnar SQL Engine** (`1024`-tuple batches) + Selinger $O(3^n)$ DP Optimizer + Raft Consensus Layer | Land **1+ Flagship Perf/Feature PR** with Criterion/Google Benchmark proof | v0.2 Release + `1,000★` Sovereign Creator Push + Conference/Meetup Talk |
