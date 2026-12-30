# SYS-601: Distributed Systems & System Design

| Group | Units | Planned hours | Result decided by | Evidence tier |
| :--- | :---: | :---: | :--- | :--- |
| Core | `7` | `210h` | Public repository, the Maelstrom checker, a 90-day public service and recorded defences | B (public artifact with a recorded defence) |

---

## I. Scope, Technical Nuance & Failure Modes

1. **Beyond Happy-Path Architecture Diagrams:** Drawing a load balancer, cache, and database proves nothing. senior-level engineering lives in partial failure: tail-latency amplification across fan-out shards (`1 - 0.99^50`), metastable retry storms, clock skew under network partitions, and split-brain fencing tokens.
2. **Survivability & Production Physics:** Integrates Kleppmann (*DDIA*), Nygard (*Release It!*), Bass/Clements/Kazman (*Software Architecture in Practice*), Google SRE, and Brendan Gregg (*Systems Performance*) so every architecture RFC defends exact Little's Law capacity math, circuit-breaker/bulkhead boundaries, and graceful degradation under load.
3. **Code-Level Craft:** Anchored in Ousterhout (*Deep Modules*), Khorikov (*Unit Testing* refactoring resistance), and Feathers (*Legacy Code* seams and characterization tests).

---

## II. Course materials

| Stage | Directory / Artifact | Purpose |
| :--- | :--- | :--- |
| **1. Readings** | [`01_readings/digests/00_INDEX.md`](01_readings/digests/00_INDEX.md) | 49 reading guides (Problem/Solution/Trade-Off matrices across DDIA, Alex Xu Vol 1-2, *Release It!*, Spanner, Streaming, MySQL, Elasticsearch) |
| **2. Lectures** | [`02_lectures/`](02_lectures/) | 1-page design document templates and architectural decision matrices |
| **3. Recitations** | [`03_recitations/WHITEBOARD_DRILLS.md`](03_recitations/WHITEBOARD_DRILLS.md) | 45-minute 4-phase whiteboard drills and HackerRank SWE debugging/SQL drills |
| **4. Assignments** | [`04_assignments/ARCHITECTURE_BUILD_LABS.md`](04_assignments/ARCHITECTURE_BUILD_LABS.md) | Runnable chaos prototypes and public System Design Blueprints repository |
| **5. Exams** | [`05_exams/MOCK_INTERVIEW_GUIDE.md`](05_exams/MOCK_INTERVIEW_GUIDE.md) | Adversarial mocks + Cascading-Failure GameDay + USE/Flame-Graph Postmortem exam |

---

## III. 12-Week Syllabus & Deliverable Cadence

| Weeks | Module | Anchor Readings | Practical Capstone / Verification |
| :-: | :--- | :--- | :--- |
| **1-2** | **Capacity Math, HTTP/3 & Rate Limiting** | Alex Xu Vol. 1, *HPBN*, Ousterhout | RFC #1: Distributed Token-Bucket Rate Limiter (Redis Lua) |
| **3-4** | **Storage, Replication & Isolation** | *DDIA* Ch. 5-7, *High Performance MySQL*, *MySQL Concurrency* | Lab S01: Reproducing Write Skew & Gap-Lock Deadlocks |
| **5-6** | **Consensus, Fencing & Global Ledgers** | *DDIA* Ch. 8-9, *Spanner*, *Think Distributed Systems* | RFC #2: Idempotent Double-Entry Global Payment Ledger |
| **7-8** | **Streaming, Watermarks & Search** | *Streaming Systems*, *Elasticsearch in Action*, Alex Xu Vol. 2 | Lab S02: Event-Time Watermarked Aggregator & Webhook Fan-Out |
| **9-10** | **Production Survivability & Multi-Tenancy** | *Release It!*, *Building Multi-Tenant SaaS*, *Unit Testing*, *Legacy Code* | Lab S03: Circuit Breaker + Bulkhead Chaos Harness & Zero-Downtime Migration |
| **11-12** | **Simulation & GameDay Defense** | *Intensive Interview Workbook*, *Software Architecture in Practice* | 6+ Mocks + Cascading-Failure GameDay + Flame-Graph Postmortem |

---

**Somebody else's checker.** Two of the earlier self-designed labs are kept. The third is replaced by the six Gossip Glomers challenges (echo, unique IDs, broadcast, grow-only counter, replicated log, transactions), which run on the Maelstrom workbench and are judged by its checker in public CI. Public solutions exist, so this is still tier B and still needs the defences.

**One service, 90 days.** In quarter 4 one small service, built on the `DBS-701` engine and deployed on AWS from the `CLD-502` Terraform labs, runs in public for 90 days. It has a status page, an availability target stated before day 1, weekly load and fault injection, and a postmortem for every incident. The 90-day report is published whatever the numbers are. There are no real users, so the load is synthetic; the point is elapsed time, a real bill and real incidents.

**Design defences.** Each of the three is marked against the checklist in [`05_exams/DESIGN_DEFENCE_CHECKLIST.md`](05_exams/DESIGN_DEFENCE_CHECKLIST.md): 10 of 14 items passes.

---

## IV. Completion and outside assessment

- **Pass bar:** Public repository with 2 failure labs that run from one command, each with a written postmortem, and all six Gossip Glomers challenges passing under the Maelstrom checker in public CI; one small service run in public for 90 days with a status page, a stated availability target, weekly fault injection and a published report with every postmortem; 3 recorded 45-minute design defences on prompts picked by the public beacon; plus one past exam from a public distributed systems course, picked by the public beacon from the registered list, sat closed-book in one recorded take and marked at 70% or higher against the published solutions.
- **Stretch:** A real onsite system design round passed.
- **Readiness check before the outside assessment:** 12 design documents and 24 timed 45-minute whiteboard drills.
- **Recorded defences needed:** 3 on beacon-picked course material, 1 closed-book exam paper. Each is registered before it starts and published whether it passes or fails.
- **Pass mark for a defence:** At least 10 of the 14 items on the published design checklist are covered, each with its timestamp in the score sheet.
- **Pass mark for the exam paper:** 70% or higher against the published solutions. The marked script is published with the recording so anyone can re-mark it. The papers the beacon picks from are listed in [`ledger/defence_bank.json`](../ledger/defence_bank.json).
- **Reading units and tests:** [`reading/SYS-601/`](../reading/SYS-601/README.md). Each core source is split into units with a closed-book test; `make reading` shows which are open.
- **Where the result is recorded:** [`ledger/external_proofs.json`](../ledger/external_proofs.json), with a link anyone can open. Units count as earned only once that link exists. See [`00_REQUIREMENTS.md`](../00_REQUIREMENTS.md).
- **Harder problems:** [`00_ADVANCED_PROBLEMS.md`](../00_ADVANCED_PROBLEMS.md#sys-601).
