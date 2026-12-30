# FoundationDB: A Distributed Unbundled Transactional Key Value Store: Test Forms

`DBS-701` · [assignment sheets](fdb_simulation.md) · [answer key](fdb_simulation.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Deterministic simulation testing

`DBS-701/fdb_simulation/u01`

**Form A**

- **a1.** The simulator keeps the ready tasks in a list and, for every step, draws $x \leftarrow (a x + c) \bmod m$ and runs and removes the task at index $x \bmod n$, where $n$ is the number of tasks still in the list and indexes start at 0. The simulated disk holds one block, initially 0: a write puts a value in an unsynced buffer (replacing any value there), a sync makes the buffered value durable, and a crash discards the buffer. Here $a = 5$, $c = 3$, $m = 16$, the seed is $x = 7$, and the ready list is A: write 1; B: sync; C: write 2; D: crash; E: sync. Give the draws, the order in which the tasks run, the durable value at the end and what is in the buffer.
- **a2.** A bug shows up in one simulation run out of 20,000 on average, independently per seed. (a) What is the probability that a nightly batch of 100,000 seeds misses it? (b) A rarer bug has probability $10^{-5}$ per run: how many seeds are needed to catch it with probability 99%?

**Form B**

- **b1.** The simulator keeps the ready tasks in a list and, for every step, draws $x \leftarrow (a x + c) \bmod m$ and runs and removes the task at index $x \bmod n$, where $n$ is the number of tasks still in the list and indexes start at 0. The simulated disk holds one block, initially 0: a write puts a value in an unsynced buffer (replacing any value there), a sync makes the buffered value durable, and a crash discards the buffer. Here $a = 3$, $c = 7$, $m = 11$, the seed is $x = 4$, and the ready list is A: sync; B: write 7; C: crash; D: write 9; E: sync. Give the draws, the order in which the tasks run and the durable value at the end.
- **b2.** A bug shows up in one simulation run out of 50,000 on average, independently per seed. (a) What is the probability that a nightly batch of 100,000 seeds misses it? (b) A rarer bug has probability $5 \cdot 10^{-6}$ per run: how many seeds are needed to catch it with probability 95%?

**Explain (both forms).** Explain what makes a simulation test deterministic and why that property is worth designing the engine around.
