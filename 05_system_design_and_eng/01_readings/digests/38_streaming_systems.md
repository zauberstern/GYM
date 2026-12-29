# Reading Guide: Streaming Systems

- **Work:** *Streaming Systems: The What, Where, When, and How of Large-Scale Data Processing*: Tyler Akidau, Slava Chernyak & Reuven Lax
- **Track / Course:** `DBS-701 / SYS-601`
- **Why it is on the list:** Canonical unified batch/stream model: Event Time, Watermarks, Windows & Triggers
- **Format & Scope:** `PDF` · `351 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Real-world event streams arrive out-of-order and late (mobile offline buffering, network retries). Processing solely by ingestion/processing time corrupts aggregations, while Lambda Architectures force teams to maintain two duplicate codebases (batch + speed).

---

## 2. Main ideas

1. **The Four Questions Model:** Decouple *What* (transformations), *Where* (event-time windows: Fixed, Sliding, Session), *When* (Watermarks + Triggers), and *How* (Accumulating vs. Retracting refinements): unifying batch as a special case of bounded streaming.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Event-Time Watermarks + Late-Data Triggers** | Produces correct, deterministic analytics even under out-of-order mobile/IoT streams. | Heuristic watermarks force an explicit completeness-vs-latency trade-off and require stateful checkpointing (Flink/Beam). | Simple batch micro-windows when 15–60 minute latency is acceptable and operational simplicity dominates. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Event Time vs. Processing Time Skew
- [ ] **02.** Windowing Models: Fixed, Sliding & Dynamic Session Windows
- [ ] **03.** Watermarks: Heuristic vs. Perfect Completeness Bounds
- [ ] **04.** Triggers, Accumulation Modes & Late-Data Retractions
- [ ] **05.** Exactly-Once State, Streams-and-Tables Duality & Persistent Joins

---

## 5. Recall questions

<!-- Q: Explain the difference between Event Time and Processing Time, and what a Watermark guarantees. -->
<!-- A: Event Time is when an event actually occurred at the source; Processing Time is when the pipeline observes it. A Watermark `W(t)` asserts the system's belief that no more events with Event Time `< t` will arrive, enabling window closure. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
