# Reading Guide: Database Internals A Deep-Dive into How Distributed Data Systems Work (Alex Petrov)

- **Work:** *Database Internals: A Deep-Dive into How Distributed Data Systems Work*: Alex Petrov
- **Track / Course:** `DBS-701`
- **Why it is on the list:** Primary engineering blueprint for storage engines (B+Trees, LSM-Trees, Slotted Pages, WAL) & distributed consensus
- **Format & Scope:** `PDF` · `371 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Using PostgreSQL or RocksDB as a black box leaves engineers unable to write a real storage engine, diagnose write/space amplification, design crash-safe page layouts, or reason rigorously about distributed consensus and anti-entropy.

---

## 2. Main ideas

1. **Part I: Storage Engine Mechanics:** Master on-disk binary page layouts (slotted pages, overflow pages), B-Tree split/merge + latch crabbing, LSM-Tree MemTables/SSTables/Bloom filters/compaction strategies (Size-Tiered vs. Leveled), and ARIES-style Write-Ahead Logging (WAL).
2. **Part II: Distributed Systems Internals:** Master failure detectors (Phi Accrual), leader election (Bully/Raft), atomic commitment (2PC/3PC), consensus (Paxos, Raft, Zab), and anti-entropy (Merkle trees, gossip, hinted handoff).

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Size-Tiered (STCS) vs. Leveled Compaction (LCS) in LSM-Trees** | STCS maximizes write throughput with lower write amplification; LCS bounds read and space amplification cleanly. | STCS suffers severe space amplification (up to 50% disk overhead) and slower point reads; LCS incurs higher background compaction I/O. | Choose LCS for read/space-sensitive OLTP (RocksDB default) and STCS/Time-Window for append-heavy time-series logs. |
| **Latch Crabbing (B-Tree) vs. B-Link Trees** | Latch crabbing is conceptually simple and preserves strict B-Tree invariants. | Holding parent write-latches during splits serializes concurrent traversals at the root. | B-Link trees (Lehman-Yao, used by PostgreSQL) add high-keys and sibling right-pointers to eliminate parent latch holding. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** On-Disk Binary Formats, Slotted Pages & Buffer Pool Management
- [ ] **02.** B-Trees & B+Trees: Splits, Merges, Latch Crabbing & B-Link Optimization
- [ ] **03.** LSM-Trees: MemTables, SSTables, Compaction & RUM Conjecture Trade-Offs
- [ ] **04.** Write-Ahead Logging (WAL), Steal/Force Policies & ARIES Crash Recovery
- [ ] **05.** Distributed Failure Detection, Gossip & Anti-Entropy (Merkle Trees)
- [ ] **06.** Atomic Broadcast, Paxos, Raft & Distributed Transactions (2PC/Percolator)

---

## 5. Recall questions

<!-- Q: State the RUM Conjecture in storage-engine design and its implication for B-Trees vs. LSM-Trees. -->
<!-- A: You can optimize at most two of Read Overhead, Update (Write) Overhead, and Memory/Space Overhead. B-Trees optimize Read + Space at the cost of random Write overhead; LSM-Trees optimize Write + Space (or Read with Leveled compaction) at the cost of Read/Compaction overhead. -->

<!-- Q: Why does PostgreSQL use Lehman-Yao B-Link Trees instead of textbook B+Tree latch crabbing? -->
<!-- A: B-Link trees store a `high-key` and a right-sibling pointer on every page, allowing concurrent readers and writers to release parent latches immediately and 'move right' if a split occurred concurrently, dramatically scaling multi-core concurrency. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
