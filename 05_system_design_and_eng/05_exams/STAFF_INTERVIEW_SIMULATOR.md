# 🎤 Staff-Level System Design & Coding Mock Simulator

Simulate full 45–60 minute interviews with Jarvis acting as a skeptical Staff/Principal interviewer probing **CAP trade-offs, tail latency (`p99`), schema evolution, and blast-radius containment**.

| Mock # | Date | Prompt | Clarifying / Math | Data Model | Failure Modes | Verdict |
| :-: | :--- | :--- | :---: | :---: | :---: | :--- |
| 1 | `YYYY-MM-DD` | *Global Payment Ledger* | — | — | — | `PENDING` |
| 2 | `YYYY-MM-DD` | *Distributed Job Scheduler* | — | — | — | `PENDING` |

---

## High-Credibility Practical Chaos & Incident Exams (*Release It!* + *Systems Performance*)

> **Why this adds 10× credibility over whiteboards alone:** Anyone can draw boxes on Excalidraw; Staff/Principal hiring committees melt when you show a runnable fault-injection harness + flame graph proving survivability.

| Practical Exam | Duration | Adversarial Fault Injection / Task | Hard Pass Condition |
| :--- | :-: | :--- | :--- |
| **EX-SYS-CHAOS-01: Cascading-Failure GameDay** | `90 min` | Inject `500ms` latency + `10%` packet drop into a downstream dependency under `2,000 QPS` load (*Release It!*). Implement Circuit Breaker + Bulkhead + Load Shedding + Retry Budget. | Core checkout p99 `< 150ms`, `0` thread-pool exhaustion, `0` retry storms. |
| **EX-SYS-PERF-02: USE Method & Flame-Graph Postmortem** | `90 min` | Diagnose an unknown p99 latency cliff (`12ms → 1.4s`) on a multi-service stack using Brendan Gregg's USE Method + On/Off-CPU Flame Graphs; publish a blameless Staff-grade Postmortem RFC. | Root cause mathematically proved + `>= 5×` p99 recovery verified by load test. |
