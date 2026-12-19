<img src="../assets/sigils/accademia_causalis.png" align="right" width="84" alt="Accademia Causalis" />

# SYS-601: Distributed Systems & Production Engineering

| Priority | Credits | Target Hours | External Judge |
| :--- | :---: | :---: | :--- |
| `P0-#1` | `12` | `120h` | Public Chaos-Tested Repo + Flame-Graph Postmortem + `>= 6/8` Staff Mocks |

---

## I. Scope, Technical Nuance & Failure Modes

1. **Beyond Happy-Path Architecture Diagrams:** Drawing a load balancer, cache, and database proves nothing. Staff-level engineering lives in partial failure: tail-latency amplification across fan-out shards (`1 - 0.99^50`), metastable retry storms, clock skew under network partitions, and split-brain fencing tokens.
2. **Survivability & Production Physics:** Integrates Kleppmann (*DDIA*), Nygard (*Release It!*), Bass/Clements/Kazman (*Software Architecture in Practice*), Google SRE, and Brendan Gregg (*Systems Performance*) so every architecture RFC defends exact Little's Law capacity math, circuit-breaker/bulkhead boundaries, and graceful degradation under load.
3. **Code-Level Craft:** Anchored in Ousterhout (*Deep Modules*), Khorikov (*Unit Testing* refactoring resistance), and Feathers (*Legacy Code* seams and characterization tests).

---

## II. Five-Stage Curriculum Map

| Stage | Directory / Artifact | Purpose |
| :--- | :--- | :--- |
| **1. Readings** | [`01_readings/digests/00_COMPENDIUM_INDEX.md`](01_readings/digests/00_COMPENDIUM_INDEX.md) | **49/49 (100%)** transformative digests (Problem/Solution/Trade-Off matrices across DDIA, Alex Xu Vol 1-2, *Release It!*, Spanner, Streaming, MySQL, Elasticsearch) |
| **2. Lectures** | [`02_lectures/`](02_lectures/) | 1-page Staff RFC templates and architectural decision matrices |
| **3. Recitations** | [`03_recitations/WHITEBOARD_DRILLS.md`](03_recitations/WHITEBOARD_DRILLS.md) | 45-minute 4-phase Staff whiteboard drills and HackerRank SWE debugging/SQL drills |
| **4. Assignments** | [`04_assignments/ARCHITECTURE_BUILD_LABS.md`](04_assignments/ARCHITECTURE_BUILD_LABS.md) | Runnable chaos prototypes and public System Design Blueprints repository |
| **5. Exams** | [`05_exams/STAFF_INTERVIEW_SIMULATOR.md`](05_exams/STAFF_INTERVIEW_SIMULATOR.md) | Adversarial Staff mocks + Cascading-Failure GameDay + USE/Flame-Graph Postmortem exam |

---

## III. 12-Week Syllabus & Deliverable Cadence

| Weeks | Module | Anchor Readings | Practical Capstone / Verification |
| :-: | :--- | :--- | :--- |
| **1-2** | **Capacity Math, HTTP/3 & Rate Limiting** | Alex Xu Vol. 1, *HPBN*, Ousterhout | RFC #1: Distributed Token-Bucket Rate Limiter (Redis Lua) |
| **3-4** | **Storage, Replication & Isolation** | *DDIA* Ch. 5-7, *High Performance MySQL*, *MySQL Concurrency* | Lab S01: Reproducing Write Skew & Gap-Lock Deadlocks |
| **5-6** | **Consensus, Fencing & Global Ledgers** | *DDIA* Ch. 8-9, *Spanner*, *Think Distributed Systems* | RFC #2: Idempotent Double-Entry Global Payment Ledger |
| **7-8** | **Streaming, Watermarks & Search** | *Streaming Systems*, *Elasticsearch in Action*, Alex Xu Vol. 2 | Lab S02: Event-Time Watermarked Aggregator & Webhook Fan-Out |
| **9-10** | **Production Survivability & Multi-Tenancy** | *Release It!*, *Building Multi-Tenant SaaS*, *Unit Testing*, *Legacy Code* | Lab S03: Circuit Breaker + Bulkhead Chaos Harness & Zero-Downtime Migration |
| **11-12** | **Staff Simulation & GameDay Defense** | *Intensive Interview Workbook*, *Software Architecture in Practice* | 6+ Staff Mocks + Cascading-Failure GameDay + Flame-Graph Postmortem |

---

## IV. Graduation & External Verification

- **External Proof Requirement ([`ledger/external_proofs.json`](../ledger/external_proofs.json)):** Public chaos-tested repository surviving `2,000 QPS` fault injection (`p99 < 150ms`, `0` retry storms) + `perf`/eBPF Flame-Graph postmortem + `>= 6/8` Staff mocks graded *Strong Hire*.
- **Advanced Depth Extensions:** [`00_ADVANCED_CHALLENGES_AND_NUANCE_BANK.md`](../00_ADVANCED_CHALLENGES_AND_NUANCE_BANK.md#1-sys-601-distributed-systems--production-engineering) (Metastable Retry-Storm Reproduction & Recovery).
