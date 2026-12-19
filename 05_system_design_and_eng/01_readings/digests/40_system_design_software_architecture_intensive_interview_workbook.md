# Transformative Digest: System Design & Software Architecture Intensive Interview Workbook

- **Canonical Work:** *System Design & Software Architecture Intensive Interview Workbook*: System Design Interview Drill Compendium
- **Track / Course:** `SYS-601`
- **Curricular Role:** Timed 45-minute architecture whiteboard structure & capacity-math drills
- **Format & Scope:** `PDF` · `3 pages` (raw file locally gitignored; never tracked)
- **Public Distribution Notice:** 100% original transformative synthesis & trade-off analysis: zero verbatim excerpts, exercises, or publisher copy.

---

## I. Problem Space (What Breaks Without This)

1. Engineers with strong production experience still fail staff-level system design interviews because they dive into database schemas before scoping requirements, traffic math, and bottleneck trade-offs.

---

## II. Solution Space (Core Mental Models, Mechanisms & Invariants)

1. **4-Phase Whiteboard Protocol:** (1) Functional + Non-Functional Requirements (5 min) → (2) Back-of-the-Envelope QPS/Storage/Bandwidth Math (5 min) → (3) High-Level API & Data Flow (10 min) → (4) Deep-Dive Bottlenecks, Failure Modes & Trade-Offs (25 min).

---

## III. End-to-End Trade-Off Matrix (Pros, Cons, Failure Modes & Alternatives)

| Dimension / Mechanism | Pros (Where It Shines) | Cons & Blind Spots (Where It Fails) | Alternatives / Complements |
| :--- | :--- | :--- | :--- |
| **Structured Interview Drill Framework** | Prevents meandering and ensures bottleneck/failure-mode coverage under 45-min time pressure. | Can sound robotic if recited mechanically without adapting to the specific system's hardest invariant. | Anchor every drill on the 1–2 hardest invariants (consistency, tail latency, hot partitions). |

---

## IV. Non-Verbatim Thematic Mastery Map

*(Pretest-First: Before starting each unit, write 2 falsifiable questions it must answer. Check off only after closed-book Feynman recall.)*

- [ ] **Unit 01 , ** Requirements Scoping & Hard-Invariant Identification
- [ ] **Unit 02 , ** Back-of-the-Envelope Capacity & Bandwidth Estimation
- [ ] **Unit 03 , ** API Design, Data Modeling & Partitioning Choices
- [ ] **Unit 04 , ** Deep-Dive Failure Modes, Hot-Key Mitigation & Trade-Off Defense

---

## V. Adversarial Oral Defense & FSRS Active-Recall Cards

<!-- Q: What single mistake most commonly fails senior engineers in a 45-minute System Design interview? -->
<!-- A: Jumping straight into drawing generic boxes (LB → App → DB → Redis) without quantifying scale, identifying the single hardest bottleneck (e.g., celebrity fan-out or double-spend), or defending concrete trade-offs. -->

---

## VI. Personal Feynman Synthesis & Field Notes
*(Add your own closed-book invariants, production benchmarks, or extra `<!-- Q: ... --><!-- A: ... -->` cards below, then run `make sync`.)*
