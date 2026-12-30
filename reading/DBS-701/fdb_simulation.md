# FoundationDB: A Distributed Unbundled Transactional Key Value Store: Assignment Sheets

`DBS-701` · Jingyu Zhou, Meng Xu, Alexander Shraer and others · ACM SIGMOD 2021 · [course reading page](README.md) · [test forms](fdb_simulation.tests.md) · [answer key](fdb_simulation.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Deterministic simulation testing

`DBS-701/fdb_simulation/u01` · read: Section on simulation testing (section 4), with the parts of the design section that describe the single-threaded actor model it rests on · 5 hours

**Before reading, attempt these two questions.**

1. A storage engine's code calls the system clock, spawns threads and iterates over a hash map with a randomly seeded hasher. Why does each of the three stop a failing test run from being replayed from its seed?
2. A simulated disk holds one block. The test writes A and syncs, then writes B, then crashes before a sync. Which contents may the block legally have after restart, if an unsynced write may be lost or kept?

**Worked example.** The simulator keeps the ready tasks in a list and, for every step, draws $x \leftarrow (a x + c) \bmod m$ and runs and removes the task at index $x \bmod n$, where $n$ is the number of tasks still in the list and indexes start at 0. The simulated disk holds one block, initially 0: a write puts a value in an unsynced buffer (replacing any value there), a sync makes the buffered value durable, and a crash discards the buffer. Here $a = 5$, $c = 3$, $m = 16$, the seed is $x = 4$, and the ready list is A: write 1; B: sync; C: write 2; D: crash; E: sync. Give the draws, the order in which the tasks run and the durable value at the end.

1. Draws: $5 \cdot 4 + 3 = 23 \bmod 16 = 7$, then 6, 1, 8, 11.
2. $7 \bmod 5 = 2$ picks C. The list is A B D E; $6 \bmod 4 = 2$ picks D. The list is A B E; $1 \bmod 3 = 1$ picks B. The list is A E; $8 \bmod 2 = 0$ picks A. E is left.
3. Order: C, D, B, A, E.
4. Disk: write 2 is buffered; the crash discards it; the sync has nothing to write; write 1 is buffered; the last sync makes 1 durable.

Answer: Draws 7, 6, 1, 8, 11. Order C, D, B, A, E. Durable value 1; the write of 2 was lost in the crash.

**Now you, with some steps given.** Same simulator, disk and task list as in the worked example, with seed $x = 6$. Give the draws, the order of the tasks and the durable value at the end.

1. Draws: $5 \cdot 6 + 3 = 33 \bmod 16 = 1$, then 8, 11, 10, 5.
2. $1 \bmod 5 = 1$ picks B first.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain what makes a simulation test deterministic and why that property is worth designing the engine around.

Sit it: `make sit UNIT=DBS-701/fdb_simulation/u01`
