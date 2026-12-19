<img src="../../assets/sigils/accademia_ferri.jpg" align="right" width="84" alt="Accademia Ferri" />

# `DBS-701` — Flagship DBMS `v0.1` Architecture Spec & DST Trait Blueprint

> **Anti-Bike-Shedding Rule:** Do not spend 2 weeks debating syntax. Lock these 3 Rust traits on Day 1 so your **v0.1 Embedded Crash-Safe LSM + MVCC/SSI KV Engine** is deterministically testable from commit `#1`.

## 1. Binary WAL Record Frame (Torn-Write Safe)
```text
+------------+------------+------------+-----------+-----------+
| crc32c (4B)| lsn (8B)   | key_len(4B)| val_len(4)| key | val |
+------------+------------+------------+-----------+-----------+
```
On recovery, scan sequentially; stop cleanly at the first frame whose `crc32c` fails (truncated/torn tail write) without losing any prior `fsync`-confirmed transaction.

## 2. Deterministic Simulation Storage Trait (`SimulatedFS`)
Every file I/O, clock read, and PRNG call MUST pass through injected traits (zero `std::time::SystemTime` or unseeded `HashMap` inside core engine!):
- `trait Clock { fn now_ms(&self) -> u64; }`
- `trait FileSystem { fn write_at(&mut self, fd: Fd, off: u64, buf: &[u8]) -> Result<()>; fn sync(&mut self, fd: Fd) -> Result<()>; }`
- In DST mode, `SimulatedFS` buffers unsynced writes and randomly drops/reorders them or injects torn 4KB page writes on simulated `crash(seed)`.

---

## Core DBMS Internals Invariants (Mnemonic Medium — Auto-Harvested to FSRS)

<!-- Q: Why is physiological WAL logging alone insufficient to recover from a torn 8KB page write after a power failure? -->
<!-- A: Physiological log records assume the base page is intact; if only 4KB of an 8KB page hit disk, applying a delta corrupts the page. Fix via Full-Page Writes (PostgreSQL) after checkpoints or a Doublewrite Buffer (InnoDB). -->

<!-- Q: How does Cahill's Serializable Snapshot Isolation (SSI) prevent Write Skew (G2-item) without 2PL read locks? -->
<!-- A: It tracks rw-antidependency edges (SIREAD locks) and aborts a transaction whenever two consecutive rw-edges form a dangerous structure (T1 -rw-> T2 -rw-> T3) where T3 commits first. -->

<!-- Q: Why does WiscKey's key-value separation slash SSD write amplification in LSM-Trees, and what trade-off does it introduce? -->
<!-- A: Compaction only rewrites small sorted keys + value-log pointers instead of rewriting large values repeatedly; the trade-off is random I/O during range scans (mitigated by SSD parallel prefetching) and separate value-log garbage collection. -->

<!-- Q: Why does a single unseeded HashMap iteration or SystemTime::now() break Deterministic Simulation Testing (DST)? -->
<!-- A: Non-deterministic iteration order or wall-clock drift breaks bit-for-bit replay from a 64-bit seed, turning a 1-in-a-million crash bug back into an unreproducible Heisenbug. -->

<!-- Q: In 2026-2030 systems engineering, how do Formal Verification (TLA+ / Kani / Miri) and Deterministic Simulation Testing (DST) complement each other? -->
<!-- A: TLA+ / Kani mathematically model-check small state spaces to prove protocol invariants (no design-level split-brain or UB), while DST explores huge realistic execution traces with injected disk/network faults to catch implementation-level Heisenbugs. -->

<!-- Q: Why do low-latency quant systems pad lock-free queue head/tail atomics with alignas(64) and use acquire-release ordering instead of seq_cst? -->
<!-- A: 64-byte alignment prevents false sharing (cache-line bouncing between producer/consumer CPU cores), and acquire-release guarantees visibility of prior writes without the full hardware memory-fence stall of seq_cst. -->
