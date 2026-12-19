# Transformative Digest: Software Architecture in Practice (SEI Series in Software Engineering) (Len Bass, Paul Clements, Rick Kazman)

- **Canonical Work:** *Software Architecture in Practice (4th Ed.)*: Len Bass, Paul Clements & Rick Kazman (SEI)
- **Track / Course:** `SYS-601`
- **Curricular Role:** SEI canonical quality-attribute scenarios, architectural tactics & ATAM evaluation
- **Format & Scope:** `PDF` · `687 pages` (raw file locally gitignored; never tracked)
- **Public Distribution Notice:** 100% original transformative synthesis & trade-off analysis: zero verbatim excerpts, exercises, or publisher copy.

---

## I. Problem Space (What Breaks Without This)

1. Vague requirements like 'the system must be fast and secure' are untestable and lead to architectures that fail under real failure modes, traffic spikes, or team scaling.

---

## II. Solution Space (Core Mental Models, Mechanisms & Invariants)

1. **Quality Attribute Scenarios & Tactics:** Specify every NFR via a 6-part testable scenario (Source, Stimulus, Artifact, Environment, Response, Response Measure) and map it to concrete architectural tactics (Availability, Modifiability, Performance, Security, Testability).
2. **ATAM (Architecture Tradeoff Analysis Method):** Identify sensitivity points and trade-off points *before* writing code.

---

## III. End-to-End Trade-Off Matrix (Pros, Cons, Failure Modes & Alternatives)

| Dimension / Mechanism | Pros (Where It Shines) | Cons & Blind Spots (Where It Fails) | Alternatives / Complements |
| :--- | :--- | :--- | :--- |
| **Formal SEI Architecture Evaluation (ATAM/ADD)** | Surfaces lethal architectural risks cheaply before implementation. | Can feel heavy/waterfall if applied rigidly to small agile features. | Use lightweight 6-part Quality Attribute Scenarios inside 1-page RFCs/ADRs. |

---

## IV. Non-Verbatim Thematic Mastery Map

*(Pretest-First: Before starting each unit, write 2 falsifiable questions it must answer. Check off only after closed-book Feynman recall.)*

- [ ] **Unit 01 , ** Quality Attribute Scenarios (6-Part Specification)
- [ ] **Unit 02 , ** Availability & Fault-Tolerance Tactics (Detect, Recover, Prevent)
- [ ] **Unit 03 , ** Performance & Latency Tactics (Resource Demand & Management)
- [ ] **Unit 04 , ** Modifiability, Security, Interoperability & Testability Tactics
- [ ] **Unit 05 , ** Attribute-Driven Design (ADD) & ATAM Trade-Off Analysis
- [ ] **Unit 06 , ** Architecture Documentation, Views & Technical Debt Economics

---

## V. Adversarial Oral Defense & FSRS Active-Recall Cards

<!-- Q: What is the difference between a 'Sensitivity Point' and a 'Trade-off Point' in ATAM? -->
<!-- A: A Sensitivity Point is an architectural property critical to achieving a single quality attribute (e.g., encryption key length for security); a Trade-off Point affects *multiple* attributes in opposite directions (e.g., adding replication improves availability but worsens write latency and cost). -->

---

## VI. Personal Feynman Synthesis & Field Notes
*(Add your own closed-book invariants, production benchmarks, or extra `<!-- Q: ... --><!-- A: ... -->` cards below, then run `make sync`.)*
