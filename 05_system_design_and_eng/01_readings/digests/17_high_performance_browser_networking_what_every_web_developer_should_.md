# Transformative Digest: High Performance Browser Networking What every web developer should know about networking and web performance (Ilya Grigorik)

- **Canonical Work:** *High Performance Browser Networking (HPBN)*: Ilya Grigorik
- **Track / Course:** `SYS-601`
- **Curricular Role:** TCP, TLS, HTTP/2, HTTP/3 (QUIC) & physical-layer latency engineering
- **Format & Scope:** `PDF` · `401 pages` (raw file locally gitignored; never tracked)
- **Public Distribution Notice:** 100% original transformative synthesis & trade-off analysis: zero verbatim excerpts, exercises, or publisher copy.

---

## I. Problem Space (What Breaks Without This)

1. Application engineers blame database queries while ignoring that TCP 3-way handshakes, TLS negotiation, slow-start congestion windows, and head-of-line blocking add hundreds of milliseconds to every user interaction.

---

## II. Solution Space (Core Mental Models, Mechanisms & Invariants)

1. **Latency Is Physics, Bandwidth Is Money:** Minimize round-trips via TCP Fast Open, TLS 1.3 (1-RTT/0-RTT), connection reuse, CDN edge termination, and HTTP/3 (QUIC over UDP) to eliminate TCP head-of-line blocking on lossy mobile links.

---

## III. End-to-End Trade-Off Matrix (Pros, Cons, Failure Modes & Alternatives)

| Dimension / Mechanism | Pros (Where It Shines) | Cons & Blind Spots (Where It Fails) | Alternatives / Complements |
| :--- | :--- | :--- | :--- |
| **HTTP/2 vs. HTTP/3 (QUIC)** | HTTP/2 multiplexes over a single TCP stream; HTTP/3 moves multiplexing to UDP so a single dropped packet doesn't stall unrelated streams. | UDP is occasionally throttled/blocked by legacy corporate firewalls and incurs slightly higher CPU overhead than kernel-offloaded TCP. | Serve HTTP/3 with automatic Alt-Svc fallback to HTTP/2. |

---

## IV. Non-Verbatim Thematic Mastery Map

*(Pretest-First: Before starting each unit, write 2 falsifiable questions it must answer. Check off only after closed-book Feynman recall.)*

- [ ] **Unit 01 , ** Latency vs. Bandwidth Physics & Speed-of-Light Bounds
- [ ] **Unit 02 , ** TCP Internals: 3-Way Handshake, Slow Start & Congestion Control
- [ ] **Unit 03 , ** TLS 1.3 Handshake, Session Resumption & OCSP Stapling
- [ ] **Unit 04 , ** Wireless & Mobile Radio State Machines
- [ ] **Unit 05 , ** HTTP/1.1 → HTTP/2 → HTTP/3 (QUIC) Evolution
- [ ] **Unit 06 , ** WebSockets, Server-Sent Events (SSE) & WebRTC Trade-Offs

---

## V. Adversarial Oral Defense & FSRS Active-Recall Cards

<!-- Q: Why does HTTP/2 still suffer from Head-of-Line (HoL) blocking even though it multiplexes streams? -->
<!-- A: HTTP/2 runs over a single TCP connection; if one TCP packet is lost, the OS kernel stalls delivery of all subsequent packets across *all* multiplexed streams until retransmission succeeds. QUIC/HTTP/3 fixes this with independent per-stream delivery over UDP. -->

---

## VI. Personal Feynman Synthesis & Field Notes
*(Add your own closed-book invariants, production benchmarks, or extra `<!-- Q: ... --><!-- A: ... -->` cards below, then run `make sync`.)*
