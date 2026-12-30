# Programming Massively Parallel Processors: A Hands-on Approach: Assignment Sheets

`ACC-801` · Wen-mei W. Hwu, David B. Kirk and Izzat El Hajj · Morgan Kaufmann (Elsevier), 2022, fourth edition; chapter numbers as on the publisher's page · [course reading page](README.md) · [test forms](pmpp.tests.md) · [answer key](pmpp.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Blocks, warps and the SIMT execution model

`ACC-801/pmpp/u01` · read: Chapter 4 (Compute Architecture and Scheduling) · 5 hours

The edition's own exercises: The end-of-chapter exercises of chapter 4 on warp counts, divergence and resident blocks

**Before reading, attempt these two questions.**

1. A kernel is launched with blocks of 200 threads on a device whose warps hold 32 threads. How many warps does each block occupy, and how many thread slots of the last warp stay idle?
2. Why can a data-dependent `if` with an `else` cost a warp more time than the same branch costs a scalar core?

**Worked example.** A warp of 32 threads runs `if (x[i] > 0) A(); else B();` where path A costs 40 cycles and path B costs 10. In each of 4 warps, 8 threads take A and 24 take B. How many cycles does one warp spend on the branch, what share of its thread-cycles does useful work, and how many warp-cycles do the 128 threads need in total before and after the input is regrouped so that every warp is uniform?

1. A divergent warp executes both paths in turn: $40 + 10 = 50$ cycles.
2. It offers $32 * 50 = 1600$ thread-cycles. Useful work is $8 * 40 + 24 * 10 = 560$ thread-cycles, a share of $560/1600 = 0.35$.
3. Before regrouping all 4 warps diverge: $4 * 50 = 200$ warp-cycles.
4. After regrouping, the 32 threads that take A fill one warp (40 cycles) and the 96 that take B fill three warps (10 cycles each): $40 + 30 = 70$ warp-cycles.

Answer: 50 cycles per divergent warp with 35% of thread-cycles useful; 200 warp-cycles before regrouping and 70 after, a factor of about 2.9.

**Now you, with some steps given.** Each streaming multiprocessor of a device can hold at most 1536 resident threads, 32 resident blocks and 65536 registers. A kernel uses blocks of 256 threads and 48 registers per thread. How many blocks are resident per multiprocessor, which limit binds, and what is the occupancy as a share of the thread limit?

1. The thread limit alone allows $1536/256 = 6$ blocks, and the block limit of 32 is not reached.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain what single instruction, multiple thread execution means for how a GPU runs a block of threads, and why both control divergence and occupancy affect throughput.

Sit it: `make sit UNIT=ACC-801/pmpp/u01`

<a id="u02"></a>

## u02: Memory on a GPU: registers, shared memory, global memory and coalescing

`ACC-801/pmpp/u02` · read: Chapters 5 and 6 (Memory Architecture and Data Locality; Performance Considerations) · 5 hours

The edition's own exercises: The end-of-chapter exercises of chapter 5 on tiled matrix multiplication and of chapter 6 on coalescing

**Before reading, attempt these two questions.**

1. A kernel reads 4-byte elements. In pattern 1, thread `t` of a warp reads element `base + t`; in pattern 2 it reads element `base + 32 * t`. With `base` aligned and memory served in 128-byte transactions, how many transactions does one warp of 32 threads need in each pattern?
2. A matrix multiplication kernel reads both operands of every multiply-add from global memory. Why does it run far below the arithmetic peak of the device, whatever the number of threads?

**Worked example.** A naive single-precision matrix multiplication kernel loads two 4-byte operands from global memory for each multiply and add (2 floating-point operations). Global memory delivers 400 GB/s and the arithmetic peak is 8000 GFLOP/s. Give the throughput bound of the naive kernel, the bound of a version tiled with tiles of width 16 held in shared memory, and the smallest tile width at which the kernel stops being limited by memory.

1. Naive: 2 operations per 8 bytes is 0.25 operations per byte, so the bound is $400 * 0.25 = 100$ GFLOP/s.
2. With tile width $T$ each element loaded from global memory is used $T$ times from shared memory, so global traffic per operation falls by a factor $T$.
3. For $T = 16$ the ratio is $0.25 * 16 = 4$ operations per byte and the bound is $400 * 4 = 1600$ GFLOP/s.
4. Memory stops limiting when $400 * 0.25 T \ge 8000$, that is $T \ge 80$.
5. Two tiles of width 80 need $2 * 80 * 80 * 4 = 51200$ bytes of shared memory per block, which must be checked against the device limit and its effect on occupancy.

Answer: Naive bound 100 GFLOP/s (1.25% of peak); tile width 16 gives 1600 GFLOP/s (20% of peak); tile width 80 reaches the arithmetic peak if 51.2 KB of shared memory per block is available.

**Now you, with some steps given.** A particle record holds 6 single-precision fields (24 bytes) and field `x` comes first. A kernel reads only `x` for 32 consecutive particles per warp, starting at an aligned address, and memory is served in 128-byte transactions. For an array of structures and for a structure of arrays, give the number of transactions per warp and the share of the fetched bytes that the kernel uses.

1. In the array of structures the 32 values of `x` sit 24 bytes apart, so the last one starts at byte $31 * 24 = 744$ and ends at byte 748.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why tiling with shared memory speeds up a kernel that is limited by global memory, and what limits the gain.

Sit it: `make sit UNIT=ACC-801/pmpp/u02`
