# Reading Guide: Data Contracts Developing Production-Grade Pipelines at Scale (Chad Sanderson, Mark Freeman, B.E. Schmidt)

- **Work:** *Data Contracts: Developing Production-Grade Pipelines at Scale*: Chad Sanderson, Mark Freeman & Blythe Morrow
- **Track / Course:** `SYS-601`
- **Why it is on the list:** Producer-consumer schema governance & upstream data reliability
- **Format & Scope:** `PDF` · `349 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Upstream product engineers rename columns, change enum semantics, or alter nullability in OLTP databases without warning: silently breaking downstream ML features, executive dashboards, and financial reports.

---

## 2. Main ideas

1. **Explicit Producer-Consumer Contracts:** Define versioned schemas, semantic guarantees, SLAs (freshness, completeness), and ownership metadata as machine-enforced YAML/Protobuf/Avro artifacts in CI.
2. **Shift-Left Validation:** Gate PRs and streaming ingestion with schema registries and compatibility checks (backward/forward/full) before bad data pollutes the lakehouse.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Strict Upfront Data Contracts** | Stops silent pipeline breakages and aligns product & data ownership. | Adds coordination friction for fast-moving product teams if applied to experimental tables. | Tiered enforcement: strict contracts on established revenue/ML entities, loose bronze ingestion for exploration. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** The Upstream/Downstream Chasm & Silent Data Breakage
- [ ] **02.** Anatomy of a Data Contract: Schema, Semantics, SLA & Ownership
- [ ] **03.** Schema Evolution Rules (Backward, Forward, Full Compatibility)
- [ ] **04.** CI/CD Enforcement, Schema Registries & Breaking-Change Alerts
- [ ] **05.** Organizational Adoption Without Bureaucratic Gridlock

---

## 5. Recall questions

<!-- Q: Why is syntactic schema validation alone insufficient for a production Data Contract? -->
<!-- A: A column can remain a valid FLOAT while its semantic unit changes from cents to dollars or tax-inclusive to tax-exclusive; real contracts enforce semantic definitions, distribution bounds, and freshness SLAs alongside types. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
