# Reading Guide: High performance MySQL optimization, backups, and replication (Baron Schwartz, Peter Zaitsev, Vadim Tkachenko)

- **Work:** *High Performance MySQL*: Baron Schwartz, Peter Zaitsev & Vadim Tkachenko (Silvia Botros / Jeremy Tinley)
- **Track / Course:** `DBS-701 / SYS-601`
- **Why it is on the list:** InnoDB internals, indexing physics, query execution & replication scaling
- **Format & Scope:** `PDF` · `826 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Applications scale smoothly to 100k rows and then collapse at 50M rows due to unindexed sort/join plans, wide primary keys bloating secondary indexes, replication lag, and unmonitored buffer-pool thrashing.

---

## 2. Main ideas

1. **InnoDB Clustered Index Physics:** Keep primary keys narrow and monotonic (avoid random UUIDv4 PKs that fragment B+Tree pages), design covering composite indexes matching leftmost-prefix + range rules, and diagnose execution plans via `EXPLAIN ANALYZE`.
2. **Operational Scaling:** Tune `innodb_buffer_pool_size`, redo log sizing, semi-sync replication, and online schema migration (`gh-ost` / `pt-online-schema-change`).

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Clustered B+Tree Index (InnoDB)** | Single lookup fetches the entire row; range scans on PK are contiguous. | Every secondary index stores the PK value (so wide PKs bloat all indexes) and requires a double lookup unless covered. | Narrow 64-bit monotonic PK (or UUIDv7) + covering secondary indexes. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** MySQL Architecture & InnoDB Storage Engine Internals
- [ ] **02.** Schema Design, Data Types & Normalization vs. Denormalization
- [ ] **03.** B+Tree Indexing, Leftmost Prefix & Covering Indexes
- [ ] **04.** Query Optimizer Diagnostics (`EXPLAIN`) & Slow-Query Triage
- [ ] **05.** Replication Topologies, Failover & High Availability
- [ ] **06.** Backup, Point-in-Time Recovery & Zero-Downtime Migrations

---

## 5. Recall questions

<!-- Q: Why does using a random UUIDv4 as an InnoDB Primary Key severely degrade write throughput at scale? -->
<!-- A: InnoDB stores table rows in a clustered B+Tree ordered by PK. Random UUIDv4 inserts hit arbitrary leaf pages, causing frequent page splits, ~50% page fill fragmentation, and random disk I/O when the index exceeds the buffer pool. Use monotonic IDs or UUIDv7 instead. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
