# Spanner: Google's Globally-Distributed Database: Assignment Sheets

`SYS-601` · James C. Corbett, Jeffrey Dean and others · OSDI 2012 conference version, 14 pages · [course reading page](README.md) · [test forms](spanner.tests.md) · [answer key](spanner.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: TrueTime, commit wait and timestamped reads

`SYS-601/spanner/u01` · read: Sections 2 to 4: implementation (spanservers, Paxos groups, directories), the TrueTime API, concurrency control (timestamps, commit wait, safe time, read-only transactions) · 4 hours

**Before reading, attempt these two questions.**

1. What does a call to TT.now() return, and what does it promise?
2. Why does a Spanner leader wait before making a read-write transaction's commit visible?

**Worked example.** The TrueTime error bound is 4 ms, so intervals are 8 ms wide. A leader whose local clock is 2 ms ahead of true time picks a commit timestamp at true time 1000 ms. Find the timestamp and the true time at which commit wait ends, and show that a transaction starting after that gets a larger timestamp.

1. Local clock reads 1002, so TT.now() returns [998, 1006]. The commit timestamp is the latest value, s = 1006.
2. Commit wait lasts until TT.now().earliest is greater than 1006, that is local clock minus 4 greater than 1006: local clock past 1010, true time past 1008.
3. The wait is 8 ms, twice the error bound.
4. A later transaction starts at true time t greater than 1008. Its timestamp is at least the latest value of its own interval, which is at least t, so it is greater than 1006.

Answer: s = 1006 ms; commit wait ends at true time 1008 ms, 8 ms later; any transaction that starts afterwards gets a timestamp above 1006.

**Now you, with some steps given.** The claimed error bound is 4 ms, but one node's clock is in fact 10 ms behind true time. T1 commits on a healthy node with an exact clock, starting commit at true time 1000 ms. T2 starts on the faulty node at true time 1009 ms, after T1 has finished. Find both timestamps and say what a snapshot read between them sees.

1. Healthy node: interval [996, 1004], so T1 gets s1 = 1004 and commit wait ends at true time 1008.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how TrueTime lets Spanner order transactions across datacentres without a central timestamp server.

Sit it: `make sit UNIT=SYS-601/spanner/u01`
