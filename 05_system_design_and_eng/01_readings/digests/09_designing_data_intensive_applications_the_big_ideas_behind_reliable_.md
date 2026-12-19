# Transformative Digest: Designing Data-Intensive Applications The Big Ideas Behind Reliable, Scalable, and Maintainable Systems (Martin Kleppmann, Chris Riccomini)

- **Canonical Work:** *Designing Data-Intensive Applications (DDIA)*: Martin Kleppmann
- **Track / Course:** `DBS-701 / SYS-601`
- **Curricular Role:** The canonical bible of storage engines, replication, consensus & stream processing
- **Format & Scope:** `PDF` · `673 pages` (raw file locally gitignored; never tracked)
- **Public Distribution Notice:** 100% original transformative synthesis & trade-off analysis: zero verbatim excerpts, exercises, or publisher copy.

---

## I. Problem Space (What Breaks Without This)

1. Distributed data systems fail in partial, non-deterministic ways: network partitions, unbounded GC pauses, clock skew, split-brain leaders, and subtle isolation anomalies (write skew, phantom reads, lost updates).

---

## II. Solution Space (Core Mental Models, Mechanisms & Invariants)

1. **Storage Engine Physics:** Compare LSM-Trees + SSTables (write-optimized, sequential I/O, compaction trade-offs) against B-Trees (read-optimized, in-place page updates, WAL).
2. **Replication & Partitioning:** Master leader-based, multi-leader, and leaderless (Dynamo/quorum) replication, plus key-range vs. hash partitioning and rebalancing.
3. **Transactions & Consensus:** Distinguish Read Committed, Snapshot Isolation (MVCC), and Serializability (2PL, SSI); ground distributed agreement in Linearizability, Total Order Broadcast, and Raft/Paxos.
4. **Derived Data & Event Logs:** Unify batch and stream processing via immutable append-only logs and deterministic state machines.

---

## III. End-to-End Trade-Off Matrix (Pros, Cons, Failure Modes & Alternatives)

| Dimension / Mechanism | Pros (Where It Shines) | Cons & Blind Spots (Where It Fails) | Alternatives / Complements |
| :--- | :--- | :--- | :--- |
| **LSM-Trees vs. B-Trees** | LSM excels at write-heavy workloads and compression; B-Trees offer predictable read latency and native single-location row locks. | LSM suffers write/read amplification and compaction tail-latency spikes; B-Trees suffer random write I/O and page fragmentation. | Hybrid engines or workload-matched choice (RocksDB/LSM vs. PostgreSQL/InnoDB B-Tree). |
| **Snapshot Isolation (MVCC) vs. Strict Serializability** | Readers never block writers; high OLTP concurrency. | Vulnerable to Write Skew anomalies across disjoint rows. | Serializable Snapshot Isolation (SSI) or explicit SELECT FOR UPDATE. |
| **Leaderless Quorums (W+R>N)** | High write availability across multi-DC partitions. | Sloppy quorums, concurrent conflict resolution, and read-repair/anti-entropy complexity. | Raft/Paxos-backed consensus groups (Spanner, CockroachDB, TiKV). |

---

## IV. Non-Verbatim Thematic Mastery Map

*(Pretest-First: Before starting each unit, write 2 falsifiable questions it must answer. Check off only after closed-book Feynman recall.)*

- [ ] **Unit 01 , ** Reliability, Scalability & Maintainability Foundations
- [ ] **Unit 02 , ** Storage Engines: B-Trees, LSM-Trees, SSTables & Columnar Compression
- [ ] **Unit 03 , ** Encoding & Schema Evolution (Protobuf, Avro, Thrift)
- [ ] **Unit 04 , ** Replication: Single-Leader, Multi-Leader & Leaderless Quorums
- [ ] **Unit 05 , ** Partitioning, Secondary Indexes & Request Routing
- [ ] **Unit 06 , ** Transactions & Isolation Levels (MVCC, 2PL, SSI, Write Skew)
- [ ] **Unit 07 , ** Distributed Failure Modes: Unreliable Networks, Clocks & Fencing Tokens
- [ ] **Unit 08 , ** Linearizability, Total Order Broadcast & Consensus (Raft/Paxos)
- [ ] **Unit 09 , ** Batch & Stream Processing, Event Sourcing & Derived Data

---

## V. Adversarial Oral Defense & FSRS Active-Recall Cards

<!-- Q: Why does Snapshot Isolation (MVCC) still allow Write Skew, and how do you prevent it? -->
<!-- A: Under Snapshot Isolation, two concurrent transactions read an overlapping snapshot, check a shared invariant, and update *disjoint* rows, so write-write conflict detection never triggers. Prevent it with Serializable Snapshot Isolation (SSI), explicit row locking (SELECT FOR UPDATE), or materializing conflicts onto a single lock row. -->

<!-- Q: Why are physical wall-clock timestamps (LWW) dangerous for ordering distributed writes? -->
<!-- A: NTP clocks drift and jump backward/forward, so a later write on a lagging node can receive a lower timestamp and be silently dropped by Last-Write-Wins. Use logical clocks (Lamport/Vector/HLC) or bounded-uncertainty clocks (TrueTime). -->

---

## VI. Personal Feynman Synthesis & Field Notes
*(Add your own closed-book invariants, production benchmarks, or extra `<!-- Q: ... --><!-- A: ... -->` cards below, then run `make sync`.)*
