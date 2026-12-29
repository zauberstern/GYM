# Reading Guide: Practical TLA+ Planning Driven Development (Hillel Wayne)

- **Work:** *Practical TLA+: Planning Driven Development*: Hillel Wayne
- **Track / Course:** `DBS-701 / SYS-601`
- **Why it is on the list:** Formal specification & TLC exhaustive model checking for concurrency, Raft & MVCC protocols
- **Format & Scope:** `PDF` · `234 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Subtle distributed-systems and concurrency bugs (lost locks, split-brain leader leases, MVCC write skew, livelocks) occur only on 1-in-10,000,000 interleavings that unit tests never hit until production data is corrupted.

---

## 2. Main ideas

1. **Design-Time Exhaustive Model Checking:** Express state machines in PlusCal / TLA+ (`Init`, `Next`, temporal invariants `[]Safety`, liveness `<>Termination` under weak/strong fairness) and run the TLC model checker to explore *every* reachable interleaving before writing Rust/Go implementation code.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **TLA+ Formal Specification Before Coding** | Catches lethal protocol flaws in hours instead of months of production debugging; massive credibility signal at AWS, Datadog, CockroachDB, and Quant shops. | State-space explosion requires careful abstraction (small symmetry sets of 2–3 nodes); verifies the *design*, not typos in the final Rust implementation. | Specify the core protocol (Raft election, 2PC, lock manager) in TLA+, then pair with deterministic simulation testing (FoundationDB/MadSim style) in Rust. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** State Machines, Sets, Functions & PlusCal Syntax
- [ ] **02.** Invariants (Safety) vs. Temporal Properties (Liveness & Fairness)
- [ ] **03.** Modeling Concurrency, Message Loss, Duplication & Node Crashes
- [ ] **04.** Taming State-Space Explosion with Symmetry Sets & Abstraction
- [ ] **05.** Capstone Gate: TLA+ Spec for `DBS-701` Raft / MVCC Protocol

---

## 5. Recall questions

<!-- Q: Why do you need Fairness assumptions (`WF` / `SF`) in TLA+ to verify Liveness properties, but NOT Safety properties? -->
<!-- A: A Safety property ('nothing bad ever happens') is violated by a finite bad trace; a Liveness property ('something good eventually happens') can be trivially violated by infinite stuttering (the scheduler never stepping a process) unless Weak or Strong Fairness guarantees enabled actions eventually execute. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
