# Transformative Digest: PHP Programming in the AI Era (Doug Bierer, Rainier Sarabia)

- **Canonical Work:** *PHP Programming in the AI Era*: Doug Bierer & Rainier Sarabia
- **Track / Course:** `SYS-601`
- **Curricular Role:** AI-assisted PHP workflows, LLM API integration & verification discipline
- **Format & Scope:** `EPUB` · `69 EPUB spine items` (raw file locally gitignored; never tracked)
- **Public Distribution Notice:** 100% original transformative synthesis & trade-off analysis: zero verbatim excerpts, exercises, or publisher copy.

---

## I. Problem Space (What Breaks Without This)

1. Integrating LLMs into web backends introduces non-deterministic latency, prompt-injection attacks, token-budget blowups, and subtle hallucinated code defects when AI output is accepted unverified.

---

## II. Solution Space (Core Mental Models, Mechanisms & Invariants)

1. **Structured AI Integration:** Treat LLM calls as untrusted, high-latency external I/O: isolate behind async queues/streaming, enforce strict JSON schema validation, cap token budgets, and verify AI-assisted code with static analysis + automated tests.

---

## III. End-to-End Trade-Off Matrix (Pros, Cons, Failure Modes & Alternatives)

| Dimension / Mechanism | Pros (Where It Shines) | Cons & Blind Spots (Where It Fails) | Alternatives / Complements |
| :--- | :--- | :--- | :--- |
| **Synchronous LLM Calls in PHP-FPM vs. Async Queue Workers** | Synchronous calls are simple to prototype. | Tie up PHP-FPM worker pools for 5–30 seconds per request, causing cascading 504 timeouts under modest traffic. | Offload LLM inference to background workers + SSE/WebSocket streaming. |

---

## IV. Non-Verbatim Thematic Mastery Map

*(Pretest-First: Before starting each unit, write 2 falsifiable questions it must answer. Check off only after closed-book Feynman recall.)*

- [ ] **Unit 01 , ** PHP 8 Modern Architecture for AI-Backed Services
- [ ] **Unit 02 , ** LLM API Integration, Structured Outputs & Streaming
- [ ] **Unit 03 , ** Prompt Injection Defense, Rate Limiting & Cost Controls
- [ ] **Unit 04 , ** Verification Discipline: Testing & Auditing AI-Generated Code

---

## V. Adversarial Oral Defense & FSRS Active-Recall Cards

<!-- Q: Why can calling an LLM synchronously inside PHP-FPM rapidly take down an entire web application? -->
<!-- A: PHP-FPM has a fixed pool of synchronous worker processes; if each LLM request holds a worker open for 10+ seconds, even modest concurrency exhausts all workers and starves health checks and normal endpoints. -->

---

## VI. Personal Feynman Synthesis & Field Notes
*(Add your own closed-book invariants, production benchmarks, or extra `<!-- Q: ... --><!-- A: ... -->` cards below, then run `make sync`.)*
