# Reading Guide: MySQL Concurrency Locking and Transactions for MySQL Developers and DBAs (Jesper Wisborg Krogh)

- **Work:** *MySQL Concurrency: Locking and Transactions*: Jesper Wisborg Krogh
- **Track / Course:** `DBS-701 / SYS-601`
- **Why it is on the list:** Deep InnoDB locking, gap locks, next-key locks, MVCC & deadlock forensics
- **Format & Scope:** `EPUB` · `79 EPUB spine items` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Under real concurrent traffic, InnoDB's default `REPEATABLE READ` isolation introduces gap locks and next-key locks that cause unexpected deadlocks, lock-wait timeouts, and throughput cliffs.

---

## 2. Main ideas

1. **Lock-Granularity Mastery:** Understand Shared/Exclusive row locks, Intention locks, Gap locks, Next-Key locks, Insert Intention locks, and how InnoDB MVCC read views serve non-locking consistent reads.
2. **Deadlock Forensics:** Diagnose lock graphs via `performance_schema.data_locks` and `SHOW ENGINE INNODB STATUS`, keep transactions short, access rows in deterministic order, and evaluate `READ COMMITTED` when gap-lock contention dominates.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **REPEATABLE READ (InnoDB Default) vs. READ COMMITTED** | REPEATABLE READ prevents phantom reads via next-key locks and provides a consistent transaction-wide snapshot. | Gap/next-key locks dramatically increase deadlock rates on hot range inserts/updates. | Use READ COMMITTED (disables gap locks for most operations) + row-based binlog when high write concurrency is required and phantom prevention isn't needed. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** ACID Transactions, Undo Logs & MVCC Read Views
- [ ] **02.** InnoDB Lock Taxonomy: Record, Gap, Next-Key & Intention Locks
- [ ] **03.** Isolation Levels & Locking Behavior Comparison
- [ ] **04.** Deadlock Detection, Wait-For Graphs & Forensics
- [ ] **05.** High-Concurrency Queue & Counter Anti-Patterns

---

## 5. Recall questions

<!-- Q: Why does InnoDB use Next-Key Locks (Record + Gap Locks) under REPEATABLE READ? -->
<!-- A: To prevent phantom rows, locking both the existing index record and the gap before it so another transaction cannot insert a new row into a scanned range before the first transaction commits. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
