# Serializable Isolation for Snapshot Databases: Test Forms

`DBS-701` · [assignment sheets](cahill_ssi.md) · [answer key](cahill_ssi.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Dangerous structures and the serializable snapshot isolation algorithm

`DBS-701/cahill_ssi/u01`

**Form A**

- **a1.** All transactions run under snapshot isolation: each reads the snapshot taken at its begin time. T2 begins at time 1, reads x and y, writes x and commits at 6. T1 begins at 2, writes y and commits at 3. T3 begins at 4, reads x and y and commits at 5. List all dependencies between the three (rw, and wr where a transaction read another's committed write), name the pivot, and decide whether the execution is serializable.
- **a2.** All transactions run under snapshot isolation: each reads the snapshot taken at its begin time. T1 begins at time 1, reads g, writes h and commits at 4. T2 begins at 2, reads h, writes j and commits at 7. T3 begins at 3, reads j, writes e and commits at 6. List the rw-antidependencies, name the pivot, decide whether the execution is serializable and whether Cahill's algorithm aborts a transaction.

**Form B**

- **b1.** All transactions run under snapshot isolation: each reads the snapshot taken at its begin time. T1 reads p and writes q. T2 reads q and writes s. T3 reads s and writes p. All three overlap in time and each reads before any of them commits. List the rw-antidependencies, name every pivot, and decide whether the execution is serializable.
- **b2.** All transactions run under snapshot isolation: each reads the snapshot taken at its begin time. T1 begins at time 1, reads u, writes v and commits at 5. T2 begins at 2, reads v and z, writes nothing and commits at 6. T3 begins at 3, writes u and commits at 4. List the rw-antidependencies, name the pivot, decide whether the execution is serializable and whether Cahill's algorithm aborts a transaction.

**Explain (both forms).** Explain how serializable snapshot isolation detects non-serializable executions without read locks that block, and what it gives up.
