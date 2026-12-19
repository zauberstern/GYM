# Transformative Digest: Python Microservices Development Build, test, deploy, and scale microservices in Python (Tarek Ziadé)

- **Canonical Work:** *Python Microservices Development*: Tarek Ziadé / Simon Harrison
- **Track / Course:** `SYS-601`
- **Curricular Role:** Service boundaries, async Python APIs, container packaging & observability
- **Format & Scope:** `PDF` · `333 pages` (raw file locally gitignored; never tracked)
- **Public Distribution Notice:** 100% original transformative synthesis & trade-off analysis: zero verbatim excerpts, exercises, or publisher copy.

---

## I. Problem Space (What Breaks Without This)

1. Splitting a Python monolith prematurely into microservices trades in-process function calls for network latency, distributed tracing blind spots, version skew, and deployment fragility.

---

## II. Solution Space (Core Mental Models, Mechanisms & Invariants)

1. **Pragmatic Microservice Boundaries:** Design contract-first HTTP/gRPC APIs, isolate per-service databases, propagate correlation IDs/OpenTelemetry traces, enforce timeouts + retries with exponential backoff, and automate containerized CI/CD.

---

## III. End-to-End Trade-Off Matrix (Pros, Cons, Failure Modes & Alternatives)

| Dimension / Mechanism | Pros (Where It Shines) | Cons & Blind Spots (Where It Fails) | Alternatives / Complements |
| :--- | :--- | :--- | :--- |
| **Microservices vs. Modular Monolith** | Independent scaling, fault isolation, and team autonomy. | Network serialization overhead, distributed transaction complexity, and operational tax. | Default to a Modular Monolith; extract a microservice only for distinct scaling, security, or team-autonomy needs. |

---

## IV. Non-Verbatim Thematic Mastery Map

*(Pretest-First: Before starting each unit, write 2 falsifiable questions it must answer. Check off only after closed-book Feynman recall.)*

- [ ] **Unit 01 , ** Service Decomposition & Contract-First API Design
- [ ] **Unit 02 , ** Async Python Services (FastAPI/ASGI) & Data Validation
- [ ] **Unit 03 , ** Inter-Service Communication: REST, gRPC & Message Brokers
- [ ] **Unit 04 , ** Resilience: Timeouts, Circuit Breakers & Idempotency Keys
- [ ] **Unit 05 , ** Containerization, Structured Logging & Distributed Tracing

---

## V. Adversarial Oral Defense & FSRS Active-Recall Cards

<!-- Q: Why must every retried mutating RPC between microservices carry an Idempotency Key? -->
<!-- A: If a network timeout occurs *after* the server committed the write but *before* the client received the response, a blind retry will execute the mutation twice (e.g., double-charging a card) unless deduplicated via a persisted idempotency key. -->

---

## VI. Personal Feynman Synthesis & Field Notes
*(Add your own closed-book invariants, production benchmarks, or extra `<!-- Q: ... --><!-- A: ... -->` cards below, then run `make sync`.)*
