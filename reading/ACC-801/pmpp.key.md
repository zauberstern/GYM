# Programming Massively Parallel Processors: A Hands-on Approach: Answer Key

`ACC-801` · [assignment sheets](pmpp.md) · [test forms](pmpp.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Blocks, warps and the SIMT execution model

**Opening questions**

1. $200/32 = 6.25$, so 7 warps (224 slots). The last warp has 8 live threads and 24 idle slots.
2. All threads of a warp share one fetched instruction stream. When they disagree on the branch, the warp runs both sides one after the other with the non-participating threads masked off, so the warp pays for the sum of both sides while each thread does useful work on only one.

**The steps left to you**

1. Compute the registers one block needs and how many whole blocks fit in 65536.
2. Take the smallest of the three limits.
3. Occupancy is resident threads divided by 1536.

Answer: One block needs $256 * 48 = 12288$ registers, so $65536/12288 = 5.33$ gives 5 blocks. Registers bind. Resident threads are $5 * 256 = 1280$, an occupancy of $1280/1536 = 83.3$%.

**Form A**

- **a1.** Threads allow $2048/384 = 5.33$, so 5 blocks. Registers: one block needs $384 * 40 = 15360$, and $65536/15360 = 4.27$, so 4 blocks. Registers bind; occupancy is $4 * 384/2048 = 75$%. For 5 blocks, $1920 r \le 65536$ gives $r \le 34.1$, so 34 registers per thread ($1920 * 34 = 65280$ fits, $1920 * 35 = 67200$ does not).
- **a2.** The warp runs until its longest thread ends: $100 * 6 = 600$ cycles. Thread-cycles $32 * 600 = 19200$; useful $(4 * 100 + 28 * 10) * 6 = 4080$, a share of 21.25%. Before: $8 * 600 = 4800$ warp-cycles. After: 32 long threads fill 1 warp (600) and 224 short threads fill 7 warps of 60 cycles (420), total 1020, a factor of about 4.7.

**Form B**

- **b1.** Threads allow $1536/512 = 3$ blocks. Registers: one block needs $512 * 36 = 18432$, and $49152/18432 = 2.67$, so 2 blocks. Registers bind; occupancy is $1024/1536 = 66.7$%. For 3 blocks, $1536 r \le 49152$ gives $r \le 32$, so 32 registers per thread.
- **b2.** The warp takes $64 * 5 = 320$ cycles. Thread-cycles $32 * 320 = 10240$; useful $(2 * 64 + 30 * 8) * 5 = 1840$, a share of about 18.0%. Before: $16 * 320 = 5120$ warp-cycles. After: 32 long threads fill 1 warp (320) and 480 short threads fill 15 warps of 40 cycles (600), total 920, a factor of about 5.6.

**Explanation: one point for each**

- A block is split into warps of fixed size, and all threads of a warp execute the same instruction at the same time on different data.
- When threads of a warp take different control paths the warp executes each path in turn with the other threads masked, so time is the sum of the paths.
- Divergence depends on the data inside one warp, so regrouping or sorting the input, or turning a branch into arithmetic, can remove it.
- A multiprocessor keeps many more warps resident than it can execute at once and switches to a ready warp while others wait on memory, which hides memory latency.
- The number of resident warps is capped by threads, blocks, registers and shared memory per multiprocessor, so a kernel that uses too many registers or too much shared memory per block lowers occupancy and leaves latency exposed.

## u02: Memory on a GPU: registers, shared memory, global memory and coalescing

**Opening questions**

1. Pattern 1 touches $32 * 4 = 128$ contiguous bytes: 1 transaction. Pattern 2 has a stride of 128 bytes, so every thread lands in a different transaction: 32 transactions.
2. It performs 2 floating-point operations for every 8 bytes it loads in single precision, 0.25 operations per byte. Throughput cannot exceed memory bandwidth times that ratio, which is far below the arithmetic peak, and more threads only queue for the same bandwidth.

**The steps left to you**

1. Count how many 128-byte transactions cover bytes 0 to 748.
2. Divide the 128 useful bytes by the bytes fetched.
3. Repeat for the structure of arrays, where the 32 values are contiguous.

Answer: Array of structures: 6 transactions, 768 bytes fetched, $128/768 = 16.7$% used. Structure of arrays: 1 transaction, 100% used.

**Form A**

- **a1.** Naive: $18/(36 + 4) = 0.45$ operations per byte, bound $300 * 0.45 = 135$ GFLOP/s. Tiled: $18/8 = 2.25$ operations per byte, bound $675$ GFLOP/s, five times higher. $675 < 6000$, so the tiled kernel is still limited by memory (the change of regime is at $6000/300 = 20$ operations per byte).
- **a2.** K1 reads 32 neighbours in one row: 128 contiguous bytes, 1 transaction, 1 byte fetched per useful byte. K2 reads one element from each of 32 rows, $1024 * 4 = 4096$ bytes apart: 32 transactions, $32 * 128 = 4096$ bytes fetched for 128 useful, 32 bytes fetched per useful byte.

**Form B**

- **b1.** Naive: $14/(56 + 8) = 0.21875$ operations per byte, bound $500 * 0.21875 = 109.4$ GFLOP/s. Tiled: $14/16 = 0.875$ operations per byte, bound $437.5$ GFLOP/s, four times higher. $437.5 < 4000$, so the tiled kernel is still limited by memory (the change of regime is at $4000/500 = 8$ operations per byte).
- **b2.** Array of structures: the records span $32 * 64 = 2048$ bytes and every 128-byte transaction holds two records, so 16 transactions; used bytes are $32 * 16 = 512$, a share of 25%. Structure of arrays: `x` is 256 contiguous bytes (2 transactions) and `y` likewise, 4 transactions, 512 bytes fetched, 100% used.

**Explanation: one point for each**

- A kernel limited by memory can do no more operations per second than bandwidth times its operations per byte of global traffic.
- Tiling loads a block of data from global memory once and reuses each element many times from shared memory, which raises operations per byte without changing the arithmetic.
- The loads into the tile should be coalesced: neighbouring threads read neighbouring addresses, so a warp is served by few transactions.
- The gain ends when the kernel reaches the arithmetic peak, after which a larger tile buys nothing.
- Shared memory per block is limited and counts against the resident blocks per multiprocessor, so a larger tile can lower occupancy and must be measured, not assumed.
