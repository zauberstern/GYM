# Transformative Digest: Dependency Injection Principles, Practices, and Patterns (Mark Seemann, Steven van Deursen)

- **Canonical Work:** *Dependency Injection: Principles, Practices, and Patterns*: Mark Seemann & Steven van Deursen
- **Track / Course:** `SYS-601`
- **Curricular Role:** Inversion of Control, Composition Root & testable modular architecture
- **Format & Scope:** `PDF` · `562 pages` (raw file locally gitignored; never tracked)
- **Public Distribution Notice:** 100% original transformative synthesis & trade-off analysis: zero verbatim excerpts, exercises, or publisher copy.

---

## I. Problem Space (What Breaks Without This)

1. Hard-coding `new ConcreteDependency()` or global singletons/Service Locators inside business logic tightly couples modules to databases, clocks, and networks: making deterministic unit testing impossible and refactoring perilous.

---

## II. Solution Space (Core Mental Models, Mechanisms & Invariants)

1. **Constructor Injection + Composition Root:** Declare volatile dependencies explicitly in constructors and wire the entire object graph once at the application entry point (Composition Root).
2. **Pure DI vs. DI Containers:** Understand lifetimes (Transient, Scoped, Singleton) and prevent Captive Dependencies (a Singleton holding a Scoped DB connection).

---

## III. End-to-End Trade-Off Matrix (Pros, Cons, Failure Modes & Alternatives)

| Dimension / Mechanism | Pros (Where It Shines) | Cons & Blind Spots (Where It Fails) | Alternatives / Complements |
| :--- | :--- | :--- | :--- |
| **Pure DI (Manual Composition Root)** | Compile-time safety, zero reflection magic, trivial stack traces. | Verbose wiring in massive apps with hundreds of graphs. | Compile-time DI generators or lightweight containers scoped strictly to the Composition Root. |
| **Service Locator Anti-Pattern** | Quick to drop into legacy code. | Hides class dependencies behind a global lookup, causing runtime failures instead of compile-time errors. | Explicit Constructor Injection. |

---

## IV. Non-Verbatim Thematic Mastery Map

*(Pretest-First: Before starting each unit, write 2 falsifiable questions it must answer. Check off only after closed-book Feynman recall.)*

- [ ] **Unit 01 , ** Volatile vs. Stable Dependencies & Loose Coupling
- [ ] **Unit 02 , ** Constructor, Method & Property Injection Patterns
- [ ] **Unit 03 , ** The Composition Root & Object Lifetime Management
- [ ] **Unit 04 , ** DI Anti-Patterns: Service Locator, Control Freak & Captive Dependencies
- [ ] **Unit 05 , ** Interception, Decorators & Cross-Cutting Concerns

---

## V. Adversarial Oral Defense & FSRS Active-Recall Cards

<!-- Q: What is a Captive Dependency bug in Dependency Injection? -->
<!-- A: It occurs when a longer-lived component (e.g., a Singleton) captures and holds a shorter-lived dependency (e.g., a per-request Scoped database session), causing stale state, thread-safety races, or disposed-object crashes. -->

---

## VI. Personal Feynman Synthesis & Field Notes
*(Add your own closed-book invariants, production benchmarks, or extra `<!-- Q: ... --><!-- A: ... -->` cards below, then run `make sync`.)*
