# Reading Guide: PHP 8 Objects, Patterns, and Practice Volume 1, Mastering OO Enhancements and Design Patterns, 7th Edition (Matt Zandstra)

- **Work:** *PHP 8 Objects, Patterns, and Practice: Vol. 1 (OO & Design Patterns)*: Matt Zandstra
- **Track / Course:** `SYS-601`
- **Why it is on the list:** Modern PHP 8 object-oriented architecture & GoF enterprise design patterns
- **Format & Scope:** `PDF` · `594 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Procedural PHP scripts and bloated 'active record' controllers tangle business rules with persistence and rendering, making domain evolution expensive.

---

## 2. Main ideas

1. **Modern PHP 8 OO + Patterns:** Apply typed properties, union/intersection types, enums, attributes, and classic patterns (Strategy, Composite, Decorator, Factory, Data Mapper, Unit of Work) strictly where variation demands them.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Enterprise Design Patterns (Data Mapper / Strategy)** | Decouples domain model from database schema and enables polymorphic extension. | Premature pattern application creates indirection layers ('FactoryFactory') for simple CRUD. | Start with clean typed services; introduce patterns only when a concrete axis of variation emerges. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** PHP 8 Type System, Enums, Attributes & Readonly Value Objects
- [ ] **02.** Object Design Principles: Composition over Inheritance & Encapsulation
- [ ] **03.** Creational Patterns: Factory Method, Abstract Factory & DI
- [ ] **04.** Structural & Behavioral Patterns: Composite, Decorator, Strategy, Observer
- [ ] **05.** Enterprise Patterns: Front Controller, Registry & Data Mapper

---

## 5. Recall questions

<!-- Q: When should you prefer the Decorator pattern over subclassing? -->
<!-- A: When you need to combine multiple orthogonal behaviors dynamically at runtime (e.g., logging + caching + retry around a repository) without causing a combinatorial explosion of subclasses. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
