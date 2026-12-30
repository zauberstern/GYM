# In Search of an Understandable Consensus Algorithm (Extended Version): Assignment Sheets

`SYS-601` · Diego Ongaro and John Ousterhout · Extended version of the USENIX ATC 2014 paper, as posted on raft.github.io · [course reading page](README.md) · [test forms](raft.tests.md) · [answer key](raft.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Leader election, log replication and the safety rules

`SYS-601/raft/u01` · read: Extended version, section 5: Raft basics, leader election, log replication, the election restriction and committing entries from earlier terms · 5 hours

The edition's own exercises: Trace Figures 7 and 8 of the paper by hand before the sitting.

**Before reading, attempt these two questions.**

1. Under what conditions does a Raft server grant its vote to a candidate?
2. When may a Raft leader mark a log entry as committed?

**Worked example.** Five Raft servers hold these logs, written as the term of each entry from index 1: S1: 1 1 2 2; S2: 1 1; S3: 1 1 3; S4: 1 1 2 2; S5: 1 1. All five are up and an election for term 4 starts. Which servers can win, and can the entry at index 3 with term 2 be lost?

1. A voter grants its vote only to a candidate whose last term is higher than its own, or equal with a log at least as long.
2. S3 (last term 3) is more up to date than everyone: 5 votes. It can win.
3. S1 and S4 (last term 2, length 4) get the votes of S1, S4, S2 and S5 but not S3: 4 votes each. Either can win.
4. S2 and S5 (last term 1) get only each other's votes: 2 votes. Neither can win.
5. The term-2 entry at index 3 is on S1 and S4 only, 2 of 5, so it was never committed. If S3 wins it overwrites indexes 3 and 4 on S1 and S4.

Answer: S1, S3 or S4 can win. The term-2 entries are uncommitted and are lost if S3 wins.

**Now you, with some steps given.** S1 is leader in term 4. Logs by term from index 1: S1: 1 2 4; S2: 1 2; S3: 1 2; S4: 1; S5: 1 3. The term-2 entry at index 2 is on three of five servers. Is it committed? What changes once S1 has copied its term-4 entry at index 3 to S2 and S3?

1. A leader counts replicas only for entries of its own term.
2. S5's last term is 3, which beats the last term 2 of S2 and S3 and the last term 1 of S4.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why a Raft leader never commits an entry from an earlier term by counting its replicas.

Sit it: `make sit UNIT=SYS-601/raft/u01`

<a id="u02"></a>

## u02: Membership changes, log compaction and client interaction

`SYS-601/raft/u02` · read: Extended version, sections 6 to 8: joint consensus, snapshots and InstallSnapshot, client interaction and linearizable semantics · 3 hours

**Before reading, attempt these two questions.**

1. Why can a cluster not switch all servers directly from the old configuration to the new one?
2. A leader applies a client's command and crashes before replying; the client retries with the new leader. What stops the command from running twice?

**Worked example.** A cluster grows from S1, S2, S3 to S1, S2, S3, S4, S5. Suppose servers switched directly to the new configuration and at one moment S1 and S2 still use the old one while S3, S4 and S5 use the new one. Show that two leaders can be elected in one term, and state what joint consensus requires instead.

1. Under the old configuration a majority is 2 of 3: S1 and S2 can elect S1.
2. Under the new configuration a majority is 3 of 5: S3, S4 and S5 can elect S5 in the same term.
3. The two groups share no server, so nothing stops both elections.
4. In the joint configuration an election or a commit needs a majority of the old set and, separately, a majority of the new set: at least 2 of S1 to S3 and at least 3 of S1 to S5.

Answer: S1 (old majority) and S5 (new majority) can both win the same term. Joint consensus prevents this by requiring both majorities for every decision during the change.

**Now you, with some steps given.** A cluster moves from the old configuration A, B, C to the new configuration C, D, E and is in the joint phase. Which of these groups of servers can commit an entry: A B C; B C D; A B D E; C D E? What is the smallest group that can?

1. A decision needs 2 of A, B, C and 2 of C, D, E.
2. A B C has 3 of the old set but only 1 of the new set, so it cannot.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how Raft gives clients linearizable results despite retries and deposed leaders.

Sit it: `make sit UNIT=SYS-601/raft/u02`
