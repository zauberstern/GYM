# Reading Guide: System-Design-Alex-Xu-Vol-2

- **Work:** *System Design Interview: An Insider's Guide (Vol. 2)*: Alex Xu & Sahn Lam
- **Track / Course:** `SYS-601`
- **Why it is on the list:** Advanced domain-specific architectures: geospatial, fintech, metrics & distributed queues
- **Format & Scope:** `PDF` · `427 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. senior-level designs demand domain-specific invariants beyond generic CRUD: spatial indexing (Geohash/Quadtree/S2), double-entry financial ledgers, high-cardinality time-series ingestion, and exactly-once payment workflows.

---

## 2. Main ideas

1. **Specialized Production Blueprints:** Design Proximity/Maps services, Distributed Message Queues (Kafka log segments), Metrics Monitoring (TSDB), Ad-Click Aggregation (Flink/MapReduce), Hotel Reservations (pessimistic/optimistic locking), Distributed Email, S3-like Object Storage, Payment Systems, Digital Wallets, and Stock Exchanges.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Quadtree vs. Geohash for Proximity Search** | Quadtree adapts cell density to population (dense cities vs. oceans); Geohash maps 2D to 1D prefix strings easy to index in Redis/SQL. | Quadtree requires in-memory tree rebalancing; Geohash suffers boundary-edge artifacts requiring 8-neighbor lookups. | Google S2 / Uber H3 hexagonal indexes for uniform neighbor distance. |
| **Optimistic Locking vs. Pessimistic Locking (Inventory/Reservations)** | Optimistic locking avoids DB lock contention when conflicts are rare. | High retry thrashing on hot inventory (concert tickets / flash sales). | Pessimistic row locks, serialized partition queues, or Redis Lua atomic decrements. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Proximity Service, Nearby Friends & Google Maps Architecture
- [ ] **02.** Distributed Message Queue & Metrics Monitoring (TSDB)
- [ ] **03.** Ad Click Event Aggregation & Real-Time Gaming Leaderboard
- [ ] **04.** Hotel Reservation System & Distributed Email Service
- [ ] **05.** S3-Like Object Storage, Payment System & Digital Wallet
- [ ] **06.** Low-Latency Stock Exchange Matching Engine

---

## 5. Recall questions

<!-- Q: Why must a Payment System maintain an immutable double-entry Ledger alongside payment state? -->
<!-- A: Double-entry accounting enforces the mathematical invariant that total debits equal total credits across every transaction, enabling automated reconciliation against external PSPs and auditable recovery from partial failures. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
