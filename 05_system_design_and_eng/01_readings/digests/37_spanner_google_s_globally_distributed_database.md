# Reading Guide: Spanner- Google’s Globally-Distributed Database

- **Work:** *Spanner: Google's Globally-Distributed Database (OSDI Paper)*: James C. Corbett, Jeffrey Dean, Michael Epstein, Andrew Fikes et al.
- **Track / Course:** `DBS-701 / SYS-601`
- **Why it is on the list:** Primary seminal paper on External Consistency, TrueTime & globally distributed ACID
- **Format & Scope:** `PDF` · `14 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Traditional distributed databases forced a brutal choice: either accept weak eventual consistency across datacenters, or suffer catastrophic latency from a single global transaction coordinator.

---

## 2. Main ideas

1. **TrueTime + Commit Wait:** Bound physical clock uncertainty `ε` using GPS + atomic clocks (`TT.now() -> [earliest, latest]`), assign Paxos-leader timestamps, and wait out `2ε` before releasing locks/acknowledging commits: achieving **External Consistency (Strict Serializability)** globally.
2. **Lock-Free Snapshot Reads:** Serve consistent historical reads locally from any sufficiently up-to-date replica without acquiring locks or running 2PC.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Spanner (TrueTime + Paxos + 2PC)** | Global external consistency, SQL schemas, and lock-free local snapshot reads. | Requires specialized GPS/atomic clock hardware (or tight NTP bounds) and incurs commit-wait latency proportional to `2ε` + cross-DC Paxos RTT. | CockroachDB (HLC + read restarts without TrueTime hardware) or Dynamo/Cassandra when AP availability beats strict serializability. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Spanner Architecture: Zones, Spanservers, Tablets & Paxos Groups
- [ ] **02.** TrueTime API & Bounded Clock Uncertainty (`ε`)
- [ ] **03.** Concurrency Control: 2PL, 2PC Over Paxos & Commit Wait
- [ ] **04.** External Consistency Proof & Lock-Free Read-Only Transactions
- [ ] **05.** Schema Change Transactions & Global Replication Trade-Offs

---

## 5. Recall questions

<!-- Q: Why must a Spanner read-write transaction perform a 'Commit Wait' before making its writes visible? -->
<!-- A: To guarantee External Consistency: by waiting until `TT.after(s)` (at most `2ε`), Spanner ensures that any transaction T2 starting in real time after T1 commits is guaranteed to receive a strictly greater timestamp `s2 > s1`, despite clock uncertainty. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
