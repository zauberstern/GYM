# Reading Guide: Cloud Application Architecture Patterns Designing, Building, and Modernizing for the Cloud (Kyle Brown, Bobby Woolf, Joseph Yoder)

- **Work:** *Cloud Application Architecture Patterns*: Kyle Brown, Bobby Woolf & Joseph Yoder
- **Track / Course:** `SYS-601`
- **Why it is on the list:** Cloud-native modernization, strangler-fig migration & distributed resilience patterns
- **Format & Scope:** `PDF` · `650 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Lift-and-shift migrations move monolithic bottlenecks onto cloud VMs without gaining elasticity, resilience, or cost efficiency: while big-bang rewrites stall for years and fail in cutover.

---

## 2. Main ideas

1. **Incremental Modernization:** Apply Strangler Fig, Anti-Corruption Layer (ACL), and Branch-by-Abstraction to peel bounded capabilities off legacy monoliths safely.
2. **Cloud-Native Operational Patterns:** Twelve-Factor externalized config, health/readiness probes, Sidecar/Ambassador proxies, Circuit Breakers, Bulkheads, and Saga/Outbox patterns for distributed state.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Strangler Fig Migration** | Delivers incremental business value with low rollback risk. | Requires maintaining dual-write/sync bridges and routing layers during the transition window. | Clean greenfield rebuild only when legacy domain is small and decoupled. |
| **Event-Driven Choreography vs. Orchestration** | Loose coupling between producers and consumers. | Harder to trace global workflow state and debug silent dead-letter drops. | Explicit Saga Orchestrator (Temporal / Step Functions) for multi-step financial flows. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Cloud-Native Foundations & Twelve-Factor Discipline
- [ ] **02.** Legacy Modernization: Strangler Fig & Anti-Corruption Layers
- [ ] **03.** Stateless Compute, Auto-Scaling & Ephemeral Infrastructure
- [ ] **04.** Resilience Patterns: Circuit Breaker, Bulkhead, Retry with Jitter
- [ ] **05.** Distributed State: Transactional Outbox, CQRS & Sagas
- [ ] **06.** Observability: Structured Logs, Distributed Tracing & SLOs

---

## 5. Recall questions

<!-- Q: What failure mode does the Transactional Outbox pattern solve? -->
<!-- A: It solves the dual-write problem where a service commits to its local database and then crashes before publishing the corresponding event to Kafka/SQS, by writing both state and outbox event in one local ACID transaction and relaying asynchronously. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
