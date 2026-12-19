# Transformative Digest: Database Internals A Deep-Dive into How Distributed Data Systems Work (Alex Petrov)

- **Canonical Work:** *Database Internals: A Deep-Dive into How Distributed Data Systems Work*: Alex Petrov
- **Track / Course:** `DBS-701`
- **Curricular Role:** Primary engineering blueprint for storage engines (B+Trees, LSM-Trees, Slotted Pages, WAL) & distributed consensus
- **Format & Scope:** `PDF` · `371 pages` (raw file locally gitignored; never tracked)
- **Public Distribution Notice:** 100% original transformative synthesis & trade-off analysis: zero verbatim excerpts, exercises, or publisher copy.

---

## I. Problem Space (What Breaks Without This)

1. Using PostgreSQL or RocksDB as a black box leaves engineers unable to write a real storage engine, diagnose write/space amplification, design crash-safe page layouts, or reason rigorously about distributed consensus and anti-entropy.

---

## II. Solution Space (Core Mental Models, Mechanisms & Invariants)

1. **Part I: Storage Engine Mechanics:** Master on-disk binary page layouts (slotted pages, overflow pages), B-Tree split/merge + latch crabbing, LSM-Tree MemTables/SSTables/Bloom filters/compaction strategies (Size-Tiered vs. Leveled), and ARIES-style Write-Ahead Logging (WAL).
2. **Part II: Distributed Systems Internals:** Master failure detectors (Phi Accrual), leader election (Bully/Raft), atomic commitment (2PC/3PC), consensus (Paxos, Raft, Zab), and anti-entropy (Merkle trees, gossip, hinted handoff).

---

## III. End-to-End Trade-Off Matrix (Pros, Cons, Failure Modes & Alternatives)

| Dimension / Mechanism | Pros (Where It Shines) | Cons & Blind Spots (Where It Fails) | Alternatives / Complements |
| :--- | :--- | :--- | :--- |
| **Size-Tiered (STCS) vs. Leveled Compaction (LCS) in LSM-Trees** | STCS maximizes write throughput with lower write amplification; LCS bounds read and space amplification cleanly. | STCS suffers severe space amplification (up to 50% disk overhead) and slower point reads; LCS incurs higher background compaction I/O. | Choose LCS for read/space-sensitive OLTP (RocksDB default) and STCS/Time-Window for append-heavy time-series logs. |
| **Latch Crabbing (B-Tree) vs. B-Link Trees** | Latch crabbing is conceptually simple and preserves strict B-Tree invariants. | Holding parent write-latches during splits serializes concurrent traversals at the root. | B-Link trees (Lehman-Yao, used by PostgreSQL) add high-keys and sibling right-pointers to eliminate parent latch holding. |

---

## IV. Non-Verbatim Thematic Mastery Map

*(Pretest-First: Before starting each unit, write 2 falsifiable questions it must answer. Check off only after closed-book Feynman recall.)*

- [ ] **Unit 01 , ** On-Disk Binary Formats, Slotted Pages & Buffer Pool Management
- [ ] **Unit 02 , ** B-Trees & B+Trees: Splits, Merges, Latch Crabbing & B-Link Optimization
- [ ] **Unit 03 , ** LSM-Trees: MemTables, SSTables, Compaction & RUM Conjecture Trade-Offs
- [ ] **Unit 04 , ** Write-Ahead Logging (WAL), Steal/Force Policies & ARIES Crash Recovery
- [ ] **Unit 05 , ** Distributed Failure Detection, Gossip & Anti-Entropy (Merkle Trees)
- [ ] **Unit 06 , ** Atomic Broadcast, Paxos, Raft & Distributed Transactions (2PC/Percolator)

---

## V. Adversarial Oral Defense & FSRS Active-Recall Cards

<!-- Q: State the RUM Conjecture in storage-engine design and its implication for B-Trees vs. LSM-Trees. -->
<!-- A: You can optimize at most two of Read Overhead, Update (Write) Overhead, and Memory/Space Overhead. B-Trees optimize Read + Space at the cost of random Write overhead; LSM-Trees optimize Write + Space (or Read with Leveled compaction) at the cost of Read/Compaction overhead. -->

<!-- Q: Why does PostgreSQL use Lehman-Yao B-Link Trees instead of textbook B+Tree latch crabbing? -->
<!-- A: B-Link trees store a `high-key` and a right-sibling pointer on every page, allowing concurrent readers and writers to release parent latches immediately and 'move right' if a split occurred concurrently, dramatically scaling multi-core concurrency. -->

---

## VI. Personal Feynman Synthesis & Field Notes
*(Add your own closed-book invariants, production benchmarks, or extra `<!-- Q: ... --><!-- A: ... -->` cards below, then run `make sync`.)*
