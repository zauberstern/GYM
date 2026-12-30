# Introduction to Parallel Computing: Answer Key

`ACC-801` · [assignment sheets](grama.md) · [test forms](grama.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Speedup, efficiency and the laws of Amdahl and Gustafson

**Opening questions**

1. $S(9) = 1/(0.1 + 0.9/9) = 1/0.2 = 5$. The limit is $1/0.1 = 10$.
2. Efficiency is speedup divided by the number of processors. A system is cost-optimal when processors times parallel time grows at the same rate as the best serial time, so efficiency stays bounded away from zero.

**The steps left to you**

1. Evaluate the model at $p = 16$.
2. Set the derivative $-96/p^2 + 0.5$ to zero and compare the whole numbers on either side.

Answer: At 16 nodes $T = 4 + 6 + 7.5 = 17.5$ s, speedup 5.71. The derivative vanishes at $p = 13.9$; $T_{13} = 17.38$ s and $T_{14} = 17.36$ s, so 14 nodes, with a speedup of about 5.76.

**Form A**

- **a1.** $f = 12/240 = 0.05$. $S(16) = 1/(0.05 + 0.95/16) = 1/0.109375 = 9.14$, efficiency 57%. For $S = 10$: $0.05 + 0.95/p = 0.1$, so $p = 19$. Limit $1/0.05 = 20$.
- **a2.** $s = 4/80 = 0.05$, so $S = 0.05 + 32 * 0.95 = 30.45$. One node: $4 + 32 * 76 = 2436$ s (and $2436/80 = 30.45$). Serial fraction of the one-node time: $4/2436 = 0.16$%.

**Form B**

- **b1.** $f = 40/500 = 0.08$. $S(24) = 1/(0.08 + 0.92/24) = 1/0.11833 = 8.45$, efficiency 35%. For $S = 8$: $0.08 + 0.92/p = 0.125$, so $p = 20.4$ and 21 nodes are needed. Limit $1/0.08 = 12.5$.
- **b2.** $s = 6/60 = 0.1$, so $S = 0.1 + 64 * 0.9 = 57.7$. One node: $6 + 64 * 54 = 3462$ s (and $3462/60 = 57.7$). Serial fraction of the one-node time: $6/3462 = 0.17$%.

**Explanation: one point for each**

- Amdahl fixes the problem size and asks how much faster it runs; the serial share is measured on one processor.
- Its speedup is bounded by one over the serial share however many processors are added.
- Gustafson fixes the run time and lets the problem grow with the machine; the serial share is measured in the parallel run.
- Its scaled speedup grows almost linearly because the parallel part of the work grows while the serial part does not.
- Both are the same accounting of serial and parallel time under different assumptions about the workload, and neither includes communication overhead, which a real measurement must add.

## u02: Collective communication: broadcast, reduction, all-reduce and their cost models

**Opening questions**

1. Doubling reaches 16 nodes in $\log_2 16 = 4$ steps. Each step costs $20 + 0.01 * 1000 = 30$ microseconds, so 120 microseconds.
2. The ring splits the buffer into one chunk per node and every node sends and receives one chunk per step on its own link, so each node moves about twice the buffer in total. The tree moves the whole buffer in each of its $2 \log_2 p$ steps, so its per-byte cost is higher by about a factor $\log_2 p$.

**The steps left to you**

1. Multiply out the ring time.
2. Tree: $2 * 4 = 8$ steps of the whole 64 MB buffer.
3. Set $30(50 + 80m/16) = 8(50 + 80m)$ and solve for $m$ in MB.

Answer: Ring $30 * 370 = 11100$ microseconds (11.1 ms). Tree $8 * (50 + 5120) = 41360$ microseconds (41.4 ms). Equal when $1500 + 150m = 400 + 640m$, that is $m = 2.24$ MB; below that the tree's fewer start-ups win.

**Form A**

- **a1.** Ring: 6 steps of 50 MB, each $100 + 16000 = 16100$ microseconds, total 96.6 ms; each node sends $6 * 50 = 300$ MB. Tree: 4 steps of 200 MB, each $100 + 64000 = 64100$ microseconds, total 256.4 ms.
- **a2.** Ring: 62 steps of 128 bytes, each $30 + 0.256 = 30.256$ microseconds, total 1875.9 microseconds. Tree: 10 steps of 4096 bytes, each $30 + 8.192 = 38.192$ microseconds, total 381.9 microseconds. The tree wins by about 4.9 times because start-up dominates a small message and the tree has far fewer steps.

**Form B**

- **b1.** Ring: 14 steps of 50 MB, each $80 + 8000 = 8080$ microseconds, total 113.1 ms; each node sends $14 * 50 = 700$ MB. Tree: 6 steps of 400 MB, each $80 + 64000 = 64080$ microseconds, total 384.5 ms.
- **b2.** Ring: 126 steps of 256 bytes, each $25 + 0.256 = 25.256$ microseconds, total 3182.3 microseconds. Tree: 12 steps of 16384 bytes, each $25 + 16.384 = 41.384$ microseconds, total 496.6 microseconds. The tree wins by about 6.4 times because start-up dominates a small message and the tree has far fewer steps.

**Explanation: one point for each**

- A message of $m$ bytes is modelled as a start-up time plus a per-byte time, so a collective's cost is its number of steps times start-up plus the bytes moved on the busiest link times the per-byte time.
- A ring all-reduce is a reduce-scatter followed by an all-gather: $2(p - 1)$ steps, each moving one chunk of $m/p$ per node.
- Its per-byte cost is about $2m$ per node whatever the node count, which is why it suits large gradient buffers.
- Its start-up cost grows linearly with the node count, so for small messages or many nodes a tree with $2 \log_2 p$ steps is faster.
- An all-to-all exchange sends a different block from every node to every other node, so its traffic grows with $p$ times the block size per node and it stresses the fabric's bisection, not one ring of links.
