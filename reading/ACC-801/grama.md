# Introduction to Parallel Computing: Assignment Sheets

`ACC-801` · Ananth Grama, Anshul Gupta, George Karypis and Vipin Kumar · Addison-Wesley, 2003, second edition; chapter titles as on the authors' contents page · [course reading page](README.md) · [test forms](grama.tests.md) · [answer key](grama.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Speedup, efficiency and the laws of Amdahl and Gustafson

`ACC-801/grama/u01` · read: Chapter 5 (Analytical Modeling of Parallel Programs): performance metrics, the effect of granularity, scalability and minimum execution time · 5 hours

The edition's own exercises: The chapter 5 problems on speedup, efficiency and isoefficiency

**Before reading, attempt these two questions.**

1. A program spends 10% of its single-processor time in code that cannot be parallelised. What speedup does Amdahl's law give on 9 processors, and what is the limit as the processor count grows?
2. Define parallel efficiency, and say what it means for a parallel system to be cost-optimal.

**Worked example.** A training step takes 100 s on one GPU, of which 8 s is serial input handling. Give the Amdahl speedup and efficiency on 8 GPUs. Separately, a scaled run on 8 GPUs is observed to spend 8% of its wall time in serial work; give the Gustafson scaled speedup, and say why the two numbers differ.

1. Amdahl takes the serial share of the one-GPU time: $f = 0.08$.
2. $S = 1/(0.08 + 0.92/8) = 1/0.195 = 5.13$, and efficiency is $5.13/8 = 64$%.
3. Gustafson takes the serial share $s$ of the parallel run's wall time: $S = s + p(1 - s) = 0.08 + 8 * 0.92 = 7.44$.
4. The second run does more work: its parallel part has grown with the machine, so its serial share measured on one GPU would be far below 8%.

Answer: Amdahl: 5.13 times, 64% efficiency, for a fixed problem. Gustafson: 7.44 times for a problem scaled with the machine. The fractions are measured against different baselines.

**Now you, with some steps given.** A job's time on $p$ nodes is modelled as $T_p = 4 + 96/p + 0.5(p - 1)$ seconds, where the last term is communication overhead. Give the speedup at $p = 8$ and at $p = 16$, and the whole number of nodes that minimises the time.

1. $T_1 = 100$ s. At $p = 8$: $4 + 12 + 3.5 = 19.5$ s, a speedup of 5.13.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why Amdahl's law and Gustafson's law give different numbers for the same machine, and why they do not contradict each other.

Sit it: `make sit UNIT=ACC-801/grama/u01`

<a id="u02"></a>

## u02: Collective communication: broadcast, reduction, all-reduce and their cost models

`ACC-801/grama/u02` · read: Chapter 4 (Basic Communication Operations), with the communication cost model of chapter 2 (Parallel Programming Platforms) · 5 hours

The edition's own exercises: The chapter 4 problems on broadcast and all-to-all costs for rings and hypercubes

**Before reading, attempt these two questions.**

1. A message of $m$ bytes costs $t_s + t_w m$ to send. With a start-up time of 20 microseconds, 0.01 microseconds per byte and a 1000-byte message, how long does a one-to-all broadcast among 16 nodes take when the number of informed nodes doubles in every step?
2. For a large buffer, why does a ring all-reduce finish sooner than reducing to one root over a tree and broadcasting the result back?

**Worked example.** Eight GPUs all-reduce a 1 GB gradient buffer. Each link carries 12.5 GB/s (0.08 s per GB) and a message has a start-up time of 50 microseconds. Give the time of a ring all-reduce, which takes $2(p - 1)$ steps of one chunk of size $m/p$ each, and of a tree reduction followed by a tree broadcast, which takes $2 \log_2 p$ steps of the whole buffer.

1. Ring: $2 * 7 = 14$ steps, each sending $1/8$ GB.
2. One ring step costs $0.00005 + 0.08/8 = 0.01005$ s, so the ring takes $14 * 0.01005 = 0.1407$ s.
3. Tree: $2 * 3 = 6$ steps, each sending 1 GB.
4. One tree step costs $0.00005 + 0.08 = 0.08005$ s, so the tree takes $6 * 0.08005 = 0.4803$ s.

Answer: Ring 0.141 s, tree 0.480 s: the ring is about 3.4 times faster, and each node sends $14/8 = 1.75$ GB in total.

**Now you, with some steps given.** With the same links (80 microseconds per MB) and the same 50-microsecond start-up, 16 GPUs all-reduce a 64 MB buffer. Give the ring time and the tree time under the same two models, and the buffer size at which the two are equal.

1. Ring: $2 * 15 = 30$ steps of a 4 MB chunk, each $50 + 320 = 370$ microseconds.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain the cost model of a ring all-reduce, and when a tree or an all-to-all exchange is the better choice.

Sit it: `make sit UNIT=ACC-801/grama/u02`
