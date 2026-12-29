# Reading Guide: Designing Data-Intensive Applications The Big Ideas Behind Reliable, Scalable, and Maintainable Systems (Martin Kleppmann, Chris Riccomini)

- **Work:** *Designing Data-Intensive Applications (DDIA)*: Martin Kleppmann
- **Track / Course:** `DBS-701 / SYS-601`
- **Why it is on the list:** The canonical bible of storage engines, replication, consensus & stream processing
- **Format & Scope:** `PDF` · `673 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Distributed data systems fail in partial, non-deterministic ways: network partitions, unbounded GC pauses, clock skew, split-brain leaders, and subtle isolation anomalies (write skew, phantom reads, lost updates).

---

## 2. Main ideas

1. **Storage Engine Physics:** Compare LSM-Trees + SSTables (write-optimized, sequential I/O, compaction trade-offs) against B-Trees (read-optimized, in-place page updates, WAL).
2. **Replication & Partitioning:** Master leader-based, multi-leader, and leaderless (Dynamo/quorum) replication, plus key-range vs. hash partitioning and rebalancing.
3. **Transactions & Consensus:** Distinguish Read Committed, Snapshot Isolation (MVCC), and Serializability (2PL, SSI); ground distributed agreement in Linearizability, Total Order Broadcast, and Raft/Paxos.
4. **Derived Data & Event Logs:** Unify batch and stream processing via immutable append-only logs and deterministic state machines.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **LSM-Trees vs. B-Trees** | LSM excels at write-heavy workloads and compression; B-Trees offer predictable read latency and native single-location row locks. | LSM suffers write/read amplification and compaction tail-latency spikes; B-Trees suffer random write I/O and page fragmentation. | Hybrid engines or workload-matched choice (RocksDB/LSM vs. PostgreSQL/InnoDB B-Tree). |
| **Snapshot Isolation (MVCC) vs. Strict Serializability** | Readers never block writers; high OLTP concurrency. | Vulnerable to Write Skew anomalies across disjoint rows. | Serializable Snapshot Isolation (SSI) or explicit SELECT FOR UPDATE. |
| **Leaderless Quorums (W+R>N)** | High write availability across multi-DC partitions. | Sloppy quorums, concurrent conflict resolution, and read-repair/anti-entropy complexity. | Raft/Paxos-backed consensus groups (Spanner, CockroachDB, TiKV). |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Reliability, Scalability & Maintainability Foundations
- [ ] **02.** Storage Engines: B-Trees, LSM-Trees, SSTables & Columnar Compression
- [ ] **03.** Encoding & Schema Evolution (Protobuf, Avro, Thrift)
- [ ] **04.** Replication: Single-Leader, Multi-Leader & Leaderless Quorums
- [ ] **05.** Partitioning, Secondary Indexes & Request Routing
- [ ] **06.** Transactions & Isolation Levels (MVCC, 2PL, SSI, Write Skew)
- [ ] **07.** Distributed Failure Modes: Unreliable Networks, Clocks & Fencing Tokens
- [ ] **08.** Linearizability, Total Order Broadcast & Consensus (Raft/Paxos)
- [ ] **09.** Batch & Stream Processing, Event Sourcing & Derived Data

---

## 5. Recall questions

<!-- Q: Why does Snapshot Isolation (MVCC) still allow Write Skew, and how do you prevent it? -->
<!-- A: Under Snapshot Isolation, two concurrent transactions read an overlapping snapshot, check a shared invariant, and update *disjoint* rows, so write-write conflict detection never triggers. Prevent it with Serializable Snapshot Isolation (SSI), explicit row locking (SELECT FOR UPDATE), or materializing conflicts onto a single lock row. -->

<!-- Q: Why are physical wall-clock timestamps (LWW) dangerous for ordering distributed writes? -->
<!-- A: NTP clocks drift and jump backward/forward, so a later write on a lagging node can receive a lower timestamp and be silently dropped by Last-Write-Wins. Use logical clocks (Lamport/Vector/HLC) or bounded-uncertainty clocks (TrueTime). -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
