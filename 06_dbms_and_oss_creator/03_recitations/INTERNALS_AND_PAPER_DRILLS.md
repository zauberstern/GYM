# ⚡ DBMS Internals — Closed-Book Recitation Drills

Answer from a blank page every **Wednesday / Saturday** before coding. Log misses into Anki (`dbms::storage`, `dbms::mvcc`, `dbms::recovery`, `dbms::execution`).

## Drill Bank (Sample Prompts)
1. **ARIES Recovery:** Trace Analysis, Redo, and Undo phases after a crash mid-checkpoint when a dirty page was flushed *before* commit (Steal) and a committed page was *not* flushed (No-Force). Why are CLRs redo-only?
2. **Isolation Anomalies:** Construct a concrete 2-transaction SQL schedule demonstrating **Write Skew (G2-item)** under Snapshot Isolation that passes `REPEATABLE READ` in Postgres but fails under `SERIALIZABLE` (SSI).
3. **LSM vs. B+Tree:** Quantify Read Amplification, Write Amplification, and Space Amplification for Leveled vs. Tiered compaction. When does a Bloom filter fail to help?
4. **Vectorized Execution:** Why does the classic Volcano iterator (`next()` returning 1 tuple) stall modern superscalar CPUs? Show how batching `1024–2048` values fixes branch misprediction and instruction-cache misses.
5. **Deterministic Simulation Testing (DST):** Why is wall-clock time (`std::time::Instant`) forbidden inside a DST-testable storage/consensus engine? How do you deterministically simulate `fsync` lies and partial sector writes?
