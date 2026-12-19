# Transformative Digest: Spanner- Google’s Globally-Distributed Database

- **Canonical Work:** *Spanner: Google's Globally-Distributed Database (OSDI Paper)*: James C. Corbett, Jeffrey Dean, Michael Epstein, Andrew Fikes et al.
- **Track / Course:** `DBS-701 / SYS-601`
- **Curricular Role:** Primary seminal paper on External Consistency, TrueTime & globally distributed ACID
- **Format & Scope:** `PDF` · `14 pages` (raw file locally gitignored; never tracked)
- **Public Distribution Notice:** 100% original transformative synthesis & trade-off analysis: zero verbatim excerpts, exercises, or publisher copy.

---

## I. Problem Space (What Breaks Without This)

1. Traditional distributed databases forced a brutal choice: either accept weak eventual consistency across datacenters, or suffer catastrophic latency from a single global transaction coordinator.

---

## II. Solution Space (Core Mental Models, Mechanisms & Invariants)

1. **TrueTime + Commit Wait:** Bound physical clock uncertainty `ε` using GPS + atomic clocks (`TT.now() -> [earliest, latest]`), assign Paxos-leader timestamps, and wait out `2ε` before releasing locks/acknowledging commits: achieving **External Consistency (Strict Serializability)** globally.
2. **Lock-Free Snapshot Reads:** Serve consistent historical reads locally from any sufficiently up-to-date replica without acquiring locks or running 2PC.

---

## III. End-to-End Trade-Off Matrix (Pros, Cons, Failure Modes & Alternatives)

| Dimension / Mechanism | Pros (Where It Shines) | Cons & Blind Spots (Where It Fails) | Alternatives / Complements |
| :--- | :--- | :--- | :--- |
| **Spanner (TrueTime + Paxos + 2PC)** | Global external consistency, SQL schemas, and lock-free local snapshot reads. | Requires specialized GPS/atomic clock hardware (or tight NTP bounds) and incurs commit-wait latency proportional to `2ε` + cross-DC Paxos RTT. | CockroachDB (HLC + read restarts without TrueTime hardware) or Dynamo/Cassandra when AP availability beats strict serializability. |

---

## IV. Non-Verbatim Thematic Mastery Map

*(Pretest-First: Before starting each unit, write 2 falsifiable questions it must answer. Check off only after closed-book Feynman recall.)*

- [ ] **Unit 01 , ** Spanner Architecture: Zones, Spanservers, Tablets & Paxos Groups
- [ ] **Unit 02 , ** TrueTime API & Bounded Clock Uncertainty (`ε`)
- [ ] **Unit 03 , ** Concurrency Control: 2PL, 2PC Over Paxos & Commit Wait
- [ ] **Unit 04 , ** External Consistency Proof & Lock-Free Read-Only Transactions
- [ ] **Unit 05 , ** Schema Change Transactions & Global Replication Trade-Offs

---

## V. Adversarial Oral Defense & FSRS Active-Recall Cards

<!-- Q: Why must a Spanner read-write transaction perform a 'Commit Wait' before making its writes visible? -->
<!-- A: To guarantee External Consistency: by waiting until `TT.after(s)` (at most `2ε`), Spanner ensures that any transaction T2 starting in real time after T1 commits is guaranteed to receive a strictly greater timestamp `s2 > s1`, despite clock uncertainty. -->

---

## VI. Personal Feynman Synthesis & Field Notes
*(Add your own closed-book invariants, production benchmarks, or extra `<!-- Q: ... --><!-- A: ... -->` cards below, then run `make sync`.)*
