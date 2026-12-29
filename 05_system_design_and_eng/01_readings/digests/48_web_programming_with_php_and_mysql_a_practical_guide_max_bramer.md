# Reading Guide: Web Programming with PHP and MySQL A Practical Guide (Max Bramer)

- **Work:** *Web Programming with PHP and MySQL: A Practical Guide*: Max Bramer
- **Track / Course:** `DBS-701 / SYS-601`
- **Why it is on the list:** Foundational HTTP request-response lifecycle, relational CRUD & server-side mechanics
- **Format & Scope:** `PDF` · `435 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. High-level frameworks hide raw HTTP mechanics, session cookies, and SQL execution: leaving engineers helpless when debugging headers, encodings, or query failures.

---

## 2. Main ideas

1. **First-Principles Web Mechanics:** Ground web development in raw HTTP GET/POST semantics, relational SQL queries, parameterized statements, and explicit session/cookie state management.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Raw PHP + MySQL First-Principles Learning** | Demystifies HTTP, cookies, and SQL without framework magic. | Production apps built without modern routing, DI, CSRF tokens, and ORM/query builders invite security regressions. | Use for mental-model clarity; build production systems on hardened modern frameworks. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** HTTP Request/Response Lifecycle, Forms & Headers
- [ ] **02.** Relational Schema Basics & Parameterized SQL Queries
- [ ] **03.** Sessions, Cookies & State Across Stateless HTTP
- [ ] **04.** Input Validation & Web Security Fundamentals

---

## 5. Recall questions

<!-- Q: Why do parameterized SQL statements (prepared statements) neutralize SQL Injection? -->
<!-- A: They transmit the SQL query structure and user-supplied data parameters separately to the database parser, making it impossible for user input characters to alter the query's AST. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
