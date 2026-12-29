# Reading Guide: Data Mesh Delivering Data-Driven Value at Scale (Zhamak Dehghani)

- **Work:** *Data Mesh: Delivering Data-Driven Value at Scale*: Zhamak Dehghani
- **Track / Course:** `DBS-701 / SYS-601`
- **Why it is on the list:** Sociotechnical decentralized analytical data architecture
- **Format & Scope:** `PDF` · `90 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Centralized enterprise data warehouses and data lakes become organizational bottlenecks as domain count grows: a central data team lacks domain context, while domain teams treat analytical dumps as someone else's problem.

---

## 2. Main ideas

1. **Four Core Principles:** (1) Domain-oriented decentralized ownership, (2) Data as a Product (discoverable, addressable, trustworthy, self-describing), (3) Self-serve data infrastructure platform, and (4) Federated computational governance.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Decentralized Data Mesh** | Scales organizational throughput across dozens of autonomous business domains. | High platform-engineering overhead; fails catastrophically in small/mid-sized orgs lacking strong domain engineering maturity, resulting in fragmented data silos. | Centralized Lakehouse (Iceberg/Snowflake/BigQuery) + dbt with domain-owned models for teams under ~200 engineers. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Failure Modes of Monolithic Data Lakes & Warehouses
- [ ] **02.** Domain-Oriented Ownership & Bounded Data Contexts
- [ ] **03.** Data as a Product: SLOs, Lineage & Discoverability
- [ ] **04.** Self-Serve Data Platform Architecture
- [ ] **05.** Federated Computational Governance & Interoperability

---

## 5. Recall questions

<!-- Q: When is adopting a full Data Mesh an architectural anti-pattern? -->
<!-- A: In small-to-medium organizations without dedicated platform engineers or mature domain teams, decentralizing without a self-serve platform and automated governance simply recreates ungoverned data silos. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
