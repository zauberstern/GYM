# Reading Guide: High Performance Browser Networking What every web developer should know about networking and web performance (Ilya Grigorik)

- **Work:** *High Performance Browser Networking (HPBN)*: Ilya Grigorik
- **Track / Course:** `SYS-601`
- **Why it is on the list:** TCP, TLS, HTTP/2, HTTP/3 (QUIC) & physical-layer latency engineering
- **Format & Scope:** `PDF` · `401 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Application engineers blame database queries while ignoring that TCP 3-way handshakes, TLS negotiation, slow-start congestion windows, and head-of-line blocking add hundreds of milliseconds to every user interaction.

---

## 2. Main ideas

1. **Latency Is Physics, Bandwidth Is Money:** Minimize round-trips via TCP Fast Open, TLS 1.3 (1-RTT/0-RTT), connection reuse, CDN edge termination, and HTTP/3 (QUIC over UDP) to eliminate TCP head-of-line blocking on lossy mobile links.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **HTTP/2 vs. HTTP/3 (QUIC)** | HTTP/2 multiplexes over a single TCP stream; HTTP/3 moves multiplexing to UDP so a single dropped packet doesn't stall unrelated streams. | UDP is occasionally throttled/blocked by legacy corporate firewalls and incurs slightly higher CPU overhead than kernel-offloaded TCP. | Serve HTTP/3 with automatic Alt-Svc fallback to HTTP/2. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Latency vs. Bandwidth Physics & Speed-of-Light Bounds
- [ ] **02.** TCP Internals: 3-Way Handshake, Slow Start & Congestion Control
- [ ] **03.** TLS 1.3 Handshake, Session Resumption & OCSP Stapling
- [ ] **04.** Wireless & Mobile Radio State Machines
- [ ] **05.** HTTP/1.1 → HTTP/2 → HTTP/3 (QUIC) Evolution
- [ ] **06.** WebSockets, Server-Sent Events (SSE) & WebRTC Trade-Offs

---

## 5. Recall questions

<!-- Q: Why does HTTP/2 still suffer from Head-of-Line (HoL) blocking even though it multiplexes streams? -->
<!-- A: HTTP/2 runs over a single TCP connection; if one TCP packet is lost, the OS kernel stalls delivery of all subsequent packets across *all* multiplexed streams until retransmission succeeds. QUIC/HTTP/3 fixes this with independent per-stream delivery over UDP. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
