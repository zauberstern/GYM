# Transformative Digest: Cloud Application Architecture Patterns Designing, Building, and Modernizing for the Cloud (Kyle Brown, Bobby Woolf, Joseph Yoder)

- **Canonical Work:** *Cloud Application Architecture Patterns*: Kyle Brown, Bobby Woolf & Joseph Yoder
- **Track / Course:** `SYS-601`
- **Curricular Role:** Cloud-native modernization, strangler-fig migration & distributed resilience patterns
- **Format & Scope:** `PDF` · `650 pages` (raw file locally gitignored; never tracked)
- **Public Distribution Notice:** 100% original transformative synthesis & trade-off analysis: zero verbatim excerpts, exercises, or publisher copy.

---

## I. Problem Space (What Breaks Without This)

1. Lift-and-shift migrations move monolithic bottlenecks onto cloud VMs without gaining elasticity, resilience, or cost efficiency: while big-bang rewrites stall for years and fail in cutover.

---

## II. Solution Space (Core Mental Models, Mechanisms & Invariants)

1. **Incremental Modernization:** Apply Strangler Fig, Anti-Corruption Layer (ACL), and Branch-by-Abstraction to peel bounded capabilities off legacy monoliths safely.
2. **Cloud-Native Operational Patterns:** Twelve-Factor externalized config, health/readiness probes, Sidecar/Ambassador proxies, Circuit Breakers, Bulkheads, and Saga/Outbox patterns for distributed state.

---

## III. End-to-End Trade-Off Matrix (Pros, Cons, Failure Modes & Alternatives)

| Dimension / Mechanism | Pros (Where It Shines) | Cons & Blind Spots (Where It Fails) | Alternatives / Complements |
| :--- | :--- | :--- | :--- |
| **Strangler Fig Migration** | Delivers incremental business value with low rollback risk. | Requires maintaining dual-write/sync bridges and routing layers during the transition window. | Clean greenfield rebuild only when legacy domain is small and decoupled. |
| **Event-Driven Choreography vs. Orchestration** | Loose coupling between producers and consumers. | Harder to trace global workflow state and debug silent dead-letter drops. | Explicit Saga Orchestrator (Temporal / Step Functions) for multi-step financial flows. |

---

## IV. Non-Verbatim Thematic Mastery Map

*(Pretest-First: Before starting each unit, write 2 falsifiable questions it must answer. Check off only after closed-book Feynman recall.)*

- [ ] **Unit 01 , ** Cloud-Native Foundations & Twelve-Factor Discipline
- [ ] **Unit 02 , ** Legacy Modernization: Strangler Fig & Anti-Corruption Layers
- [ ] **Unit 03 , ** Stateless Compute, Auto-Scaling & Ephemeral Infrastructure
- [ ] **Unit 04 , ** Resilience Patterns: Circuit Breaker, Bulkhead, Retry with Jitter
- [ ] **Unit 05 , ** Distributed State: Transactional Outbox, CQRS & Sagas
- [ ] **Unit 06 , ** Observability: Structured Logs, Distributed Tracing & SLOs

---

## V. Adversarial Oral Defense & FSRS Active-Recall Cards

<!-- Q: What failure mode does the Transactional Outbox pattern solve? -->
<!-- A: It solves the dual-write problem where a service commits to its local database and then crashes before publishing the corresponding event to Kafka/SQS, by writing both state and outbox event in one local ACID transaction and relaying asynchronously. -->

---

## VI. Personal Feynman Synthesis & Field Notes
*(Add your own closed-book invariants, production benchmarks, or extra `<!-- Q: ... --><!-- A: ... -->` cards below, then run `make sync`.)*
