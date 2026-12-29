# Reading Guide: The Data Warehouse Lifecycle Toolkit, 2nd Ed (Ralph Kimball, Margy Ross, Warren Thorthwaite etc.)

- **Work:** *The Data Warehouse Lifecycle Toolkit (2nd Ed.)*: Ralph Kimball, Margy Ross, Warren Thornthwaite, Joy Mundy & Bob Becker
- **Track / Course:** `DBS-701 / SYS-601`
- **Why it is on the list:** Dimensional modeling: Star Schemas, Fact/Dimension grains & Slowly Changing Dimensions
- **Format & Scope:** `PDF` · `675 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Running analytical BI queries directly against 3NF OLTP schemas causes brutal multi-way joins, inconsistent business KPI definitions across departments, and lost historical attribute states.

---

## 2. Main ideas

1. **Kimball Dimensional Modeling:** Declare exact Fact table grain first, design Conformed Dimensions shared across business processes, and preserve historical truth via Slowly Changing Dimensions (SCD Type 1/2/3).

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Kimball Star Schema vs. One Big Table (OBT)** | Star schemas enforce conformed dimensions, clean SCD Type 2 history, and compact updates. | Requires joins at query time (though modern columnar engines like ClickHouse/Snowflake/DuckDB join fast). | Use Star Schema as the governed gold modeling layer; materialize OBT views only for specific BI tool latency needs. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Business Dimensional Lifecycle & Enterprise Bus Matrix
- [ ] **02.** Fact Table Grains: Transaction, Periodic Snapshot & Accumulating Snapshot
- [ ] **03.** Conformed Dimensions & Slowly Changing Dimensions (SCD Types 1–6)
- [ ] **04.** ETL/ELT Architecture, Surrogate Keys & Late-Arriving Facts
- [ ] **05.** Analytical Serving, Aggregations & BI Governance

---

## 5. Recall questions

<!-- Q: Why should dimensional Fact tables join to Dimension tables via integer Surrogate Keys rather than natural business keys? -->
<!-- A: Surrogate keys decouple the warehouse from upstream source-system key reuse/renaming and allow SCD Type 2 to store multiple historical versions of the same natural entity cleanly. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
