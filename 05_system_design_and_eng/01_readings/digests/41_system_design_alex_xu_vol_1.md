# Reading Guide: System-Design-Alex-Xu-Vol-1

- **Work:** *System Design Interview: An Insider's Guide (Vol. 1)*: Alex Xu
- **Track / Course:** `SYS-601`
- **Why it is on the list:** Canonical foundational system-design case studies & building-block repertoire
- **Format & Scope:** `PDF` · `269 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Translating abstract distributed-systems theory into concrete end-to-end architectures (rate limiters, consistent hashing, ID generators, news feeds, chat, search autocomplete) requires repeatable design patterns.

---

## 2. Main ideas

1. **Building-Block Synthesis:** Master Token Bucket/Sliding Window rate limiting, Consistent Hashing with virtual nodes, Snowflake 64-bit IDs, Fan-out-on-Write vs. Fan-out-on-Read hybrid feeds, WebSocket chat presence, and Trie-based autocomplete.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Fan-Out-on-Write vs. Fan-Out-on-Read (News Feed)** | Fan-out-on-write gives instant O(1) timeline reads. | Explodes write amplification for celebrities with 50M followers (hot-key storm). | Hybrid approach: fan-out-on-write for normal users + fan-out-on-read merged at query time for high-follower accounts. |
| **Visual Case-Study Format (Vol. 1)** | Fastest way to internalize standard interview building blocks. | Glosses over deep consensus, kernel I/O, and production operational failure modes. | Layer DDIA + Spanner + real load-testing benchmarks on top of every case study. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Scaling Zero to Millions & Back-of-the-Envelope Estimation
- [ ] **02.** Rate Limiter, Consistent Hashing & Key-Value Store
- [ ] **03.** Unique ID Generator (Snowflake) & URL Shortener
- [ ] **04.** Web Crawler, Notification System & News Feed
- [ ] **05.** Chat System, Search Autocomplete & Video/Cloud Storage

---

## 5. Recall questions

<!-- Q: Why do production Consistent Hashing rings use Virtual Nodes (vnodes)? -->
<!-- A: With only one point per physical server on the hash ring, key distribution is uneven and a single node failure dumps 100% of its load onto one neighbor. Virtual nodes smooth key variance and spread recovery load across the entire cluster. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
