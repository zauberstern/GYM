# Designing Data-Intensive Applications: Test Forms

`SYS-601` · [assignment sheets](ddia.md) · [answer key](ddia.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Single-leader replication, failover and replication lag

`SYS-601/ddia/u01`

**Form A**

- **a1.** A follower can apply at most 4,000 writes per second. The leader takes 5,000 writes per second for a 10-minute peak and 2,500 per second afterwards. The follower is caught up when the peak starts. At the end of the peak, how many writes is the follower behind and how old (in seconds) is the newest write it has applied? How long after the peak does it catch up?
- **a2.** A user posts a comment at 10:00:00 and the leader acknowledges it. Follower F1 lags by 2 s and F2 by 30 s. The user reads at 10:00:05 from F1, at 10:00:10 from F2 and at 10:00:40 from F2. State what each read shows and which guarantee each bad read breaks. Does pinning this user to F2 for all reads fix everything?

**Form B**

- **b1.** A follower can apply at most 6,000 writes per second. The leader takes 9,000 writes per second for a 5-minute peak and 4,000 per second afterwards. The follower is caught up when the peak starts. At the end of the peak, how many writes is the follower behind and how old (in seconds) is the newest write it has applied? How long after the peak does it catch up?
- **b2.** A question is written to shard 1 at t = 0 and its answer to shard 2 at t = 3 s. The follower of shard 1 lags by 8 s and the follower of shard 2 by 1 s. An observer reads both followers at t = 5 s. What does the observer see, which guarantee is broken, from what time on is the view correct, and what is one way to prevent it?

**Explain (both forms).** Explain why automatic failover with asynchronous replication is risky.

## u02: Leaderless replication, quorums and concurrent writes

`SYS-601/ddia/u02`

**Form A**

- **a1.** A leaderless store has n = 7. Reads and writes must both keep working with 2 nodes down, and every read quorum must overlap every write quorum. List every pair (w, r) that meets this. Which pair gives the fastest reads, and how many nodes may be down for a read under it?
- **a2.** Four versions of a key carry these version vectors over replicas A and B: v1 = (A:1), v2 = (A:2), v3 = (A:1, B:1), v4 = (A:2, B:1). Which pairs are concurrent? What does a replica hold after it has received v2 and v3, and after it then receives v4? What is lost if the store instead keeps the version with the latest timestamp and v3's is later than v2's?

**Form B**

- **b1.** A leaderless store has n = 9. Reads and writes must both keep working with 3 nodes down, and every read quorum must overlap every write quorum. List every pair (w, r) that meets this. Which pair gives the fastest writes, and how many nodes may be down for a write under it?
- **b2.** Five versions of a key carry these version vectors over replicas A, B and C: x1 = (A:1), x2 = (A:1, C:1), x3 = (A:1, B:1), x4 = (A:1, B:2, C:1), x5 = (A:2). Which pairs are concurrent? Which versions does a replica hold once it has received all five?

**Explain (both forms).** Explain why a quorum with $w + r > n$ still does not make a leaderless store linearizable.

## u03: Sharding, hot keys, rebalancing and secondary indexes

`SYS-601/ddia/u03`

**Form A**

- **a1.** A store has 16 hash shards, each able to take 10,000 writes per second. Total load is 96,000 writes per second and one key receives 10% of it; the rest is spread evenly. Find the load on the hot shard. What is the smallest number of sub-keys, each landing on a different shard, that brings every shard within capacity, and what is the load on such a shard?
- **a2.** A table is split over 20 shards and each shard keeps its own (local) secondary index. A query by the indexed attribute asks all 20 shards, and each shard answers slower than 50 ms 1% of the time, independently. What is the probability that the query is slower than 50 ms? The workload is mostly such queries, writes are few, and results may be a few seconds old: which index design fits better, and what does it cost?

**Form B**

- **b1.** A store has 24 hash shards, each able to take 9,000 writes per second. Total load is 120,000 writes per second and one key receives 20% of it; the rest is spread evenly. Find the load on the hot shard. What is the smallest number of sub-keys, each landing on a different shard, that brings every shard within capacity, and what is the load on such a shard?
- **b2.** A table is split over 40 shards and each shard keeps its own (local) secondary index. A query by the indexed attribute asks all 40 shards, and each shard answers slower than 100 ms 0.5% of the time, independently. What is the probability that the query is slower than 100 ms? The workload is write-heavy, such queries run a few times an hour and must see every committed row: which index design fits better, and why?

**Explain (both forms).** Explain why a store with a fixed number of shards rebalances more cheaply than one that places keys by hash modulo the number of nodes.

## u04: Weak isolation: read committed, snapshot isolation, lost updates, write skew

`SYS-601/ddia/u04`

**Form A**

- **a1.** Rows X and Y hold 60 each and the application rule is $X + Y \geq 100$. T1 reads both rows, sees 120 and subtracts 20 from X. T2 reads both rows at the same time, sees 120 and subtracts 20 from Y. Both run under snapshot isolation. What is the final state, what is the anomaly called, why does lost-update detection not catch it, and what is one fix that keeps snapshot isolation?
- **a2.** Row x holds 1. Events in order: T1 begins; T2 begins; T2 writes x = 2; T1 reads x (read a); T2 commits; T1 reads x (read b); T3 begins, writes x = 3 and commits; T1 reads x (read c). Give a, b and c under read committed and under snapshot isolation.

**Form B**

- **b1.** A coupon may be redeemed at most 3 times; redemptions are rows in a table and 2 exist. T1 and T2 each count the rows for the coupon, see 2, and insert one more. Both run under snapshot isolation. What is the final state, what is the anomaly called, why does locking the rows that were counted not prevent it, and what is one fix that keeps snapshot isolation?
- **b2.** Row y holds 10. Events in order: T1 begins and reads y (read a); T2 begins and writes y = 20; T3 begins and reads y (read b); T2 commits; T3 reads y (read c); T1 reads y (read d). Give a, b, c and d under read committed and under snapshot isolation. Which read would differ under read uncommitted?

**Explain (both forms).** Explain how multi-version concurrency control gives each transaction a consistent snapshot.

## u05: Serializability and atomic commit

`SYS-601/ddia/u05`

**Form A**

- **a1.** A database runs every transaction on one thread, one after another. A transaction needs 50 microseconds of CPU. What is the highest throughput? If 1 transaction in 100 also waits 10 ms for a disk read inside the transaction, what is the throughput then, and by what factor did it fall?
- **a2.** Participants P1, P2 and P3 have all voted yes. The coordinator writes commit to its log and crashes before sending anything. The participants can talk to each other. Can they finish the transaction on their own? State what each must do, what it holds meanwhile, and the final outcome.

**Form B**

- **b1.** A database runs every transaction on one thread, one after another. A transaction needs 25 microseconds of CPU. What is the highest throughput? If 1 transaction in 200 also waits 8 ms for a disk read inside the transaction, what is the throughput then, and by what factor did it fall?
- **b2.** Participant P1 votes yes and P2 votes no. The coordinator writes abort to its log, sends abort to P2 and crashes before telling P1. State what P1 may do, what it holds meanwhile, the final outcome, and what happens if the coordinator's log is lost for good.

**Explain (both forms).** Explain how serializable snapshot isolation gives serializability without the blocking of two-phase locking.

## u06: Unreliable networks, clocks and process pauses

`SYS-601/ddia/u06`

**Form A**

- **a1.** Each node's clock may drift by up to 200 parts per million and is synchronised every 30 s to within 2 ms of true time. What is the largest error of one clock just before its next synchronisation? By how much must two timestamps from different nodes differ before their order can be trusted?
- **a2.** A storage service accepts a write only if its fencing token is at least as large as the largest token it has seen. Writes arrive with tokens 7, 8, 7, 9, 8, 9 in that order. Which are accepted? The client behind the third write had checked that its lease was still valid just before sending: explain why that check did not protect it.

**Form B**

- **b1.** Each node's clock may drift by up to 100 parts per million and is synchronised every 90 s to within 1 ms of true time. What is the largest error of one clock just before its next synchronisation? By how much must two timestamps from different nodes differ before their order can be trusted?
- **b2.** A storage service accepts a write only if its fencing token is at least as large as the largest token it has seen. Writes arrive with tokens 12, 11, 13, 13, 12, 14 in that order. Which are accepted, and which arrivals show a client acting on an expired lease? Why would making the lease longer not remove the need for tokens?

**Explain (both forms).** Explain why a node in a distributed system cannot rely on its own judgement of who is leader or who holds a lock.

## u07: Linearizability, logical clocks and consensus

`SYS-601/ddia/u07`

**Form A**

- **a1.** A register x holds 0. A writes 5 during [0, 10]. Reads: B during [2, 4] returns 0; C during [5, 7] returns 5; D during [8, 9] returns 0; E during [11, 12] returns 5. Is the history linearizable? If not, name the one result that must change, give its new value and an order of operations that explains the corrected history.
- **a2.** Three nodes keep Lamport clocks starting at 0: add 1 for a local event or a send; on receipt set the clock to the larger of own and received value, plus 1. N1 does local event a, then sends m1 to N2 (event b). N2 does local event c, receives m1 (d), then sends m2 to N3 (e). N3 does local events f, g, h, then receives m2 (i). Give all nine timestamps. Events b and h have timestamps in a definite order: did one happen before the other?

**Form B**

- **b1.** A register x holds 0. A writes 3 during [0, 6] and B writes 4 during [2, 5]. Reads: C during [1, 3] returns 4; D during [4, 7] returns 3; E during [8, 9] returns 4. Is the history linearizable? If not, name the one result that must change, give its new value and an order of operations that explains the corrected history.
- **b2.** Three nodes keep Lamport clocks starting at 0: add 1 for a local event or a send; on receipt set the clock to the larger of own and received value, plus 1. N1 does local event a, then sends m1 to N3 (event b). N2 does local events c and d, then sends m2 to N3 (e). N3 receives m2 (f), then receives m1 (g), then sends m3 to N1 (h). N1 receives m3 (i). Give all nine timestamps. Events b and f have timestamps in a definite order: did one happen before the other?

**Explain (both forms).** Explain why a consensus algorithm with a leader needs both a majority vote and a numbered term or epoch.
