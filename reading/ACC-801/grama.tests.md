# Introduction to Parallel Computing: Test Forms

`ACC-801` · [assignment sheets](grama.md) · [answer key](grama.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Speedup, efficiency and the laws of Amdahl and Gustafson

`ACC-801/grama/u01`

**Form A**

- **a1.** A job takes 240 s on one node, of which 12 s cannot be parallelised. Under Amdahl's law give the speedup and efficiency on 16 nodes, the number of nodes needed for a speedup of 10, and the speedup limit.
- **a2.** A scaled run on 32 nodes takes 80 s of wall time, of which 4 s is serial. Give the Gustafson scaled speedup, the time the same work would take on one node, and the serial fraction of that one-node time.

**Form B**

- **b1.** A job takes 500 s on one node, of which 40 s cannot be parallelised. Under Amdahl's law give the speedup and efficiency on 24 nodes, the smallest number of nodes that reaches a speedup of 8, and the speedup limit.
- **b2.** A scaled run on 64 nodes takes 60 s of wall time, of which 6 s is serial. Give the Gustafson scaled speedup, the time the same work would take on one node, and the serial fraction of that one-node time.

**Explain (both forms).** Explain why Amdahl's law and Gustafson's law give different numbers for the same machine, and why they do not contradict each other.

## u02: Collective communication: broadcast, reduction, all-reduce and their cost models

`ACC-801/grama/u02`

**Form A**

- **a1.** Four nodes all-reduce a 200 MB buffer over links of 3.125 GB/s (320 microseconds per MB) with a 100-microsecond start-up per message. Give the ring all-reduce time ($2(p - 1)$ steps of $m/p$), the bytes each node sends in total, and the time of a tree reduction plus tree broadcast ($2 \log_2 p$ steps of $m$).
- **a2.** Thirty-two nodes all-reduce a 4096-byte buffer. A message costs 30 microseconds of start-up plus 0.002 microseconds per byte. Give the ring time ($2(p - 1)$ steps of $m/p$ bytes) and the tree time ($2 \log_2 p$ steps of $m$ bytes), and say which wins and why.

**Form B**

- **b1.** Eight nodes all-reduce a 400 MB buffer over links of 6.25 GB/s (160 microseconds per MB) with an 80-microsecond start-up per message. Give the ring all-reduce time ($2(p - 1)$ steps of $m/p$), the bytes each node sends in total, and the time of a tree reduction plus tree broadcast ($2 \log_2 p$ steps of $m$).
- **b2.** Sixty-four nodes all-reduce a 16384-byte buffer. A message costs 25 microseconds of start-up plus 0.001 microseconds per byte. Give the ring time ($2(p - 1)$ steps of $m/p$ bytes) and the tree time ($2 \log_2 p$ steps of $m$ bytes), and say which wins and why.

**Explain (both forms).** Explain the cost model of a ring all-reduce, and when a tree or an all-to-all exchange is the better choice.
