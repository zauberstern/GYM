# Operating Systems: Three Easy Pieces: Answer Key

`SIL-701` · [assignment sheets](ostep.md) · [test forms](ostep.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: CPU scheduling: FIFO, SJF, STCF, round robin and MLFQ

**Opening questions**

1. FIFO: completions 100, 110, 120, average 110 ms. SJF: completions 10, 20, 120, average 50 ms.
2. Response time gets better because every job runs within one round. Turnaround gets worse because every job is stretched out to near the end of the schedule.

**The steps left to you**

1. At 7 choose the shorter of the waiting jobs B and C.
2. Compute completion minus arrival for each job.
3. Response time is first run minus arrival.

Answer: Order A, C, B with completions 7, 8, 12. Turnaround A 7, C 4, B 10, average 7 ms. Response A 0, C 3, B 6, average 3 ms.

**Form A**

- **a1.** Schedule: A 0 to 1, B 1 to 3, C 3 to 5, B 5 to 6, D 6 to 7, B 7 to 9, A 9 to 16. Completions: C 5, D 7, B 9, A 16. Turnarounds 16, 8, 2, 1; average $27/4 = 6.75$ ms.
- **a2.** Slices: A 0-2, B 2-4, C 4-6, A 6-8, B 8-9, C 9-11, A 11-12, C 12-16. Completions B 9, A 12, C 16; average $37/3 \approx 12.33$ ms. SJF gives 3, 8, 16, average 9 ms, so round robin is about 3.33 ms worse.

**Form B**

- **b1.** Schedule: A 0 to 2, B 2 to 3, C 3 to 4, B 4 to 7, D 7 to 10, A 10 to 17. Completions: C 4, B 7, D 10, A 17. Turnarounds 17, 5, 1, 5; average $28/4 = 7$ ms.
- **b2.** Slices: A 0-3, B 3-5, C 5-8, A 8-11, C 11-14, C 14-15. Completions B 5, A 11, C 15; average $31/3 \approx 10.33$ ms. SJF gives 2, 8, 15, average $25/3 \approx 8.33$ ms, so round robin is 2 ms worse.

**Explanation: one point for each**

- A new job enters the top queue, so it is treated as short until it proves otherwise.
- A job that uses up its allotment at a level is moved down, so long CPU-bound jobs sink.
- Jobs in a higher queue always run before lower ones, and jobs in the same queue share by round robin.
- A periodic boost moves every job back to the top queue, which prevents starvation and lets a job that turned interactive recover.
- Allotment is counted as total CPU time used at a level, not per quantum, so giving up the CPU just before the quantum ends does not keep a job on top.

## u02: Paging, TLBs and multi-level page tables

**Opening questions**

1. $2^{20}$ entries of 4 bytes each: 4 MiB per process.
2. The TLB must be flushed, or the new process would use the old one's translations. An identifier lets entries of several processes coexist, so the switch does not cost a run of misses.

**The steps left to you**

1. Write 0x3E59 in binary and cut it 4, 6, 6.
2. Follow the two entries.
3. Compute frame times 64 plus offset.

Answer: Directory index 3, table index 57, offset 25; physical address $113 \cdot 64 + 25 = 7257$, which is 0x1C59. A miss costs 2 memory references, one per level.

**Form A**

- **a1.** Offset 14 bits, page number 34 bits, $2^{11}$ entries per page. $34 = 1 + 11 + 11 + 11$, so 4 levels with a 1-bit top level. One touched page needs one table per level: $4 \cdot 16$ KiB $= 64$ KiB. A linear table would need $2^{34} \cdot 8$ bytes $= 128$ GiB.
- **a2.** The first page holds $(4096-3840)/4 = 64$ elements; the other 4936 need 4 full pages of 1024 and one partial page, so 6 pages and 6 misses. Hit rate $4994/5000 = 99.88$ percent. With 4 entries the six pages cycle through and each has been evicted when it comes round again: 6 misses in the second pass.

**Form B**

- **b1.** Offset 13 bits, page number 27 bits, $2^{10}$ entries per page. $27 = 7 + 10 + 10$, so 3 levels with a 7-bit top level. One touched page needs $3 \cdot 8$ KiB $= 24$ KiB. A linear table would need $2^{27} \cdot 8$ bytes $= 1$ GiB.
- **b2.** The first page holds $(4096-4000)/8 = 12$ elements; the other 2988 need 5 full pages of 512 and one partial page, so 7 pages and 7 misses. Hit rate $2993/3000 \approx 99.77$ percent. Seven pages fit in 8 entries, so the second pass has 0 misses.

**Explanation: one point for each**

- A linear table needs an entry for every virtual page, used or not, so its size follows the address-space size.
- A multi-level table allocates lower-level tables only for regions in use, so its size follows the memory actually mapped.
- The price is one extra memory reference per level on every TLB miss, and more complex lookup code or hardware.
- The TLB caches recent page-number-to-frame translations, so most accesses skip the walk entirely.
- TLB reach is entries times page size; a program that touches more pages than that in a tight loop pays for walks, which larger pages reduce.

## u03: Locks, condition variables and deadlock

**Opening questions**

1. A signal only makes the waiter runnable. Before it reacquires the lock another thread can run and change the state, so the condition may be false again.
2. X must come before Y and Z is unconstrained: XYZ, XZY or ZXY. At the end s1 is 1 and s2 is 0.

**The steps left to you**

1. Place the whole submit call in that gap and say what `signal` does when nobody waits.
2. State the value of `jobs` while the worker sleeps.
3. State the rule the code breaks.

Answer: Worker tests and sees 0; submitter sets `jobs` to 1 and signals with no waiter, so the signal is lost; worker then waits forever with `jobs == 1`. The condition must be tested with the same lock held that `wait` releases, and in a `while` loop.

**Form A**

- **a1.** Worker takes m and sees `jobs == 0`. Before the worker reaches `wait`, the submitter signals; nobody is waiting, so the signal is lost. The worker waits and releases m; the submitter then locks, sets `jobs` to 1 and unlocks. The worker sleeps with `jobs == 1`. Fix: signal after changing the state, with m held (lock, increment, signal, unlock).
- **a2.** T1 takes A, T2 takes B, T3 takes C; then T1 waits for B, T2 for C, T3 for A: a cycle. A total lock order removes circular wait. Change T3 to take A then C; every thread then acquires in the order A, B, C and no cycle can form.

**Form B**

- **b1.** Worker sees `jobs == 0` and unlocks m. Before it reaches `block_until_signal`, the submitter locks, sets `jobs` to 1, signals with no sleeper, and unlocks. The worker then blocks forever with `jobs == 1`. Fix: release the lock and go to sleep as one atomic step, which is what `wait(cv, m)` does.
- **b2.** T1 to T3 cannot deadlock: all acquire in the order A, B, C. With T4, threads T3 and T4 alone can deadlock: T3 takes A, T4 takes C, T3 waits for C, T4 waits for A. Change T4 to take A then C.

**Explanation: one point for each**

- Mutual exclusion: threads hold resources exclusively; it is avoided with lock-free structures built on compare-and-swap.
- Hold and wait: a thread holds one lock while waiting for another; it is avoided by taking all locks at once under one outer lock.
- No pre-emption: a lock cannot be taken away; a trylock that releases what is held and retries breaks it, at the risk of livelock.
- Circular wait: a cycle of threads each waiting for the next; a total or partial order on lock acquisition prevents it.
- Lock ordering is the usual choice in kernels because it costs nothing at run time, but it must be followed by every code path.

## u04: File-system layout and crash consistency

**Opening questions**

1. The data bitmap, the file's inode, and the new data block itself.
2. Data blocks are written to their final place before the metadata transaction commits. It rules out a committed inode that points to a block holding old, unrelated contents.

**The steps left to you**

1. Ask what the block the inode now points to contains.
2. Decide whether a metadata checker would find anything wrong.
3. Name the journaling mode that prevents this.

Answer: The file has its new length and its last pointer refers to a block that still holds whatever was there before, possibly another file's old data. Metadata is consistent, so a checker finds nothing; only the contents are wrong. Ordered journaling, which writes D before the commit, prevents it.

**Form A**

- **a1.** Pointers per block 1024. Maximum $(12 + 1024 + 1024^2) \cdot 4096 = 4{,}299{,}210{,}752$ bytes. Offset 50,000,000 is block 12207; minus the first 1036 blocks leaves 11171, so the double-indirect pointer, first-level index 10, second-level index 931. Three reads: the double-indirect block, the second-level block, the data block.
- **a2.** Data journaling: journal TxB + 3 data + 2 metadata + TxE = 7, checkpoint 5, total 12. Ordered: 3 data in place, journal TxB + 2 metadata + TxE = 4, checkpoint 2, total 9. After the crash the transaction is complete in the journal, so recovery replays all 5 blocks and the whole append is present.

**Form B**

- **b1.** Pointers per block 512. Maximum $(10 + 512 + 512^2) \cdot 4096 = 1{,}075{,}879{,}936$ bytes. Offset 9,000,000 is block 2197; minus the first 522 blocks leaves 1675, so the double-indirect pointer, first-level index 3, second-level index 139. Three reads: the double-indirect block, the second-level block, the data block.
- **b2.** Data journaling: journal TxB + 5 data + 3 metadata + TxE = 10, checkpoint 8, total 18. Ordered: 5 data in place, journal TxB + 3 metadata + TxE = 5, checkpoint 3, total 13. After the crash there is no TxE, so recovery skips the transaction: the file keeps its old length, and the 5 written blocks lie in space the bitmap still marks free.

**Explanation: one point for each**

- The update is first described in a log: a begin record, the new block contents, and an end record.
- The end record is written only after everything before it is on disk, and it fits in one sector, so it is either there or not.
- Only after the commit are the blocks copied to their home locations (the checkpoint).
- Recovery replays every committed transaction and ignores incomplete ones, so the update is seen entirely or not at all.
- Replay is safe to repeat because it writes whole block images, which gives the same result however often it is done.
