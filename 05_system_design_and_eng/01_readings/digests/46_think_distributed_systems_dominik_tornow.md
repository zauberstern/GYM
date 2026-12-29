# Reading Guide: Think Distributed Systems (Dominik Tornow)

- **Work:** *Think Distributed Systems*: Dominik Tornow
- **Track / Course:** `SYS-601`
- **Why it is on the list:** Formal mental models of failure, partial execution, durable execution & consensus
- **Format & Scope:** `PDF` · `194 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Distributed systems feel chaotic when reasoned about informally via happy-path sequence diagrams; real bugs hide in crash-recovery interleavings, duplicate deliveries, and ambiguous timeouts.

---

## 2. Main ideas

1. **First-Principles Formal Models:** Model systems explicitly as state machines communicating over asynchronous unreliable channels; master Safety vs. Liveness, At-Least-Once + Idempotency, Durable Execution (workflows), and Replicated State Machines.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Durable Execution Engines (Temporal / Restate) vs. Ad-Hoc Queues** | Eliminates hand-rolled retry/state-machine glue and survives arbitrary process crashes seamlessly. | Requires deterministic workflow replay rules and adds an orchestration cluster dependency. | Use Durable Execution for multi-step sagas/payments; simple stateless queues for independent fire-and-forget jobs. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Partial Failure, Asynchronous Networks & Indistinguishable Timeouts
- [ ] **02.** Safety vs. Liveness Properties & Formal Invariants
- [ ] **03.** Delivery Semantics: At-Most-Once, At-Least-Once & Effectively-Once
- [ ] **04.** Crash-Recovery, Write-Ahead Logging & Durable Execution
- [ ] **05.** Replication, Consensus & Distributed State Machines

---

## 5. Recall questions

<!-- Q: Why is 'Exactly-Once Delivery' over an asynchronous network mathematically impossible, and how do real systems achieve 'Effectively-Once Processing'? -->
<!-- A: A sender cannot distinguish a lost request from a lost acknowledgment after a timeout, so retries are mandatory (at-least-once). Systems achieve effectively-once *effects* by pairing at-least-once delivery with idempotent, deduplicated state transitions. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
