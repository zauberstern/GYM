# Spanner: Google's Globally-Distributed Database: Answer Key

`SYS-601` · [assignment sheets](spanner.md) · [test forms](spanner.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: TrueTime, commit wait and timestamped reads

**Opening questions**

1. An interval from earliest to latest. The promise is that the true time at the moment of the call lies inside the interval.
2. It waits until its commit timestamp is certainly in the past everywhere. A transaction that starts after the first one has finished then always gets a larger timestamp, which gives external consistency.

**The steps left to you**

1. Work out what the faulty node's clock reads at true time 1009 and the interval it reports.
2. Take the latest value as s2 and compare it with s1.
3. Describe the result of a snapshot read at a timestamp between s2 and s1.

Answer: The faulty clock reads 999, the interval is [995, 1003] and s2 = 1003, which is below s1 = 1004 although T2 started after T1 finished. A snapshot read between the two timestamps sees T2's writes without T1's: external consistency is broken, which is why a clock outside its bound must be removed.

**Form A**

- **a1.** Local clock 4997, interval [4990, 5004], s = 5004. Wait until local clock minus 7 exceeds 5004: local clock past 5011, true time past 5014. The wait is 14 ms, twice the bound. Replication covers 10 ms of it, so commit wait adds 4 ms.
- **a2.** Safe time is the smaller of the Paxos safe time, 120, and the transaction-manager safe time, which is one below the lowest prepare timestamp: 104. So safe time is 104. The read at 100 is served at once. The read at 110 must wait until the prepared transaction commits or aborts, because that transaction's commit timestamp is at least 105 and could be below 110.

**Form B**

- **b1.** Local clock 802, interval [799, 805], s = 805. Wait until local clock minus 3 exceeds 805: local clock past 808, true time past 806. The wait is 6 ms, twice the bound. Replication takes 9 ms, longer than the wait, so commit wait adds nothing.
- **b2.** Transaction-manager safe time is one below the lowest prepare timestamp: 299. Safe time is the smaller of 340 and 299, so 299: reads at 299 or below are served, a read at 300 waits. After the first transaction is resolved the lowest prepare timestamp is 325, so safe time becomes the smaller of 340 and 324, which is 324.

**Explanation: one point for each**

- TrueTime returns an interval that is guaranteed to contain true time, built from GPS and atomic clock references.
- A leader assigns a commit timestamp no smaller than the latest value of the interval at commit time.
- It then waits until the earliest value of a fresh interval has passed that timestamp before releasing locks and replying.
- So if one transaction finishes before another starts, the first has the smaller timestamp: external consistency.
- Snapshot and read-only transactions read at a timestamp on any sufficiently up-to-date replica without locks; the price is a commit delay of about twice the error bound.
