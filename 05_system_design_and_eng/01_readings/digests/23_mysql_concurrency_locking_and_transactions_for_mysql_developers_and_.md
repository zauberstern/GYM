# Transformative Digest: MySQL Concurrency Locking and Transactions for MySQL Developers and DBAs (Jesper Wisborg Krogh)

- **Canonical Work:** *MySQL Concurrency: Locking and Transactions*: Jesper Wisborg Krogh
- **Track / Course:** `DBS-701 / SYS-601`
- **Curricular Role:** Deep InnoDB locking, gap locks, next-key locks, MVCC & deadlock forensics
- **Format & Scope:** `EPUB` · `79 EPUB spine items` (raw file locally gitignored; never tracked)
- **Public Distribution Notice:** 100% original transformative synthesis & trade-off analysis: zero verbatim excerpts, exercises, or publisher copy.

---

## I. Problem Space (What Breaks Without This)

1. Under real concurrent traffic, InnoDB's default `REPEATABLE READ` isolation introduces gap locks and next-key locks that cause unexpected deadlocks, lock-wait timeouts, and throughput cliffs.

---

## II. Solution Space (Core Mental Models, Mechanisms & Invariants)

1. **Lock-Granularity Mastery:** Understand Shared/Exclusive row locks, Intention locks, Gap locks, Next-Key locks, Insert Intention locks, and how InnoDB MVCC read views serve non-locking consistent reads.
2. **Deadlock Forensics:** Diagnose lock graphs via `performance_schema.data_locks` and `SHOW ENGINE INNODB STATUS`, keep transactions short, access rows in deterministic order, and evaluate `READ COMMITTED` when gap-lock contention dominates.

---

## III. End-to-End Trade-Off Matrix (Pros, Cons, Failure Modes & Alternatives)

| Dimension / Mechanism | Pros (Where It Shines) | Cons & Blind Spots (Where It Fails) | Alternatives / Complements |
| :--- | :--- | :--- | :--- |
| **REPEATABLE READ (InnoDB Default) vs. READ COMMITTED** | REPEATABLE READ prevents phantom reads via next-key locks and provides a consistent transaction-wide snapshot. | Gap/next-key locks dramatically increase deadlock rates on hot range inserts/updates. | Use READ COMMITTED (disables gap locks for most operations) + row-based binlog when high write concurrency is required and phantom prevention isn't needed. |

---

## IV. Non-Verbatim Thematic Mastery Map

*(Pretest-First: Before starting each unit, write 2 falsifiable questions it must answer. Check off only after closed-book Feynman recall.)*

- [ ] **Unit 01 , ** ACID Transactions, Undo Logs & MVCC Read Views
- [ ] **Unit 02 , ** InnoDB Lock Taxonomy: Record, Gap, Next-Key & Intention Locks
- [ ] **Unit 03 , ** Isolation Levels & Locking Behavior Comparison
- [ ] **Unit 04 , ** Deadlock Detection, Wait-For Graphs & Forensics
- [ ] **Unit 05 , ** High-Concurrency Queue & Counter Anti-Patterns

---

## V. Adversarial Oral Defense & FSRS Active-Recall Cards

<!-- Q: Why does InnoDB use Next-Key Locks (Record + Gap Locks) under REPEATABLE READ? -->
<!-- A: To prevent phantom rows, locking both the existing index record and the gap before it so another transaction cannot insert a new row into a scanned range before the first transaction commits. -->

---

## VI. Personal Feynman Synthesis & Field Notes
*(Add your own closed-book invariants, production benchmarks, or extra `<!-- Q: ... --><!-- A: ... -->` cards below, then run `make sync`.)*
