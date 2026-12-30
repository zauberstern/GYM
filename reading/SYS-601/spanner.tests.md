# Spanner: Google's Globally-Distributed Database: Test Forms

`SYS-601` · [assignment sheets](spanner.md) · [answer key](spanner.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: TrueTime, commit wait and timestamped reads

`SYS-601/spanner/u01`

**Form A**

- **a1.** The TrueTime error bound is 7 ms. A leader whose local clock is 3 ms behind true time picks a commit timestamp at true time 5000 ms. Give the interval TT.now() returns, the commit timestamp, and the true time at which commit wait ends. If replicating the write through Paxos takes 10 ms and runs during the wait, how much extra delay does commit wait add?
- **a2.** A replica has applied Paxos writes up to timestamp 120. Its group has one prepared but undecided two-phase-commit transaction with prepare timestamp 105. What is the replica's safe time? Can it serve a snapshot read at timestamp 100, and one at 110?

**Form B**

- **b1.** The TrueTime error bound is 3 ms. A leader whose local clock is 2 ms ahead of true time picks a commit timestamp at true time 800 ms. Give the interval TT.now() returns, the commit timestamp, and the true time at which commit wait ends. If replicating the write through Paxos takes 9 ms and runs during the wait, how much extra delay does commit wait add?
- **b2.** A replica has applied Paxos writes up to timestamp 340. Its group has two prepared but undecided two-phase-commit transactions with prepare timestamps 300 and 325. What is the replica's safe time? Up to which timestamp can it serve snapshot reads now, and what is the safe time once the first transaction has committed and been applied while nothing else changes?

**Explain (both forms).** Explain how TrueTime lets Spanner order transactions across datacentres without a central timestamp server.
