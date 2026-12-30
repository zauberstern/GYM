# FoundationDB: A Distributed Unbundled Transactional Key Value Store: Answer Key

`DBS-701` · [assignment sheets](fdb_simulation.md) · [test forms](fdb_simulation.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Deterministic simulation testing

**Opening questions**

1. Each makes the order or the result of operations depend on something outside the seed: wall-clock time, the operating system's thread scheduler, and a per-process random hash seed. The same seed can then take a different path.
2. A (the write of B was lost) or B (it happened to reach the disk). Anything else, or a mix of the two in a store that promises atomic block writes, is a bug.

**The steps left to you**

1. Pick the remaining four tasks from the shrinking list.
2. Run the disk model over the order.

Answer: Order B, A, E, C, D. The first sync does nothing, write 1 is buffered and made durable by the second sync, write 2 is buffered and discarded by the crash. Durable value 1.

**Form A**

- **a1.** Draws 6, 1, 8, 11, 10. Order B, C, E, D, A. Sync (nothing), write 2, sync makes 2 durable, crash (buffer empty), write 1 is buffered. Durable value 2; the buffer holds 1, not yet synced.
- **a2.** (a) $(1 - 1/20000)^{100000} \approx e^{-5} \approx 0.0067$, under 1%. (b) $n = \ln(0.01) / \ln(1 - 10^{-5}) \approx 460{,}500$ seeds.

**Form B**

- **b1.** Draws 8, 9, 1, 10, 4. Order D, B, C, A, E. Write 9 is buffered, write 7 replaces it in the buffer, the crash discards the buffer, and both syncs have nothing to write. Durable value 0: both writes were lost.
- **b2.** (a) $(1 - 1/50000)^{100000} \approx e^{-2} \approx 0.135$. (b) $n = \ln(0.05) / \ln(1 - 5 \cdot 10^{-6}) \approx 599{,}000$ seeds.

**Explanation: one point for each**

- All sources of nondeterminism (time, randomness, disk, network, scheduling) sit behind interfaces that the simulator implements.
- The simulation runs in one thread and takes every scheduling and fault decision from one seeded random number generator.
- The same seed therefore reproduces the same run exactly, so a failure seen once can be replayed and debugged.
- The simulator injects faults that are rare in production, such as crashes, lost or torn unsynced writes and delays, at a far higher rate, and can run faster than real time.
- It tests only what is behind the interfaces: a wrong model of the disk or the operating system, and bugs outside the simulated code, are not found.
