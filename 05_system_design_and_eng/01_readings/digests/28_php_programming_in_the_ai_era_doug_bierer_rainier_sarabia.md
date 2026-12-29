# Reading Guide: PHP Programming in the AI Era (Doug Bierer, Rainier Sarabia)

- **Work:** *PHP Programming in the AI Era*: Doug Bierer & Rainier Sarabia
- **Track / Course:** `SYS-601`
- **Why it is on the list:** AI-assisted PHP workflows, LLM API integration & verification discipline
- **Format & Scope:** `EPUB` · `69 EPUB spine items` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Integrating LLMs into web backends introduces non-deterministic latency, prompt-injection attacks, token-budget blowups, and subtle hallucinated code defects when AI output is accepted unverified.

---

## 2. Main ideas

1. **Structured AI Integration:** Treat LLM calls as untrusted, high-latency external I/O: isolate behind async queues/streaming, enforce strict JSON schema validation, cap token budgets, and verify AI-assisted code with static analysis + automated tests.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Synchronous LLM Calls in PHP-FPM vs. Async Queue Workers** | Synchronous calls are simple to prototype. | Tie up PHP-FPM worker pools for 5–30 seconds per request, causing cascading 504 timeouts under modest traffic. | Offload LLM inference to background workers + SSE/WebSocket streaming. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** PHP 8 Modern Architecture for AI-Backed Services
- [ ] **02.** LLM API Integration, Structured Outputs & Streaming
- [ ] **03.** Prompt Injection Defense, Rate Limiting & Cost Controls
- [ ] **04.** Verification Discipline: Testing & Auditing AI-Generated Code

---

## 5. Recall questions

<!-- Q: Why can calling an LLM synchronously inside PHP-FPM rapidly take down an entire web application? -->
<!-- A: PHP-FPM has a fixed pool of synchronous worker processes; if each LLM request holds a worker open for 10+ seconds, even modest concurrency exhausts all workers and starves health checks and normal endpoints. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
