# Reading Guide: Fundamentals of Data Engineering (Third Early Release) (Joe Reis Matt Housley)

- **Work:** *Fundamentals of Data Engineering*: Joe Reis & Matt Housley
- **Track / Course:** `DBS-701 / SYS-601`
- **Why it is on the list:** End-to-end data engineering lifecycle & undercurrent architecture
- **Format & Scope:** `PDF` · `210 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Data teams drown in tool hype (chasing the newest orchestrator or lakehouse engine) while neglecting lifecycle undercurrents: security, data quality, FinOps, schema governance, and serving SLAs.

---

## 2. Main ideas

1. **Data Engineering Lifecycle:** Reason systematically across Generation → Storage → Ingestion → Transformation → Serving, anchored by Security, Data Management, DataOps, Architecture, Orchestration, and Software Engineering.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **ELT (Lakehouse) vs. Classic ETL** | ELT preserves raw bronze history and leverages elastic cloud warehouse compute. | Unchecked ELT creates runaway warehouse compute bills and tangled SQL 'spaghetti DAGs'. | Modular dbt layers + cost-monitored incremental models + Iceberg/Parquet partitioning. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** The Data Engineering Lifecycle & Undercurrents
- [ ] **02.** Source Systems, CDC & Batch vs. Streaming Ingestion
- [ ] **03.** Storage Abstractions: Object Stores, Lakehouses & Table Formats
- [ ] **04.** Transformation Modeling (Kimball, OBT, Data Vault) & Orchestration
- [ ] **05.** Serving Analytics, ML Feature Stores & Reverse ETL

---

## 5. Recall questions

<!-- Q: What is the core architectural advantage of log-based Change Data Capture (CDC) over periodic `SELECT * WHERE updated_at > ?` polling? -->
<!-- A: Log-based CDC (e.g., Debezium reading WAL/binlog) captures hard deletes and intermediate updates with minimal OLTP query load, whereas timestamp polling misses deletes and stresses production indexes. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
