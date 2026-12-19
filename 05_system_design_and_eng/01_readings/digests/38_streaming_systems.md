# Transformative Digest: Streaming Systems

- **Canonical Work:** *Streaming Systems: The What, Where, When, and How of Large-Scale Data Processing*: Tyler Akidau, Slava Chernyak & Reuven Lax
- **Track / Course:** `DBS-701 / SYS-601`
- **Curricular Role:** Canonical unified batch/stream model: Event Time, Watermarks, Windows & Triggers
- **Format & Scope:** `PDF` · `351 pages` (raw file locally gitignored; never tracked)
- **Public Distribution Notice:** 100% original transformative synthesis & trade-off analysis: zero verbatim excerpts, exercises, or publisher copy.

---

## I. Problem Space (What Breaks Without This)

1. Real-world event streams arrive out-of-order and late (mobile offline buffering, network retries). Processing solely by ingestion/processing time corrupts aggregations, while Lambda Architectures force teams to maintain two duplicate codebases (batch + speed).

---

## II. Solution Space (Core Mental Models, Mechanisms & Invariants)

1. **The Four Questions Model:** Decouple *What* (transformations), *Where* (event-time windows: Fixed, Sliding, Session), *When* (Watermarks + Triggers), and *How* (Accumulating vs. Retracting refinements): unifying batch as a special case of bounded streaming.

---

## III. End-to-End Trade-Off Matrix (Pros, Cons, Failure Modes & Alternatives)

| Dimension / Mechanism | Pros (Where It Shines) | Cons & Blind Spots (Where It Fails) | Alternatives / Complements |
| :--- | :--- | :--- | :--- |
| **Event-Time Watermarks + Late-Data Triggers** | Produces correct, deterministic analytics even under out-of-order mobile/IoT streams. | Heuristic watermarks force an explicit completeness-vs-latency trade-off and require stateful checkpointing (Flink/Beam). | Simple batch micro-windows when 15–60 minute latency is acceptable and operational simplicity dominates. |

---

## IV. Non-Verbatim Thematic Mastery Map

*(Pretest-First: Before starting each unit, write 2 falsifiable questions it must answer. Check off only after closed-book Feynman recall.)*

- [ ] **Unit 01 , ** Event Time vs. Processing Time Skew
- [ ] **Unit 02 , ** Windowing Models: Fixed, Sliding & Dynamic Session Windows
- [ ] **Unit 03 , ** Watermarks: Heuristic vs. Perfect Completeness Bounds
- [ ] **Unit 04 , ** Triggers, Accumulation Modes & Late-Data Retractions
- [ ] **Unit 05 , ** Exactly-Once State, Streams-and-Tables Duality & Persistent Joins

---

## V. Adversarial Oral Defense & FSRS Active-Recall Cards

<!-- Q: Explain the difference between Event Time and Processing Time, and what a Watermark guarantees. -->
<!-- A: Event Time is when an event actually occurred at the source; Processing Time is when the pipeline observes it. A Watermark `W(t)` asserts the system's belief that no more events with Event Time `< t` will arrive, enabling window closure. -->

---

## VI. Personal Feynman Synthesis & Field Notes
*(Add your own closed-book invariants, production benchmarks, or extra `<!-- Q: ... --><!-- A: ... -->` cards below, then run `make sync`.)*
