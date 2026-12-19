# Transformative Digest: Think Distributed Systems (Dominik Tornow)

- **Canonical Work:** *Think Distributed Systems*: Dominik Tornow
- **Track / Course:** `SYS-601`
- **Curricular Role:** Formal mental models of failure, partial execution, durable execution & consensus
- **Format & Scope:** `PDF` · `194 pages` (raw file locally gitignored; never tracked)
- **Public Distribution Notice:** 100% original transformative synthesis & trade-off analysis: zero verbatim excerpts, exercises, or publisher copy.

---

## I. Problem Space (What Breaks Without This)

1. Distributed systems feel chaotic when reasoned about informally via happy-path sequence diagrams; real bugs hide in crash-recovery interleavings, duplicate deliveries, and ambiguous timeouts.

---

## II. Solution Space (Core Mental Models, Mechanisms & Invariants)

1. **First-Principles Formal Models:** Model systems explicitly as state machines communicating over asynchronous unreliable channels; master Safety vs. Liveness, At-Least-Once + Idempotency, Durable Execution (workflows), and Replicated State Machines.

---

## III. End-to-End Trade-Off Matrix (Pros, Cons, Failure Modes & Alternatives)

| Dimension / Mechanism | Pros (Where It Shines) | Cons & Blind Spots (Where It Fails) | Alternatives / Complements |
| :--- | :--- | :--- | :--- |
| **Durable Execution Engines (Temporal / Restate) vs. Ad-Hoc Queues** | Eliminates hand-rolled retry/state-machine glue and survives arbitrary process crashes seamlessly. | Requires deterministic workflow replay rules and adds an orchestration cluster dependency. | Use Durable Execution for multi-step sagas/payments; simple stateless queues for independent fire-and-forget jobs. |

---

## IV. Non-Verbatim Thematic Mastery Map

*(Pretest-First: Before starting each unit, write 2 falsifiable questions it must answer. Check off only after closed-book Feynman recall.)*

- [ ] **Unit 01 , ** Partial Failure, Asynchronous Networks & Indistinguishable Timeouts
- [ ] **Unit 02 , ** Safety vs. Liveness Properties & Formal Invariants
- [ ] **Unit 03 , ** Delivery Semantics: At-Most-Once, At-Least-Once & Effectively-Once
- [ ] **Unit 04 , ** Crash-Recovery, Write-Ahead Logging & Durable Execution
- [ ] **Unit 05 , ** Replication, Consensus & Distributed State Machines

---

## V. Adversarial Oral Defense & FSRS Active-Recall Cards

<!-- Q: Why is 'Exactly-Once Delivery' over an asynchronous network mathematically impossible, and how do real systems achieve 'Effectively-Once Processing'? -->
<!-- A: A sender cannot distinguish a lost request from a lost acknowledgment after a timeout, so retries are mandatory (at-least-once). Systems achieve effectively-once *effects* by pairing at-least-once delivery with idempotent, deduplicated state transitions. -->

---

## VI. Personal Feynman Synthesis & Field Notes
*(Add your own closed-book invariants, production benchmarks, or extra `<!-- Q: ... --><!-- A: ... -->` cards below, then run `make sync`.)*
