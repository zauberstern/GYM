# Serializable Isolation for Snapshot Databases: Assignment Sheets

`DBS-701` · Michael Cahill, Uwe Röhm, Alan Fekete · ACM SIGMOD 2008 · [course reading page](README.md) · [test forms](cahill_ssi.tests.md) · [answer key](cahill_ssi.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Dangerous structures and the serializable snapshot isolation algorithm

`DBS-701/cahill_ssi/u01` · read: Sections on background (snapshot isolation, write skew, the serialization graph) and on the Serializable SI algorithm (sections 2 and 3) · 6 hours

**Before reading, attempt these two questions.**

1. T1 reads item x and a concurrent transaction T2 writes x. In which direction does the dependency point in the serialization graph, and why?
2. Which pattern of such edges must appear in every non-serializable execution under snapshot isolation?

**Worked example.** All transactions run under snapshot isolation: each reads the snapshot taken at its begin time. T1 reads x and y and writes x. T2 reads x and y and writes y. They run concurrently and both try to commit. List the rw-antidependencies, name the pivot and say what Cahill's algorithm does.

1. T1 read y and T2 wrote y: T1 -> T2.
2. T2 read x and T1 wrote x: T2 -> T1.
3. Each transaction has an incoming and an outgoing rw edge, so each is a pivot, and the two edges form a cycle.
4. The algorithm sets the in-conflict and out-conflict flags as the reads and writes are seen; when a transaction has both flags set, one transaction of the structure is aborted.

Answer: Edges T1 -> T2 (on y) and T2 -> T1 (on x). Both are pivots; this is write skew. One of the two is aborted, and the other commits.

**Now you, with some steps given.** All transactions run under snapshot isolation: each reads the snapshot taken at its begin time. T1 begins at time 1, reads a and commits at 4. T2 begins at 2, writes a, reads b and commits at 5. T3 begins at 3, writes b and commits at 6. List the rw-antidependencies, name the pivot, decide whether the execution is serializable, and say what the basic algorithm does.

1. T1 read a and the concurrent T2 wrote a: T1 -> T2.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how serializable snapshot isolation detects non-serializable executions without read locks that block, and what it gives up.

Sit it: `make sit UNIT=DBS-701/cahill_ssi/u01`
