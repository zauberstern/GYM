# Designing Data-Intensive Applications: Assignment Sheets

`SYS-601` · Martin Kleppmann and Chris Riccomini · O'Reilly, second edition (the local copy). Its chapters 6 to 10 cover the ground of chapters 5 to 9 of the first edition (2017) · [course reading page](README.md) · [test forms](ddia.tests.md) · [answer key](ddia.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Single-leader replication, failover and replication lag

`SYS-601/ddia/u01` · read: Chapter 6, first part: single-leader replication, synchronous and asynchronous followers, node outages, replication logs, problems with replication lag · 6 hours

The edition's own exercises: Rebuild the lag arithmetic for the service you plan to run for 90 days.

**Before reading, attempt these two questions.**

1. What does a client gain and lose when the leader waits for one follower to confirm a write before acknowledging it?
2. What does the guarantee called reading your own writes promise, and to whom?

**Worked example.** A leader has two asynchronous followers: F1 lags by 0.2 s and F2 by 3 s. A user sets a field from 4 to 5 at t = 0 and the leader acknowledges at once. The user then reads from F2 at t = 1 s, from F1 at t = 1.5 s and from F2 at t = 2 s. What does each read return, and which guarantees are broken?

1. F2 applies the write at t = 3 s, F1 at t = 0.2 s.
2. Read 1 (F2, t = 1 s) returns 4: the user does not see their own write, so reading your own writes is broken.
3. Read 2 (F1, t = 1.5 s) returns 5.
4. Read 3 (F2, t = 2 s) returns 4 after the user has already seen 5: time appears to run backwards, so monotonic reads is broken as well.

Answer: 4, 5, 4. Read 1 breaks reading your own writes; read 3 breaks both that and monotonic reads.

**Now you, with some steps given.** A leader has one asynchronous follower. The leader has acknowledged writes up to log position 1000 when it crashes; the follower has applied up to 990 and is promoted. It accepts 25 new writes and then the old leader comes back. How many acknowledged writes are lost, and what must the old leader do?

1. The promoted follower knows nothing of positions 991 to 1000.
2. The new leader numbers its own new writes from 991.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why automatic failover with asynchronous replication is risky.

Sit it: `make sit UNIT=SYS-601/ddia/u01`

<a id="u02"></a>

## u02: Leaderless replication, quorums and concurrent writes

`SYS-601/ddia/u02` · read: Chapter 6, second part: multi-leader replication and write conflicts, leaderless replication, quorum reads and writes, detecting concurrent writes · 6 hours

**Before reading, attempt these two questions.**

1. With n replicas, w write acknowledgements and r read responses, why is $w + r > n$ the condition usually asked for?
2. What can a version vector tell you about two versions of a value that a wall-clock timestamp cannot?

**Worked example.** A store has n = 5 replicas A to E. A write of version 2 is acknowledged by A, B and C; D and E still hold version 1. Show what a read with r = 3 that reaches C, D and E returns. Then show a stale read under w = 2, r = 2, and say how many unavailable nodes the setting w = 3, r = 3 tolerates.

1. With r = 3 the read gets version 2 from C and version 1 from D and E. It returns the highest version, 2, and can write it back to D and E (read repair).
2. Any 3 nodes out of 5 must include one of A, B, C, because only two nodes lack the write.
3. With w = 2 the write may be on A and B only. A read with r = 2 that reaches C and D sees only version 1: stale, because $2 + 2 = 4$ is not greater than 5.
4. With w = 3 and r = 3, reads and writes both still succeed with $5 - 3 = 2$ nodes down.

Answer: The r = 3 read returns version 2. Under w = 2, r = 2 a read of C and D is stale. The setting w = 3, r = 3 tolerates 2 unavailable nodes.

**Now you, with some steps given.** A key has home replicas A, B and C with w = 2 and r = 2. The writer can reach only A; B and C are cut off from it. With a sloppy quorum the write is accepted by A and by a stand-in node X. A reader that can reach B and C then reads the key. What does it see, and why does $w + r > n$ not help?

1. A sloppy quorum counts acknowledgements from nodes outside the key's home set.
2. The reader asks home nodes only.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why a quorum with $w + r > n$ still does not make a leaderless store linearizable.

Sit it: `make sit UNIT=SYS-601/ddia/u02`

<a id="u03"></a>

## u03: Sharding, hot keys, rebalancing and secondary indexes

`SYS-601/ddia/u03` · read: Chapter 7: sharding by key range and by hash, skewed workloads and hot spots, rebalancing, request routing, local and global secondary indexes · 5 hours

**Before reading, attempt these two questions.**

1. What does sharding by hash of the key give up compared with sharding by key range?
2. A hash function spreads keys perfectly evenly. Why can one shard still be overloaded?

**Worked example.** A store has 12 hash shards, each able to take 8,000 writes per second. Total load is 60,000 writes per second and one key receives 15% of it; the rest is spread evenly. Find the load on the hot shard. Then the hot key is split into 10 sub-keys by adding a suffix from 0 to 9: find the load on a shard that receives one sub-key, and state the cost.

1. Hot key: $0.15 \times 60000 = 9000$ per second. Remaining $51000 / 12 = 4250$ per shard.
2. Hot shard: $4250 + 9000 = 13250$ per second, far above 8,000.
3. Each sub-key takes $9000 / 10 = 900$ per second, so a shard with one sub-key carries $4250 + 900 = 5150$.
4. Cost: a read of that key must fetch all 10 sub-keys and merge them, and the application must record which keys are split.

Answer: 13,250 per second before, 5,150 per second after. Reads of the split key now fan out to 10 sub-keys.

**Now you, with some steps given.** A cluster of 8 nodes holds 1,024 fixed shards, 128 per node. Two nodes are added. About how many shards move, and what share of the data is that? What share of keys would change node if keys were instead placed by `hash(key) mod N` and N went from 8 to 10?

1. With fixed shards only whole shards move, and only to the new nodes.
2. After rebalancing each of 10 nodes holds about $1024 / 10 \approx 102$ shards.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why a store with a fixed number of shards rebalances more cheaply than one that places keys by hash modulo the number of nodes.

Sit it: `make sit UNIT=SYS-601/ddia/u03`

<a id="u04"></a>

## u04: Weak isolation: read committed, snapshot isolation, lost updates, write skew

`SYS-601/ddia/u04` · read: Chapter 8, first part: what a transaction is, read committed, snapshot isolation, lost updates, write skew and phantoms · 6 hours

The edition's own exercises: Reproduce one schedule from each form in a real database with two sessions; this is the first failure lab.

**Before reading, attempt these two questions.**

1. What is the difference between a dirty read and read skew?
2. Two transactions each read a counter, add 1 and write it back. What can go wrong, and what is the anomaly called?

**Worked example.** A counter row holds 10. T1 and T2 each run: read the counter, add 1 in the application, write the result, commit. The order is: T1 reads, T2 reads, T1 writes and commits, T2 writes and commits. Give the final value under read committed and under snapshot isolation with lost-update detection, and one fix that works under read committed.

1. Both read 10.
2. T1 writes 11 and commits. Under read committed T2's write of 11 is allowed once T1's row lock is released: the final value is 11 and one increment is lost.
3. Under snapshot isolation with lost-update detection, T2's write hits a row changed since T2's snapshot, so T2 is aborted; on retry it reads 11 and writes 12.
4. Fix under read committed: let the database do the read-modify-write atomically with `UPDATE counters SET value = value + 1 WHERE id = 7`, or read with `SELECT ... FOR UPDATE`.

Answer: Read committed: 11 (lost update). Snapshot isolation with detection: T2 aborts and the retry gives 12. An atomic update or an explicit row lock fixes it.

**Now you, with some steps given.** Accounts A and B hold 500 each. T1 moves 100 from A to B and commits. T2 reads A before T1 commits and reads B after T1 has committed. What total does T2 compute under read committed and under snapshot isolation?

1. Under read committed each statement sees the data committed at the moment the statement runs.
2. T2's read of A happens before T1 commits, so it returns 500.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how multi-version concurrency control gives each transaction a consistent snapshot.

Sit it: `make sit UNIT=SYS-601/ddia/u04`

<a id="u05"></a>

## u05: Serializability and atomic commit

`SYS-601/ddia/u05` · read: Chapter 8, second part: actual serial execution, two-phase locking, serializable snapshot isolation, two-phase commit and distributed transactions · 6 hours

**Before reading, attempt these two questions.**

1. Under two-phase locking, what happens to a transaction that wants to write a row another transaction has read?
2. In two-phase commit, at what moment does the outcome of the transaction become fixed?

**Worked example.** A coordinator runs two-phase commit with participants P1 and P2. Both vote yes. The coordinator writes the commit decision to its log, sends commit to P1 and crashes before sending it to P2. Describe the state of P1 and P2, and what happens when the coordinator restarts. How would the answer differ had the crash come just before the decision was logged?

1. P1 has received commit and commits.
2. P2 has voted yes and heard nothing: it is in doubt. It may neither commit nor abort on its own, and it keeps its row locks.
3. On restart the coordinator finds the commit record in its log and sends commit to P2, which commits.
4. Had the crash come before the decision was logged, both participants would be in doubt; on restart the coordinator finds no decision and aborts the transaction.

Answer: P1 commits; P2 stays in doubt holding locks until the coordinator restarts and resends commit. With no decision in the log, the coordinator aborts on restart and both participants wait until then.

**Now you, with some steps given.** Under two-phase locking, T1 takes an exclusive lock on row A and T2 takes one on row B. T1 then asks for B and T2 asks for A. What happens? What would happen to the same two transactions under serializable snapshot isolation?

1. Each transaction waits for a lock the other holds, and neither releases anything before it ends.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how serializable snapshot isolation gives serializability without the blocking of two-phase locking.

Sit it: `make sit UNIT=SYS-601/ddia/u05`

<a id="u06"></a>

## u06: Unreliable networks, clocks and process pauses

`SYS-601/ddia/u06` · read: Chapter 9: partial failures, unreliable networks and timeouts, unreliable clocks, process pauses, majorities, leases and fencing · 6 hours

**Before reading, attempt these two questions.**

1. A request gets no reply within the timeout. List what may have happened.
2. Which clock should measure a timeout, and why not the other one?

**Worked example.** A lock service grants leases of 10 s and a rising token with each grant. Client 1 gets the lease with token 33 and then pauses for 15 s in garbage collection. Client 2 gets the lease with token 34 and writes to the storage service. Client 1 wakes and sends its write. What happens with and without a token check at the storage service?

1. After 10 s the lease of client 1 has expired, so granting it to client 2 with token 34 is correct.
2. Client 1 was paused and does not know that 15 s passed; it still believes it holds the lease and sends its write with token 33.
3. With the check, the storage service has already seen token 34 and rejects a write carrying 33.
4. Without the check both writes are applied and client 1 overwrites client 2 while both believe they hold the lock.

Answer: With fencing tokens the late write with token 33 is rejected. Without them the paused client corrupts the data.

**Now you, with some steps given.** Node A's clock runs 5 ms ahead of true time; node B's clock is exact. A client writes x = 1 through A at true time 100.000 s. A second client reads that value and then writes x = 2 through B at true time 100.003 s. Both replicas resolve conflicts by keeping the write with the later timestamp. Which value survives?

1. A stamps its write with its own clock: 100.005 s.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why a node in a distributed system cannot rely on its own judgement of who is leader or who holds a lock.

Sit it: `make sit UNIT=SYS-601/ddia/u06`

<a id="u07"></a>

## u07: Linearizability, logical clocks and consensus

`SYS-601/ddia/u07` · read: Chapter 10: linearizability and its cost, ID generators and logical clocks, consensus and its equivalent forms, coordination services · 7 hours

**Before reading, attempt these two questions.**

1. State in one sentence what linearizability requires of a replicated register.
2. Why are reads from an asynchronous follower not linearizable even with a single leader?

**Worked example.** A register x holds 0. Client A writes 1; the call runs from t = 0 to t = 4. Client B reads from t = 1 to t = 2 and gets 1. Client C reads from t = 3 to t = 5 and gets 0. Is this history linearizable?

1. Each operation must take effect at one point inside its interval.
2. B returned 1, so the write took effect before B's point, which is no later than t = 2.
3. C starts at t = 3, after B has finished, so C's point comes after the write's point and C must return 1.
4. C returned 0.

Answer: Not linearizable: C's read began after B's read had returned the new value, yet it returned the old one.

**Now you, with some steps given.** A register x holds 0. A writes 1 during [0, 3] and B writes 2 during [1, 4]. C reads during [5, 6] and gets 1. D reads during [7, 8] and gets 2. Is the history linearizable? Would it be if D had returned 1?

1. Both writes have finished by t = 4, so from then on the register holds whichever write took effect last.
2. The two writes overlap, so either order of the writes is allowed.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why a consensus algorithm with a leader needs both a majority vote and a numbered term or epoch.

Sit it: `make sit UNIT=SYS-601/ddia/u07`
