# Programming Massively Parallel Processors: A Hands-on Approach: Test Forms

`ACC-801` · [assignment sheets](pmpp.md) · [answer key](pmpp.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Blocks, warps and the SIMT execution model

`ACC-801/pmpp/u01`

**Form A**

- **a1.** Each multiprocessor allows 2048 resident threads, 16 resident blocks and 65536 registers. A kernel uses blocks of 384 threads and 40 registers per thread. Give the resident blocks per multiprocessor, the limit that binds and the occupancy as a share of the thread limit. Then give the largest whole number of registers per thread at which the thread limit, not the register limit, decides.
- **a2.** A warp of 32 threads runs a loop whose trip count depends on the data: 4 threads need 100 iterations and 28 need 10. One iteration costs 6 cycles. How many cycles does the warp take, and what share of its thread-cycles is useful? For 8 such warps (256 threads), give the total warp-cycles before and after the threads are regrouped so that equal trip counts share a warp.

**Form B**

- **b1.** Each multiprocessor allows 1536 resident threads, 16 resident blocks and 49152 registers. A kernel uses blocks of 512 threads and 36 registers per thread. Give the resident blocks per multiprocessor, the limit that binds and the occupancy as a share of the thread limit. Then give the largest whole number of registers per thread at which the thread limit, not the register limit, decides.
- **b2.** A warp of 32 threads runs a loop whose trip count depends on the data: 2 threads need 64 iterations and 30 need 8. One iteration costs 5 cycles. How many cycles does the warp take, and what share of its thread-cycles is useful? For 16 such warps (512 threads), give the total warp-cycles before and after the threads are regrouped so that equal trip counts share a warp.

**Explain (both forms).** Explain what single instruction, multiple thread execution means for how a GPU runs a block of threads, and why both control divergence and occupancy affect throughput.

## u02: Memory on a GPU: registers, shared memory, global memory and coalescing

`ACC-801/pmpp/u02`

**Form A**

- **a1.** A 1D convolution with a 9-tap filter performs 9 multiplies and 9 adds per output in single precision; the filter sits in constant memory and causes no global traffic. The naive kernel loads 9 input values from global memory and writes 1 output per output element. A tiled kernel loads each input once into shared memory, so global traffic is one 4-byte read and one 4-byte write per output. With 300 GB/s of global bandwidth and a peak of 6000 GFLOP/s, give operations per byte and the throughput bound for each version, and say whether the tiled one is still limited by memory.
- **a2.** A matrix of 4-byte elements with 1024 columns is stored row by row. In kernel K1, thread `t` of a warp reads element `(r, t)`; in kernel K2, thread `t` reads element `(t, c)`. With aligned rows and 128-byte transactions, how many transactions does one warp of 32 threads need in each kernel, and how many bytes are fetched per useful byte?

**Form B**

- **b1.** A 1D convolution with a 7-tap filter performs 7 multiplies and 7 adds per output in double precision; the filter sits in constant memory and causes no global traffic. The naive kernel loads 7 input values from global memory and writes 1 output per output element. A tiled kernel loads each input once into shared memory, so global traffic is one 8-byte read and one 8-byte write per output. With 500 GB/s of global bandwidth and a peak of 4000 GFLOP/s, give operations per byte and the throughput bound for each version, and say whether the tiled one is still limited by memory.
- **b2.** A record holds 8 double-precision fields (64 bytes); `x` and `y` are the first two. A kernel reads `x` and `y` for 32 consecutive records per warp from an aligned start, with 128-byte transactions. For an array of structures and for a structure of arrays, how many transactions does the warp need, and what share of the fetched bytes is used?

**Explain (both forms).** Explain why tiling with shared memory speeds up a kernel that is limited by global memory, and what limits the gain.
