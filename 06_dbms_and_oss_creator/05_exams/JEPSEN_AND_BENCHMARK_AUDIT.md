<img src="../../assets/sigils/accademia_ferri.jpg" align="right" width="92" alt="Collegium Databasorum" />

# 🧨 DBMS Final Exam — Jepsen/DST Chaos Audit & Benchmark Defense

You "graduate" the Flagship DBMS milestone **only** when your engine passes all 4 adversarial gates:

## Gate 1: Crash-Safety & Torn-Write Survival (DST)
- Inject **100,000 simulated power losses**, partial page writes, reordered `fsync`s, and corrupted WAL tails across randomized workloads.
- **Pass Condition:** `0` silent data corruptions, `0` lost committed transactions, `100%` deterministic replay from failing seed.

## Gate 2: Isolation Correctness (Elle / Jepsen History Checker)
- Run concurrent multi-client banking & list-append workloads under SSI.
- **Pass Condition:** `0` dirty reads (G1a/b/c), `0` lost updates (P4), `0` write-skew anomalies (G2-item).

## Gate 3: Reproducible Performance Defense
- Publish YCSB (Workloads A, B, C, F) and TPC-H (Q1, Q3, Q6) numbers with `p50 / p95 / p99 / p99.9` latencies and RSS memory footprint alongside SQLite/RocksDB/DuckDB baselines.

## Gate 4: Public Staff-Level Architecture Defense
- Publish v0.1 + technical writeup on Hacker News / Lobste.rs and answer every hostile/skeptical comment with data, trade-off honesty, and benchmarks.

## Gate 5: Formal Verification & Hardware-Concurrency Exam (*Practical TLA+* + *Rust Atomics & Locks*)
- **TLA+ TLC Model-Check Gate:** Author and verify a PlusCal/TLA+ specification of your Raft/MVCC state machine across 3 nodes + crash/drop/reorder faults with **0 safety invariant violations** and **liveness verified under fairness**.
- **Lock-Free Atomic & Miri/Loom Audit:** Verify buffer-pool/memtable atomic primitives (`Acquire`/`Release`, `#[repr(align(64))]` zero false sharing) under **Loom / Miri** with `0` undefined behavior or weak-memory ARM64 races.
- **DuckDB Vectorized Bake-Off (v0.2):** Benchmark your `2,048`-value columnar execution pipeline head-to-head against DuckDB on TPC-H Q1/Q6 and publish an honest breakdown of where you win and where DuckDB beats you.
