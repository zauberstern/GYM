# Serializable Isolation for Snapshot Databases: Answer Key

`DBS-701` · [assignment sheets](cahill_ssi.md) · [test forms](cahill_ssi.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Dangerous structures and the serializable snapshot isolation algorithm

**Opening questions**

1. T1 -> T2, an rw-antidependency: T1 read the version from before T2's write, so in any equivalent serial order T1 must come before T2.
2. Two consecutive rw-antidependencies between concurrent transactions, Tin -> Tpivot -> Tout. The pivot has one coming in and one going out; Tin and Tout may be the same transaction.

**The steps left to you**

1. Find the second rw edge.
2. Check whether the edges form a cycle; if not, give the serial order.
3. Apply the rule: a transaction with both flags set triggers an abort.

Answer: Edges T1 -> T2 (on a) and T2 -> T3 (on b). T2 is the pivot. There is no cycle: the execution is equivalent to T1, T2, T3. The basic algorithm still aborts a transaction, a false positive. A check on commit order would spare it, since T3 does not commit first.

**Form A**

- **a1.** T2 -> T1 is an rw edge on y (T2's snapshot predates T1's write). T3 -> T2 is an rw edge on x (T3 does not see T2's write). T1 -> T3 is a wr edge on y (T3 read T1's committed y). Cycle T1 -> T3 -> T2 -> T1: not serializable. T2 is the pivot, with T3 coming in and T1 going out; T1 commits first of the three. Serializable SI aborts one transaction.
- **a2.** T2 -> T1 on h and T3 -> T2 on j. T2 is the pivot. There is no cycle: the execution is equivalent to the serial order T3, T2, T1. The algorithm still sees both flags set on T2 and aborts a transaction: a false positive.

**Form B**

- **b1.** T2 -> T1 on q, T3 -> T2 on s, T1 -> T3 on p. The edges form the cycle T1 -> T3 -> T2 -> T1, so the execution is not serializable. Every transaction has an incoming and an outgoing rw edge, so all three are pivots. Serializable SI aborts at least one of them.
- **b2.** T2 -> T1 on v and T1 -> T3 on u. T1 is the pivot. There is no cycle: the execution is equivalent to the serial order T2, T1, T3. The algorithm still sees both flags set on T1 and aborts a transaction: a false positive.

**Explanation: one point for each**

- Under snapshot isolation every cycle in the serialization graph contains two consecutive rw-antidependencies between concurrent transactions.
- The algorithm records reads with non-blocking SIREAD markers so that a later write by a concurrent transaction can be noticed, and it notices reads of items with newer versions.
- Each transaction keeps two flags, in-conflict and out-conflict; when both are set on one transaction it is a pivot and a transaction is aborted.
- The test looks at the two edges only, not at a full cycle, so it is cheap and has false positives.
- Readers and writers still do not block each other; the cost is extra aborts and bookkeeping that must outlive commit for transactions that overlapped.
