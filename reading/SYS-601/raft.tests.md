# In Search of an Understandable Consensus Algorithm (Extended Version): Test Forms

`SYS-601` · [assignment sheets](raft.md) · [answer key](raft.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Leader election, log replication and the safety rules

`SYS-601/raft/u01`

**Form A**

- **a1.** Five Raft servers hold these logs, written as the term of each entry from index 1: S1: 1 1 2 3 3; S2: 1 1 2 3; S3: 1 1 2; S4: 1 1 2 2; S5: 1 1 2 3 3. All five are up and can talk to each other. Which servers can win an election for term 4, and with how many votes at most? What is the highest index that may already be committed?
- **a2.** A leader in term 5 has the log 1 1 2 4 4 5 (terms from index 1). A follower has 1 1 2 3 3 3 3. The leader starts with nextIndex = 7 for this follower and lowers it by one after each rejection. How many AppendEntries calls are rejected, which call succeeds, which follower entries are deleted, and could any of them have been committed?

**Form B**

- **b1.** Five Raft servers hold these logs, written as the term of each entry from index 1: S1: 1 2; S2: 1 2 2 4; S3: 1 2 3; S4: 1 2; S5: 1 2 2 4 4. All five are up and can talk to each other. Which servers can win an election for term 5, and with how many votes at most? What is the highest index that may already be committed?
- **b2.** A leader in term 6 has the log 1 2 2 5 5 6 6 6 (terms from index 1). A follower has 1 2 2 3 3 3. The leader starts with nextIndex = 9 for this follower and lowers it by one after each rejection. How many AppendEntries calls are rejected, which call succeeds, which follower entries are deleted, and could any of them have been committed?

**Explain (both forms).** Explain why a Raft leader never commits an entry from an earlier term by counting its replicas.

## u02: Membership changes, log compaction and client interaction

`SYS-601/raft/u02`

**Form A**

- **a1.** A cluster moves from the old configuration S1, S2, S3, S4, S5 to the new configuration S4, S5, S6 and is in the joint phase. Which of these groups can commit an entry: S1 S2 S3; S4 S5 S6; S3 S4 S5; S1 S2 S4 S6? What is the size of the smallest group that can, and which servers must it contain?
- **a2.** A leader has a snapshot whose last included index is 100 (term 4) and log entries 101 to 130. Follower X's log ends at index 60 and follower Y's ends at 115; both agree with the leader as far as they go. What does the leader send to each, and what does X do with its own entries 1 to 60?

**Form B**

- **b1.** A cluster moves from the old configuration A, B, C, D to the new configuration C, D, E, F, G and is in the joint phase. Which of these groups can commit an entry: A B C; C D E; A C D E; E F G; A B C D E? What is the size of the smallest group that can?
- **b2.** A leader has a snapshot whose last included index is 500 (term 7) and log entries 501 to 520. Follower Q's log ends at index 480. Follower R's log ends at 510, agrees with the leader throughout, and receives a delayed InstallSnapshot for index 500 all the same. What does the leader send to Q, and what does R do with its entries?

**Explain (both forms).** Explain how Raft gives clients linearizable results despite retries and deposed leaders.
