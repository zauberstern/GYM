# In Search of an Understandable Consensus Algorithm (Extended Version): Answer Key

`SYS-601` · [assignment sheets](raft.md) · [test forms](raft.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Leader election, log replication and the safety rules

**Opening questions**

1. The candidate's term is at least the server's own, the server has not already voted for someone else in that term, and the candidate's log is at least as up to date as its own: a higher last term, or the same last term and a log at least as long.
2. When an entry from the leader's own current term is stored on a majority of servers. That entry and every entry before it are then committed.

**The steps left to you**

1. Count the votes S5 could collect in an election for term 5 now, and say what S5 would do to index 2 as leader.
2. Repeat the count after S2 and S3 hold the term-4 entry.
3. State which indexes are committed at that point.

Answer: Not committed: S5 could win term 5 with the votes of S2, S3, S4 and itself and would replace index 2 with its term-3 entry. Once the term-4 entry is on S1, S2 and S3, S5 can get only 2 votes (S4 and itself), so indexes 1 to 3 are committed.

**Form A**

- **a1.** S1 and S5 (last term 3, length 5): 5 votes each. S2 (last term 3, length 4): votes of S2, S3 and S4, which is 3. S4 (last term 2, length 4): S3 and itself, 2. S3: itself only. So S1, S2 or S5 can win. Index 4 (term 3) is on S1, S2 and S5, a majority, and was written in its leader's own term, so it may be committed; index 5 is on only 2 servers. Highest: index 4.
- **a2.** The calls with previous index 6, 5 and 4 are rejected (the follower has term 3 at each, the leader 5, 4 and 4): 3 rejections. The call with previous index 3, term 2 matches. The follower deletes indexes 4 to 7 and stores 4 4 5, ending with 1 1 2 4 4 5. None of the deleted entries was committed: a committed entry is in the log of every later leader.

**Form B**

- **b1.** S5 (last term 4, length 5): 5 votes. S2 (last term 4, length 4): every vote except S5's, 4. S3 (last term 3): S1, S4 and itself, 3. S1 and S4 (last term 2, length 2): each other's votes only, 2. So S2, S3 or S5 can win. Index 2 is on all five. Index 3 with term 2 and index 4 with term 4 are each on only 2 servers, so they are not committed. Highest: index 2.
- **b2.** Previous index 8 and 7: the follower has no such entry. Previous index 6, 5 and 4: the follower has term 3, the leader 6, 5 and 5. That is 5 rejections. The call with previous index 3, term 2 matches. The follower deletes indexes 4 to 6 and stores 5 5 6 6 6, ending with the leader's log. None of the deleted entries was committed: a committed entry is in the log of every later leader.

**Explanation: one point for each**

- An old-term entry on a majority can still be overwritten: a server with a later last term may win an election without holding it.
- The voting rule compares last term first, so the servers holding the old entry would vote for that candidate.
- An entry of the leader's current term on a majority is safe: any later winner needs a vote from one of those servers and so must hold that entry.
- By the log matching property, committing the current-term entry commits everything before it in the same log.
- So a new leader commits older entries only indirectly, which is why it appends a no-op entry at the start of its term.

## u02: Membership changes, log compaction and client interaction

**Opening questions**

1. Servers switch at different moments, so for a while some count majorities in the old configuration and some in the new one. Two disjoint majorities can then elect two leaders in the same term.
2. The client attaches a unique serial number to each command. The state machine records the latest serial number and response per client, so the retry is recognised and the stored response is returned.

**The steps left to you**

1. Check the other three groups against both conditions.
2. Look for a group of 3 that meets both conditions and say which server it must contain.

Answer: B C D can (2 and 2). A B D E can (2 and 2). C D E cannot (only 1 of the old set). The smallest group has 3 servers and must contain C, for example A C D.

**Form A**

- **a1.** Needed: 3 of the old five and 2 of the new three. S1 S2 S3: none of the new set, no. S4 S5 S6: only 2 of the old set, no. S3 S4 S5: 3 old, 2 new, yes. S1 S2 S4 S6: 3 old, 2 new, yes. Smallest: 3 servers, which must be S4, S5 and one of S1, S2, S3.
- **a2.** X needs entries 61 to 100, which the leader has discarded, so the leader sends InstallSnapshot and then AppendEntries for 101 to 130 with previous index 100 and previous term 4. X discards its whole log and replaces its state with the snapshot. Y gets ordinary AppendEntries with previous index 115 carrying 116 to 130.

**Form B**

- **b1.** Needed: 3 of the old four and 3 of the new five. A B C: 1 of the new set, no. C D E: 2 of the old set, no. A C D E: 3 old, 3 new, yes. E F G: none of the old set, no. A B C D E: 4 old, 3 new, yes. Smallest: 4 servers, namely C, D, one of A or B, and one of E, F, G.
- **b2.** Q needs entries 481 to 500, which are gone, so it gets InstallSnapshot and then AppendEntries for 501 to 520 with previous index 500 and previous term 7; Q discards its whole log. R already holds an entry at index 500 with term 7, so the snapshot describes a prefix of its log: R may drop entries up to 500 but must keep 501 to 510.

**Explanation: one point for each**

- Each client command carries a client ID and serial number; the state machine keeps the last serial number and response per client and does not execute a duplicate.
- That table is part of the replicated state and of every snapshot, so every server answers a retry the same way.
- A new leader commits a no-op entry at the start of its term so that it knows which entries are committed.
- Before answering a read-only request the leader exchanges heartbeats with a majority to confirm it has not been replaced.
- A leader cut off from the majority therefore cannot answer reads from stale state; the client times out and finds the new leader.
