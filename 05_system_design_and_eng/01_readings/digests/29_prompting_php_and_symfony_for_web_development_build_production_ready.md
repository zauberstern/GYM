# Reading Guide: Prompting PHP and Symfony for Web Development Build Production-Ready Symfony 8 Applications, REST APIs, Doctrine ORM,… (Alexander Yarovoy)

- **Work:** *Prompting PHP and Symfony for Web Development*: Symfony & AI-Assisted Engineering Guide
- **Track / Course:** `SYS-601`
- **Why it is on the list:** Production Symfony 8 architecture, Messenger async flows & spec-driven generation
- **Format & Scope:** `PDF` · `308 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Vague prompting produces insecure, outdated framework code that ignores Symfony's dependency injection container, Messenger queues, Voter authorization, and Doctrine performance traps (N+1 queries).

---

## 2. Main ideas

1. **Spec-Driven Symfony Engineering:** Anchor every feature in explicit Symfony architectural constraints: DI autowiring, Messenger async transports, Security Voters, Doctrine query profiling, and PHPUnit/WebTestCase verification.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Symfony Full-Stack Components** | Battle-tested DI, Security, Messenger, and HTTP Kernel abstractions. | Steeper initial configuration curve than micro-frameworks. | Use Symfony for long-lived, compliance-heavy backends; micro-frameworks for tiny stateless edge functions. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Symfony HTTP Kernel, Routing & Service Container
- [ ] **02.** Doctrine ORM Hygiene & N+1 Query Elimination
- [ ] **03.** Authentication, Firewalls & Fine-Grained Security Voters
- [ ] **04.** Async Processing with Symfony Messenger & Retry/Failure Transports
- [ ] **05.** Automated Functional Testing & Production Hardening

---

## 5. Recall questions

<!-- Q: What is the Doctrine N+1 query problem and how do you eliminate it in Symfony? -->
<!-- A: Lazy-loading an association inside a loop executes 1 query for the parent list plus N extra queries for each child; eliminate it with explicit DQL `JOIN FETCH`, batch hydration, or dedicated DTO projection queries. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
