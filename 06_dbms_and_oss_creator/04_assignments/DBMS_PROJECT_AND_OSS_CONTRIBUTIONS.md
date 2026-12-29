# DBMS project Capstones, Open-Source Ladder & GitHub Star Playbook

## Part A: Your DBMS project (The Star Project)
Build in **Rust** or **C++20** (recommended: **Rust**: massive GitHub star velocity, fearless concurrency, zero UB in fuzzing, aligns with Apache DataFusion / Turso-Limbo / TiKV / RisingWave).

### Differentiator ("Why Engineers Will Star It")
Don't build a toy KV store. Build a **Research-Backed Embedded/Distributed HTAP Engine** with **3 distinguishing features**:
1. **Deterministic Simulation Testing (DST) from Day 1**: Every PR runs 10,000 simulated crash/power-loss/packet-drop seeds in CI.
2. **Hybrid Storage + Vectorized SQL**: Fast LSM/B+Tree transactional writes (MVCC + SSI) paired with columnar vectorized scans.
3. **Live Interactive Visual Inspector / Benchmark Harness**: A terminal/web visualizer showing live LSM compaction, MVCC version chains, and p99 latency vs SQLite/RocksDB.

### 6 Build Milestones
- **M1:** Append-only WAL + CRC32C checksums + Crash-safe MemTable & SSTable flush + Bloom filters.
- **M2:** Leveled Compaction + Prefix Compression + Reproducible YCSB Benchmark Suite.
- **M3:** MVCC + Serializable Snapshot Isolation (SSI) + Conflict-Graph Tests.
- **M4:** SQL Parser + Logical/Physical Planner + Predicate Pushdown + Vectorized Filter/Hash-Join/Aggregation.
- **M5:** Deterministic Simulation Harness (simulated filesystem, torn writes, `fsync` drop, seeded clock).
- **M6:** Raft Consensus Layer (optional v2) + Public v0.1 Release + Show HN / r/rust / r/Database launch.

---

## Part B: established Open-Source Database Contribution Ladder (optional stretch)

The course is passed with the engine and its recorded defences. Upstream work is not part of the pass bar, because a merge depends on someone else. It is kept here as stretch work.

Pick **1 primary upstream repo** and **1 secondary repo** (register in `20_VENTURES_AND_GITHUB/portfolio_registry.yaml`):
- **Rust ecosystem:** `apache/datafusion`, `tursodatabase/limbo` (SQLite in Rust), `tikv/tikv`, `risingwavelabs/risingwave`
- **C++ / C ecosystem:** `duckdb/duckdb`, `postgres/postgres`, `ClickHouse/ClickHouse`

### The 4-Step PR Progression (Never spam trivial typo PRs)
1. **Week 1–2 (Scout & Build):** Compile from source, run full test suite, read recent merged PRs from core maintainers to learn code style & review expectations.
2. **Week 3–5 (Test & Fuzz PRs):** Add missing SQL logic tests (SQLLogicTest), edge-case unit tests, or property-based fuzzers that expose real panics/wrong results.
3. **Week 6–10 (Bug-Fix PRs):** Claim real `bug` / `good-first-issue` / `wrong-result` tickets; submit minimal reproducer + root-cause explanation + regression test.
4. **Week 11–16 (Feature / Perf PR):** Implement a real optimizer rule, execution kernel speedup (with Criterion/Google Benchmark before/after), or storage improvement.

### OSS PR Tracker

| # | Upstream Repo | Issue / PR URL | Category | Impact Summary | Status |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | `TBD` | - | `Fuzz / Test` | - | `PLANNED` |
| 2 | `TBD` | - | `Bug Fix` | - | `PLANNED` |
| 3 | `TBD` | - | `Perf / Feature` | - | `PLANNED` |

---

## Part C: GitHub Creator Distribution Checklist (Per Major Release)
- [ ] **Hero README:** 1-sentence value prop, 30-second quickstart, architecture SVG/Mermaid diagram, reproducible benchmark chart.
- [ ] **Technical Deep-Dive Post:** Write a 1,500-word zero-fluff post explaining *one hard bug DST caught* or *one 5× optimization* (publish on personal blog + cross-post to Hacker News, Lobste.rs, r/Database, r/rust, LinkedIn).
- [ ] **Companion Repositories:** Keep 2–3 high-utility smaller repos linked in your GitHub Profile README (e.g., *Visual System Design Chaos Labs*, *Algorithmic Invariant Proofs*, *Institutional Excel Models*).
