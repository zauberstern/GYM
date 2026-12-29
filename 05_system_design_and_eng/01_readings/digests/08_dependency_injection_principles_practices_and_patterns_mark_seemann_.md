# Reading Guide: Dependency Injection Principles, Practices, and Patterns (Mark Seemann, Steven van Deursen)

- **Work:** *Dependency Injection: Principles, Practices, and Patterns*: Mark Seemann & Steven van Deursen
- **Track / Course:** `SYS-601`
- **Why it is on the list:** Inversion of Control, Composition Root & testable modular architecture
- **Format & Scope:** `PDF` · `562 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Hard-coding `new ConcreteDependency()` or global singletons/Service Locators inside business logic tightly couples modules to databases, clocks, and networks: making deterministic unit testing impossible and refactoring perilous.

---

## 2. Main ideas

1. **Constructor Injection + Composition Root:** Declare volatile dependencies explicitly in constructors and wire the entire object graph once at the application entry point (Composition Root).
2. **Pure DI vs. DI Containers:** Understand lifetimes (Transient, Scoped, Singleton) and prevent Captive Dependencies (a Singleton holding a Scoped DB connection).

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Pure DI (Manual Composition Root)** | Compile-time safety, zero reflection magic, trivial stack traces. | Verbose wiring in massive apps with hundreds of graphs. | Compile-time DI generators or lightweight containers scoped strictly to the Composition Root. |
| **Service Locator Anti-Pattern** | Quick to drop into legacy code. | Hides class dependencies behind a global lookup, causing runtime failures instead of compile-time errors. | Explicit Constructor Injection. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Volatile vs. Stable Dependencies & Loose Coupling
- [ ] **02.** Constructor, Method & Property Injection Patterns
- [ ] **03.** The Composition Root & Object Lifetime Management
- [ ] **04.** DI Anti-Patterns: Service Locator, Control Freak & Captive Dependencies
- [ ] **05.** Interception, Decorators & Cross-Cutting Concerns

---

## 5. Recall questions

<!-- Q: What is a Captive Dependency bug in Dependency Injection? -->
<!-- A: It occurs when a longer-lived component (e.g., a Singleton) captures and holds a shorter-lived dependency (e.g., a per-request Scoped database session), causing stale state, thread-safety races, or disposed-object crashes. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
