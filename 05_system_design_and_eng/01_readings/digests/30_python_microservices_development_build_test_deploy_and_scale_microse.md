# Reading Guide: Python Microservices Development Build, test, deploy, and scale microservices in Python (Tarek Ziadé)

- **Work:** *Python Microservices Development*: Tarek Ziadé / Simon Harrison
- **Track / Course:** `SYS-601`
- **Why it is on the list:** Service boundaries, async Python APIs, container packaging & observability
- **Format & Scope:** `PDF` · `333 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Splitting a Python monolith prematurely into microservices trades in-process function calls for network latency, distributed tracing blind spots, version skew, and deployment fragility.

---

## 2. Main ideas

1. **Pragmatic Microservice Boundaries:** Design contract-first HTTP/gRPC APIs, isolate per-service databases, propagate correlation IDs/OpenTelemetry traces, enforce timeouts + retries with exponential backoff, and automate containerized CI/CD.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Microservices vs. Modular Monolith** | Independent scaling, fault isolation, and team autonomy. | Network serialization overhead, distributed transaction complexity, and operational tax. | Default to a Modular Monolith; extract a microservice only for distinct scaling, security, or team-autonomy needs. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Service Decomposition & Contract-First API Design
- [ ] **02.** Async Python Services (FastAPI/ASGI) & Data Validation
- [ ] **03.** Inter-Service Communication: REST, gRPC & Message Brokers
- [ ] **04.** Resilience: Timeouts, Circuit Breakers & Idempotency Keys
- [ ] **05.** Containerization, Structured Logging & Distributed Tracing

---

## 5. Recall questions

<!-- Q: Why must every retried mutating RPC between microservices carry an Idempotency Key? -->
<!-- A: If a network timeout occurs *after* the server committed the write but *before* the client received the response, a blind retry will execute the mutation twice (e.g., double-charging a card) unless deduplicated via a persisted idempotency key. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
