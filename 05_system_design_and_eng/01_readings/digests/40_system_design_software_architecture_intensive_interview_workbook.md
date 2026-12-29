# Reading Guide: System Design & Software Architecture Intensive Interview Workbook

- **Work:** *System Design & Software Architecture Intensive Interview Workbook*: System Design Interview Drill Reading List
- **Track / Course:** `SYS-601`
- **Why it is on the list:** Timed 45-minute architecture whiteboard structure & capacity-math drills
- **Format & Scope:** `PDF` · `3 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Engineers with strong production experience still fail senior-level system design interviews because they dive into database schemas before scoping requirements, traffic math, and bottleneck trade-offs.

---

## 2. Main ideas

1. **4-Phase Whiteboard Protocol:** (1) Functional + Non-Functional Requirements (5 min) → (2) Back-of-the-Envelope QPS/Storage/Bandwidth Math (5 min) → (3) High-Level API & Data Flow (10 min) → (4) Deep-Dive Bottlenecks, Failure Modes & Trade-Offs (25 min).

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Structured Interview Drill Framework** | Prevents meandering and ensures bottleneck/failure-mode coverage under 45-min time pressure. | Can sound robotic if recited mechanically without adapting to the specific system's hardest invariant. | Anchor every drill on the 1–2 hardest invariants (consistency, tail latency, hot partitions). |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Requirements Scoping & Hard-Invariant Identification
- [ ] **02.** Back-of-the-Envelope Capacity & Bandwidth Estimation
- [ ] **03.** API Design, Data Modeling & Partitioning Choices
- [ ] **04.** Deep-Dive Failure Modes, Hot-Key Mitigation & Trade-Off Defense

---

## 5. Recall questions

<!-- Q: What single mistake most commonly fails senior engineers in a 45-minute System Design interview? -->
<!-- A: Jumping straight into drawing generic boxes (LB → App → DB → Redis) without quantifying scale, identifying the single hardest bottleneck (e.g., celebrity fan-out or double-spend), or defending concrete trade-offs. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
