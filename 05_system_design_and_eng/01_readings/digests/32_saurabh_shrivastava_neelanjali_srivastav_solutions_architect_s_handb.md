# Reading Guide: Saurabh Shrivastava, Neelanjali Srivastav - Solutions Architect's Handbook_ Kick-start your career with architecture design principles, strategies, 3rd Edition-Packt (2024)

- **Work:** *Solutions Architect's Handbook*: Saurabh Shrivastava & Neelanjali Srivastav
- **Track / Course:** `SYS-601`
- **Why it is on the list:** Enterprise Solutions Architecture blueprint: NFRs, cloud migration & stakeholder trade-offs
- **Format & Scope:** `EPUB` · `218 EPUB spine items` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Senior engineers transitioning to Solutions Architecture often over-index on code elegance while missing Non-Functional Requirements (NFRs: RTO/RPO, compliance, TCO, migration risk, and executive trade-off communication).

---

## 2. Main ideas

1. **NFR-Driven Architecture:** Translate business goals into measurable SLAs/SLOs, evaluate 6R cloud migration strategies, design multi-tier HA/DR and Zero-Trust security, and document every decision in lightweight ADRs.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Enterprise Reference Architectures** | Provides a comprehensive checklist across security, data, DevOps, and cost. | Broad survey depth means deep kernel/consensus internals must come from specialist monographs. | Pair with DDIA, AWS Well-Architected Labs, and hands-on Terraform builds. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Solutions Architecture Role, Stakeholder Alignment & ADRs
- [ ] **02.** Non-Functional Requirements: Scalability, HA, DR & FinOps
- [ ] **03.** Cloud Migration Strategies (Rehost, Replatform, Refactor)
- [ ] **04.** Security, Compliance & Identity Architecture
- [ ] **05.** Data Engineering, Event-Driven & Modern Cloud Patterns
- [ ] **06.** DevOps, Observability & Legacy Modernization

---

## 5. Recall questions

<!-- Q: How do RTO (Recovery Time Objective) and RPO (Recovery Point Objective) govern DR architecture cost? -->
<!-- A: Lower RPO (near-zero data loss) forces synchronous or continuous replication, while lower RTO (seconds of downtime) requires pre-provisioned warm/active-active compute, driving exponential cost growth compared to Backup-and-Restore. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
