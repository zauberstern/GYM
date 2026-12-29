# Reading Guide: Software Architecture in Practice (SEI Series in Software Engineering) (Len Bass, Paul Clements, Rick Kazman)

- **Work:** *Software Architecture in Practice (4th Ed.)*: Len Bass, Paul Clements & Rick Kazman (SEI)
- **Track / Course:** `SYS-601`
- **Why it is on the list:** SEI canonical quality-attribute scenarios, architectural tactics & ATAM evaluation
- **Format & Scope:** `PDF` · `687 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Vague requirements like 'the system must be fast and secure' are untestable and lead to architectures that fail under real failure modes, traffic spikes, or team scaling.

---

## 2. Main ideas

1. **Quality Attribute Scenarios & Tactics:** Specify every NFR via a 6-part testable scenario (Source, Stimulus, Artifact, Environment, Response, Response Measure) and map it to concrete architectural tactics (Availability, Modifiability, Performance, Security, Testability).
2. **ATAM (Architecture Tradeoff Analysis Method):** Identify sensitivity points and trade-off points *before* writing code.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Formal SEI Architecture Evaluation (ATAM/ADD)** | Surfaces lethal architectural risks cheaply before implementation. | Can feel heavy/waterfall if applied rigidly to small agile features. | Use lightweight 6-part Quality Attribute Scenarios inside 1-page RFCs/ADRs. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Quality Attribute Scenarios (6-Part Specification)
- [ ] **02.** Availability & Fault-Tolerance Tactics (Detect, Recover, Prevent)
- [ ] **03.** Performance & Latency Tactics (Resource Demand & Management)
- [ ] **04.** Modifiability, Security, Interoperability & Testability Tactics
- [ ] **05.** Attribute-Driven Design (ADD) & ATAM Trade-Off Analysis
- [ ] **06.** Architecture Documentation, Views & Technical Debt Economics

---

## 5. Recall questions

<!-- Q: What is the difference between a 'Sensitivity Point' and a 'Trade-off Point' in ATAM? -->
<!-- A: A Sensitivity Point is an architectural property critical to achieving a single quality attribute (e.g., encryption key length for security); a Trade-off Point affects *multiple* attributes in opposite directions (e.g., adding replication improves availability but worsens write latency and cost). -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
