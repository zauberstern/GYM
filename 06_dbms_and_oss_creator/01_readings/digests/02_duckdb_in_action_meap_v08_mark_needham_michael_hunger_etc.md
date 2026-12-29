# Reading Guide: DuckDB in Action (MEAP V08) (Mark Needham, Michael Hunger etc.)

- **Work:** *DuckDB in Action*: Mark Needham, Michael Hunger & Michael Simons
- **Track / Course:** `DBS-701`
- **Why it is on the list:** Modern in-process vectorized columnar OLAP engine architecture & single-node analytical supremacy
- **Format & Scope:** `PDF` · `398 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Data teams spin up expensive, high-latency distributed Spark/Snowflake clusters for 10GB–500GB analytical datasets that a single modern NVMe/multi-core machine can process 10–100× faster in-process.

---

## 2. Main ideas

1. **Vectorized Columnar Execution + Morsel-Driven Parallelism:** Understand why DuckDB processes cache-resident data chunks (vectors of ~2,048 values) across columnar Parquet/Arrow buffers with SIMD-friendly tight loops and zero network serialization.
2. **Embedded Lakehouse Ergonomics:** Query Parquet/CSV/JSON/Iceberg directly via SQL, integrate zero-copy with Apache Arrow/Polars/Python, and benchmark your custom `DBS-701` storage/execution engine against DuckDB's vectorized pipeline.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **In-Process Vectorized OLAP (DuckDB) vs. Distributed Cluster (Spark)** | Zero cluster ops, millisecond startup, zero network shuffle, and blistering single-node throughput on datasets up to hundreds of GBs. | Bounded by single-node RAM/NVMe (even with out-of-core spilling) and single-writer concurrency semantics (not designed for high-concurrency multi-writer OLTP). | Use DuckDB for local/CI/edge/single-node OLAP; ClickHouse/Snowflake/Spark only when data genuinely exceeds single-machine scale or demands multi-tenant concurrency. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Columnar Storage, Compression & Vectorized Execution Engines
- [ ] **02.** Morsel-Driven Parallelism & Out-of-Core Spill-to-Disk Mechanics
- [ ] **03.** Zero-Copy Interop: Apache Arrow, Parquet Pushdown & Python/Rust Integration
- [ ] **04.** Analytical SQL Mastery: Window Functions, ASOF Joins & Nested Types
- [ ] **05.** Benchmarking OLAP Engines: DuckDB vs. Row-Oriented OLTP Stores

---

## 5. Recall questions

<!-- Q: Why is vectorized execution (~2,048-value column chunks) orders of magnitude faster for OLAP than classic Volcano tuple-at-a-time execution? -->
<!-- A: Volcano incurs virtual function-call overhead and branch mispredictions on every single row; vectorized execution amortizes dispatch over 2,048 contiguous column values, maximizing L1/L2 CPU cache locality and enabling compiler auto-vectorization (SIMD). -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
