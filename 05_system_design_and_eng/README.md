<img src="../assets/sigils/accademia_causalis.png" align="right" width="92" alt="Collegium Distributorum" />

# ⚙️ Track 5 (P0-a): System Design & HackerRank SWE Challenges

> **Priority:** Tier-1 Hireability Sprint. Pairs your 49-book engineering library (Alex Xu Vol 1 & 2, Kleppmann *DDIA*, Nygard *Release It!*, *Software Engineering at Google*, *Think Distributed Systems*, *Streaming Systems*, *High Performance MySQL*) with timed HackerRank SWE challenges, runnable chaos prototypes, and Staff-level mock interviews.

---

## 5-Stage Mastery Architecture

| Stage | Folder | Purpose |
| :--- | :--- | :--- |
| **1. Readings** | [`01_readings/digests/00_COMPENDIUM_INDEX.md`](01_readings/digests/00_COMPENDIUM_INDEX.md) | **49/49 (100%)** transformative digests with Problem/Solution/Trade-Off Matrices (Alex Xu Vol 1–2, DDIA, *Release It!*, Spanner, Streaming, MySQL, Elasticsearch, Python/TS/PHP/React) |
| **2. Lectures** | [`02_lectures/`](02_lectures/) | 1-page Feynman Architecture RFCs & trade-off decision matrices |
| **3. Recitations** | [`03_recitations/WHITEBOARD_DRILLS.md`](03_recitations/WHITEBOARD_DRILLS.md) | 45-min timed 4-Step Staff Loop whiteboard drills + HackerRank SWE debugging/SQL/API drills |
| **4. Assignments** | [`04_assignments/ARCHITECTURE_BUILD_LABS.md`](04_assignments/ARCHITECTURE_BUILD_LABS.md) | Runnable chaos spikes + public GitHub "System Design Blueprints & Chaos Labs" decore repo |
| **5. Exams** | [`05_exams/STAFF_INTERVIEW_SIMULATOR.md`](05_exams/STAFF_INTERVIEW_SIMULATOR.md) | Adversarial 45–60 min Staff System Design mocks + 90-min HackerRank SWE full-stack/backend assessments |

---

## 12-Week System Design & SWE Mastery Syllabus

| Weeks | Focus Area | Anchor Readings (`01_readings/`) | Recitation & HackerRank SWE Drill | Capstone / Public Output |
| :-: | :--- | :--- | :--- | :--- |
| **1–2** | **Fundamentals, Capacity Math & APIs** | Alex Xu Vol 1 (Ch. 1–6), *High Performance Browser Networking* | Back-of-the-envelope QPS/storage/bandwidth math + HackerRank REST/Rate-Limiter challenges | RFC #1: Distributed Rate Limiter (Token Bucket + Redis Lua) |
| **3–4** | **Storage, Replication & Transactions** | *DDIA* (Ch. 5–7), *High Performance MySQL*, *MySQL Concurrency* | Isolation anomaly drills + HackerRank Advanced SQL & schema indexing challenges | Lab S01: Reproducing Write Skew & Lost Updates |
| **5–6** | **Consensus, Partitioning & Global Scale** | *DDIA* (Ch. 8–9), *Spanner*, *Think Distributed Systems* | Split-brain, fencing tokens, consistent hashing whiteboard drills | RFC #2: Globally Distributed Payment Ledger (Idempotency + Double-Entry) |
| **7–8** | **Streaming, Queues & Search** | *Streaming Systems*, *Elasticsearch in Action*, Alex Xu Vol 2 | Backpressure, DLQs, inverted indexes, inverted-index vs LSM trade-offs | Lab S02: Watermarked Streaming Aggregator + Webhook Fan-out |
| **9–10** | **Production Survivability, Testing & Multi-Tenant SaaS** | *Release It!* (Circuit Breakers, Bulkheads, Load Shedding), *Building Multi-Tenant SaaS*, *Unit Testing Principles*, *SWE at Google*, *Legacy Code* | HackerRank SWE refactoring, cascading-failure fault injection & concurrency bug-hunt assessments | Lab S03: Circuit Breaker + Bulkhead Chaos Harness & Zero-Downtime Migration Pattern |
| **11–12** | **Staff-Level Adversarial Simulation** | *System Design & Software Architecture Intensive Interview Workbook* | Full 45-min Staff design mocks + 90-min HackerRank SWE OA sprints | Public GitHub Decore Repo: *"Production System Design & Chaos Blueprints"* |
