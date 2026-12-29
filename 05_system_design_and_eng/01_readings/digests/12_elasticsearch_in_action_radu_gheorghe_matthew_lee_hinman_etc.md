# Reading Guide: Elasticsearch in Action (Radu Gheorghe, Matthew Lee Hinman etc.)

- **Work:** *Elasticsearch in Action*: Radu Gheorghe, Matthew Lee Hinman & Roy Russo
- **Track / Course:** `DBS-701 / SYS-601`
- **Why it is on the list:** Inverted-index search engine internals, Lucene segments & relevance tuning
- **Format & Scope:** `PDF` · `498 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Relational `LIKE '%term%'` queries trigger full-table scans and cannot handle tokenization, stemming, fuzzy typos, BM25 relevance scoring, or multi-faceted aggregations at scale.

---

## 2. Main ideas

1. **Inverted Index & Lucene Segments:** Immutable segments written via in-memory buffer + refresh (near-real-time search) and translog for durability, merged asynchronously in the background.
2. **Distributed Sharding & Relevance:** Primary/replica shards, routing keys, custom analyzers, BM25 scoring, and filter-context caching vs. query-context scoring.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Elasticsearch as Search/Analytics Index** | Millisecond full-text search, facets, and log analytics at petabyte scale. | Poor as a primary system-of-record (no multi-doc ACID transactions, JVM GC pressure, shard-oversharding traps). | Keep PostgreSQL/primary DB as source-of-record; sync via CDC/Outbox into ES/OpenSearch. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Inverted Indexes, Analysis Pipelines & Tokenization
- [ ] **02.** Lucene Segments, Refresh Intervals & Translog Durability
- [ ] **03.** Query DSL: Scoring (BM25) vs. Cached Filter Context
- [ ] **04.** Aggregations, Faceting & Nested/Parent-Child Relations
- [ ] **05.** Cluster Sizing, Shard Strategy & Hot-Warm-Cold Tiers

---

## 5. Recall questions

<!-- Q: Why is Elasticsearch a poor choice as a primary system-of-record database? -->
<!-- A: It is near-real-time (documents aren't searchable until segment refresh), lacks multi-document ACID transactions, and risks split-brain or data loss under aggressive indexing unless backed by a durable primary store + CDC. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
