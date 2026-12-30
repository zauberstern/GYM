# Designing Data-Intensive Applications: Answer Key

`SYS-601` · [assignment sheets](ddia.md) · [test forms](ddia.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Single-leader replication, failover and replication lag

**Opening questions**

1. Gain: the acknowledged write is on two nodes, so losing the leader does not lose it. Loss: the write is slower and blocks if that follower is slow or down.
2. A user who has written a value sees that value (or a newer one) in every later read. It promises nothing about other users' writes.

**The steps left to you**

1. Count the acknowledged writes that exist only on the old leader.
2. State which positions now hold different data on the two nodes and which node must give way.
3. Say what goes wrong if another system stored row numbers taken from the old leader's lost writes.

Answer: 10 acknowledged writes (991 to 1000) are lost. Positions 991 to 1015 on the new leader hold different data, so the old leader must become a follower and discard its 991 to 1000. If those rows carried auto-incremented keys that another system has stored, the keys now point at other users' rows.

**Form A**

- **a1.** Backlog: $(5000 - 4000) \times 600 = 600000$ writes. The follower has applied 2,400,000 writes, which the leader had produced by second 480, so it is 120 s behind. After the peak the backlog shrinks by $4000 - 2500 = 1500$ per second: $600000 / 1500 = 400$ s.
- **a2.** Read 1 shows the comment. Read 2 does not: it breaks reading your own writes and, because read 1 already showed it, monotonic reads. Read 3 shows it. Pinning the user to F2 restores monotonic reads only; the comment would still be missing until 10:00:30. The fix for the user's own writes is to read from the leader for a while after writing, or to send the write's log position and have the replica wait until it has reached it.

**Form B**

- **b1.** Backlog: $(9000 - 6000) \times 300 = 900000$ writes. The follower has applied 1,800,000 writes, which the leader had produced by second 200, so it is 100 s behind. After the peak the backlog shrinks by $6000 - 4000 = 2000$ per second: $900000 / 2000 = 450$ s.
- **b2.** At t = 5 s the answer (visible from t = 4 s) is there and the question (visible from t = 8 s) is not: an effect without its cause. Consistent prefix reads is broken. From t = 8 s both are visible. Prevention: write causally related records to the same shard so they are applied in order, or track the dependency and hold back the answer until the question has been applied.

**Explanation: one point for each**

- Writes the old leader acknowledged but had not yet sent are lost when a follower is promoted.
- If the old leader returns and still believes it leads, two nodes accept writes (split brain) and data diverges.
- The old leader must be fenced off or shut down and must discard its unreplicated writes.
- The timeout is a trade: too short causes needless failovers under load, too long lengthens the outage.
- Discarded writes can disagree with other systems that already acted on them, such as a cache or a store that kept their keys.

## u02: Leaderless replication, quorums and concurrent writes

**Opening questions**

1. Any set of w nodes and any set of r nodes then share at least one node, so a read contacts at least one replica that has the latest acknowledged write.
2. Whether one version was written with knowledge of the other (and so replaces it) or whether the two were written concurrently and both must be kept or merged.

**The steps left to you**

1. List which home nodes hold the new value.
2. Check whether the reader's two nodes overlap with them.
3. Say what must happen before the new value is visible on B and C.

Answer: Only A among the home nodes has the new value, so the reader's quorum of B and C returns the old value. The overlap argument holds only when the w nodes are among the n home nodes. The value reaches B and C when X hands it off after the partition heals (hinted handoff) or through repair.

**Form A**

- **a1.** Each of w and r can be at most 5, and $w + r \geq 8$: (3,5), (4,4), (4,5), (5,3), (5,4), (5,5). Fastest reads: (5,3), which waits for only 3 responses; a read then succeeds with 4 nodes down.
- **a2.** Only v2 and v3 are concurrent: v2 is ahead on A and v3 is ahead on B. After v2 and v3 the replica holds both as siblings. v4 is at least as large as each in every entry, so after v4 it holds v4 alone. With last write wins, v2 is silently discarded although nothing replaced it.

**Form B**

- **b1.** Each of w and r can be at most 6, and $w + r \geq 10$: (4,6), (5,5), (5,6), (6,4), (6,5), (6,6). Fastest writes: (4,6), which waits for only 4 acknowledgements; a write then succeeds with 5 nodes down.
- **b2.** Concurrent pairs: x2 and x3, x2 and x5, x3 and x5, x4 and x5. x1 is replaced by every other version, and x4 replaces x2 and x3. The replica holds x4 and x5 as siblings.

**Explanation: one point for each**

- With a sloppy quorum the w acknowledgements may come from nodes outside the home set, so the overlap is not guaranteed.
- Two concurrent writes can be applied in different orders on different replicas; last write wins then drops one, and clock skew decides which.
- A write that reached fewer than w nodes is reported as failed and is not rolled back, so later reads may or may not return it.
- A read that runs while a write is in progress can see the new value and a later read can see the old one.
- A replica restored from an older copy can bring the number of nodes holding a value below w.

## u03: Sharding, hot keys, rebalancing and secondary indexes

**Opening questions**

1. Efficient range scans: neighbouring keys land on different shards, so a range query must ask every shard. In return the load is spread evenly unless single keys are hot.
2. All requests for one key go to one shard. If a single key is very popular, hashing cannot spread it.

**The steps left to you**

1. Count the shards the two new nodes receive.
2. For the modulus scheme, a key stays only if its hash has the same remainder mod 8 and mod 10; count such values among 0 to 39.

Answer: About 205 shards move, 20% of the data. Under `hash(key) mod N` a key stays only when its hash mod 40 is between 0 and 7, which is 8 values in 40, so 80% of keys move.

**Form A**

- **a1.** Hot key: 9,600 per second. Others: $86400 / 16 = 5400$ per shard. Hot shard: 15,000 per second. Each shard has 4,600 to spare, and $9600 / 4600 \approx 2.09$, so 3 sub-keys are needed. A shard with one sub-key carries $5400 + 3200 = 8600$ per second.
- **a2.** $1 - 0.99^{20} \approx 0.182$, about 18%. A global index sharded by the indexed term fits: a query reads one index shard instead of 20. The cost falls on writes: one row change must update an index entry on another shard, which is usually done asynchronously, so the index can lag.

**Form B**

- **b1.** Hot key: 24,000 per second. Others: $96000 / 24 = 4000$ per shard. Hot shard: 28,000 per second. Each shard has 5,000 to spare, and $24000 / 5000 = 4.8$, so 5 sub-keys are needed. A shard with one sub-key carries $4000 + 4800 = 8800$ per second.
- **b2.** $1 - 0.995^{40} \approx 0.182$, about 18%. Local indexes fit: each write updates the row and its index entry on the same shard in one local transaction, so the index is never behind. The slow fan-out read is acceptable because it is rare; a global index would add a cross-shard update to every write.

**Explanation: one point for each**

- With a modulus, changing the node count changes the remainder of most hashes, so most keys move.
- With many more shards than nodes, a key's shard never changes; only the assignment of shards to nodes does.
- A new node takes a few whole shards from each existing node, so the data moved is about its fair share and no more.
- The old assignment keeps serving reads and writes while a shard is copied.
- The price is that the shard count is chosen up front: too few and shards grow too large, too many and the bookkeeping costs.

## u04: Weak isolation: read committed, snapshot isolation, lost updates, write skew

**Opening questions**

1. A dirty read sees data another transaction has not committed. Read skew sees only committed data, but from different points in time within one transaction, so the values do not fit together.
2. Both read the same old value and both write old value plus 1, so one increment disappears: a lost update.

**The steps left to you**

1. Work out what T2's read of B returns under read committed and add the two values.
2. Under snapshot isolation both reads come from the snapshot taken when T2 began: give the two values and the total.

Answer: Read committed: A = 500, B = 600, total 1,100 (read skew). Snapshot isolation: A = 500, B = 500, total 1,000.

**Form A**

- **a1.** Both commit: X = 40, Y = 40, sum 80, and the rule is broken. This is write skew. Lost-update detection compares writes to the same row, and the two transactions wrote different rows. Fix: lock the rows the decision was based on, with `SELECT ... FOR UPDATE` on X and Y, so the second transaction waits and then decides on the new values (or is aborted and retried); or run the transactions as serializable.
- **a2.** Read committed: a = 1 (T2's write is not committed yet), b = 2, c = 3. Snapshot isolation: a = 1, b = 1, c = 1, because T1 sees only what was committed when it began.

**Form B**

- **b1.** Both commit and 4 redemptions exist: write skew caused by a phantom. The conflict is with a row that does not exist yet, so locking the 2 counted rows blocks nothing. Fix: give the conflict something to lock, for example lock the coupon's own row with `SELECT ... FOR UPDATE` before counting, or keep a redemption counter on the coupon row and update it atomically; or run the transactions as serializable.
- **b2.** Read committed: a = 10, b = 10, c = 20, d = 20. Snapshot isolation: all four are 10, because T1 and T3 both began before T2 committed. Under read uncommitted b would be 20, a dirty read.

**Explanation: one point for each**

- Every write creates a new version of the row tagged with the writing transaction's ID; old versions are kept.
- A deletion only marks a version as deleted by a transaction ID; it is removed later by garbage collection.
- A transaction ignores versions written by transactions that were still in progress or had not started when it began, and by aborted ones.
- So it sees exactly the data committed before its start, however long it runs.
- Readers take no locks, so readers never block writers and writers never block readers.

## u05: Serializability and atomic commit

**Opening questions**

1. It must wait until the reader commits or aborts, because the reader holds a shared lock until the end of its transaction.
2. When the coordinator writes its commit or abort decision to its own log on disk. Everything after that is delivery of a decision already made.

**The steps left to you**

1. Name the situation and say how the database gets out of it.
2. Under serializable snapshot isolation say whether anyone waits, and when a conflict is acted on.

Answer: Under two-phase locking this is a deadlock; the database finds the cycle and aborts one transaction, which the application retries. Under serializable snapshot isolation neither blocks: both proceed on their snapshots and the database checks at commit, aborting one only if its reads were made out of date by the other's writes.

**Form A**

- **a1.** $1 / (50 \times 10^{-6}) = 20000$ transactions per second. With the disk read the mean time is $50 + 0.01 \times 10000 = 150$ microseconds, so about 6,670 per second: a fall by a factor of 3. This is why serial execution needs the data in memory.
- **a2.** No. Each knows only that all voted yes; none can tell whether the coordinator decided commit or gave up and aborted, so none may commit or abort alone. All three stay in doubt and keep their locks, blocking other transactions on those rows. When the coordinator restarts it reads the commit record and sends commit; all three commit.

**Form B**

- **b1.** $1 / (25 \times 10^{-6}) = 40000$ transactions per second. With the disk read the mean time is $25 + 8000 / 200 = 65$ microseconds, so about 15,400 per second: a fall by a factor of 2.6.
- **b2.** P1 has promised to commit if told to and has not been told the decision, so it may not abort on its own although abort is the outcome. It stays in doubt and keeps its locks. When the coordinator restarts it reads the abort record and tells P1, which aborts. If the log is lost, P1 stays in doubt until an administrator decides by hand.

**Explanation: one point for each**

- It is optimistic: transactions run on a snapshot without waiting for each other, and conflicts are checked at commit.
- The database tracks when a transaction read a version that another, uncommitted transaction had already overwritten.
- It also tracks writes that change data another open transaction has read, by recording reads on rows and index ranges.
- A transaction whose reads may have been made out of date is aborted at commit and retried.
- Readers and writers do not block each other, so it does well when contention is low; with long transactions or high contention the abort rate rises.

## u06: Unreliable networks, clocks and process pauses

**Opening questions**

1. The request was lost; the remote node crashed before or after doing the work; the node is slow or paused; the reply was lost or delayed. The sender cannot tell these apart.
2. The monotonic clock, because it only moves forward. The time-of-day clock can be stepped backwards or forwards by synchronisation and would give a wrong or negative duration.

**The steps left to you**

1. Work out the timestamp B gives the second write.
2. Compare the two timestamps and say which write is kept.
3. Say whether any error is reported to either client.

Answer: B stamps x = 2 with 100.003 s, which is earlier than 100.005 s, so x = 1 is kept and the causally later write x = 2 is dropped without any error.

**Form A**

- **a1.** Drift: $200 \times 10^{-6} \times 30$ s = 6 ms. Largest error: $2 + 6 = 8$ ms. Each timestamp may be off by 8 ms in either direction, so the two must differ by more than 16 ms.
- **a2.** Accepted: 7, 8, 9 and the final 9. Rejected: the third write (7 after 8) and the fifth (8 after 9). A check on the client is no protection because the client can be paused or delayed between the check and the arrival of the write, and its clock can be wrong; only the resource being written can refuse an old token.

**Form B**

- **b1.** Drift: $100 \times 10^{-6} \times 90$ s = 9 ms. Largest error: $1 + 9 = 10$ ms. Each timestamp may be off by 10 ms in either direction, so the two must differ by more than 20 ms.
- **b2.** Accepted: 12, 13, 13 and 14. Rejected: 11 (after 12) and the second 12 (after 13); these two come from clients whose lease had already passed to someone else. A longer lease only makes it less likely that a pause outlasts it; pauses and network delays have no upper bound, so some write can always arrive late.

**Explanation: one point for each**

- A node can be paused for many seconds at any point and does not notice that time has passed.
- A node may still send while others cannot hear it or it cannot hear them, so its picture of the cluster is out of date.
- Decisions such as who leads or who is dead are therefore made by a majority, and only one majority can exist at a time.
- A node that was declared dead must step down even if it feels healthy.
- Because the node may not have learned of the decision, the resource it writes to must check a fencing token.

## u07: Linearizability, logical clocks and consensus

**Opening questions**

1. It must behave as if there were one copy and every operation took effect at one instant between its start and its end, so once any read has returned a new value no later read returns an older one.
2. The follower may not yet have applied a write that the leader has acknowledged, so a read that starts after the write completed can return the old value.

**The steps left to you**

1. C and D both run after t = 4 with no write in between: say what that forces about their results.
2. For the variant, give an order of the four operations that explains the results.

Answer: Not linearizable: two reads after the last write returned different values. With D = 1 it is linearizable, in the order B's write, A's write, C, D.

**Form A**

- **a1.** Not linearizable. C returned 5 and finished at t = 7; D started at t = 8 and returned the older value 0. D must return 5. Order: B, the write, C, D, E.
- **a2.** a = 1, b = 2; c = 1, d = 3, e = 4; f = 1, g = 2, h = 3, i = 5. b has 2 and h has 3, but no message path leads from b to h (m2 arrives only at i), so they are concurrent. A smaller Lamport timestamp does not show that an event happened first; only the converse holds.

**Form B**

- **b1.** Not linearizable. C read 4, so B's write took effect before C; D read 3, so A's write took effect after B's. Both writes are finished by t = 6 and the last one is A's, so E must return 3, not 4. Order: B's write, C, A's write, D, E.
- **b2.** a = 1, b = 2; c = 1, d = 2, e = 3; f = 4, g = 5, h = 6; i = 7. b has 2 and f has 4, but m1 is received only at g, after f, so no message path leads from b to f: they are concurrent. A smaller Lamport timestamp does not show that an event happened first.

**Explanation: one point for each**

- A node cannot know by itself that it still leads; another leader may have been elected while it was cut off or paused.
- Each election starts a new, higher term, and a node rejects messages from a lower term.
- A leader is elected by a majority, and each decision must also be accepted by a majority.
- Any two majorities share a node, so a leader from an old term cannot get a decision through without meeting a node that has seen the newer term.
- The cost is that the side of a partition without a majority can make no progress.
