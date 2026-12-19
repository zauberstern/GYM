# Transformative Digest: High performance MySQL optimization, backups, and replication (Baron Schwartz, Peter Zaitsev, Vadim Tkachenko)

- **Canonical Work:** *High Performance MySQL*: Baron Schwartz, Peter Zaitsev & Vadim Tkachenko (Silvia Botros / Jeremy Tinley)
- **Track / Course:** `DBS-701 / SYS-601`
- **Curricular Role:** InnoDB internals, indexing physics, query execution & replication scaling
- **Format & Scope:** `PDF` · `826 pages` (raw file locally gitignored; never tracked)
- **Public Distribution Notice:** 100% original transformative synthesis & trade-off analysis: zero verbatim excerpts, exercises, or publisher copy.

---

## I. Problem Space (What Breaks Without This)

1. Applications scale smoothly to 100k rows and then collapse at 50M rows due to unindexed sort/join plans, wide primary keys bloating secondary indexes, replication lag, and unmonitored buffer-pool thrashing.

---

## II. Solution Space (Core Mental Models, Mechanisms & Invariants)

1. **InnoDB Clustered Index Physics:** Keep primary keys narrow and monotonic (avoid random UUIDv4 PKs that fragment B+Tree pages), design covering composite indexes matching leftmost-prefix + range rules, and diagnose execution plans via `EXPLAIN ANALYZE`.
2. **Operational Scaling:** Tune `innodb_buffer_pool_size`, redo log sizing, semi-sync replication, and online schema migration (`gh-ost` / `pt-online-schema-change`).

---

## III. End-to-End Trade-Off Matrix (Pros, Cons, Failure Modes & Alternatives)

| Dimension / Mechanism | Pros (Where It Shines) | Cons & Blind Spots (Where It Fails) | Alternatives / Complements |
| :--- | :--- | :--- | :--- |
| **Clustered B+Tree Index (InnoDB)** | Single lookup fetches the entire row; range scans on PK are contiguous. | Every secondary index stores the PK value (so wide PKs bloat all indexes) and requires a double lookup unless covered. | Narrow 64-bit monotonic PK (or UUIDv7) + covering secondary indexes. |

---

## IV. Non-Verbatim Thematic Mastery Map

*(Pretest-First: Before starting each unit, write 2 falsifiable questions it must answer. Check off only after closed-book Feynman recall.)*

- [ ] **Unit 01 , ** MySQL Architecture & InnoDB Storage Engine Internals
- [ ] **Unit 02 , ** Schema Design, Data Types & Normalization vs. Denormalization
- [ ] **Unit 03 , ** B+Tree Indexing, Leftmost Prefix & Covering Indexes
- [ ] **Unit 04 , ** Query Optimizer Diagnostics (`EXPLAIN`) & Slow-Query Triage
- [ ] **Unit 05 , ** Replication Topologies, Failover & High Availability
- [ ] **Unit 06 , ** Backup, Point-in-Time Recovery & Zero-Downtime Migrations

---

## V. Adversarial Oral Defense & FSRS Active-Recall Cards

<!-- Q: Why does using a random UUIDv4 as an InnoDB Primary Key severely degrade write throughput at scale? -->
<!-- A: InnoDB stores table rows in a clustered B+Tree ordered by PK. Random UUIDv4 inserts hit arbitrary leaf pages, causing frequent page splits, ~50% page fill fragmentation, and random disk I/O when the index exceeds the buffer pool. Use monotonic IDs or UUIDv7 instead. -->

---

## VI. Personal Feynman Synthesis & Field Notes
*(Add your own closed-book invariants, production benchmarks, or extra `<!-- Q: ... --><!-- A: ... -->` cards below, then run `make sync`.)*
