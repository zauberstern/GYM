# Operating Systems: Three Easy Pieces: Test Forms

`SIL-701` · [assignment sheets](ostep.md) · [answer key](ostep.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: CPU scheduling: FIFO, SJF, STCF, round robin and MLFQ

`SIL-701/ostep/u01`

**Form A**

- **a1.** Jobs A, B, C, D arrive at times 0, 1, 3, 6 with lengths 8, 5, 2, 1 ms. Under STCF, give the completion time of each job and the average turnaround time.
- **a2.** Jobs A, B, C of lengths 5, 3, 8 ms all arrive at time 0 and are queued in that order. Under round robin with a 2 ms quantum and no switch cost, give each completion time and the average turnaround. How much worse is that average than SJF's?

**Form B**

- **b1.** Jobs A, B, C, D arrive at times 0, 2, 3, 5 with lengths 9, 4, 1, 3 ms. Under STCF, give the completion time of each job and the average turnaround time.
- **b2.** Jobs A, B, C of lengths 6, 2, 7 ms all arrive at time 0 and are queued in that order. Under round robin with a 3 ms quantum and no switch cost, give each completion time and the average turnaround. How much worse is that average than SJF's?

**Explain (both forms).** Explain how a multi-level feedback queue approximates SJF without knowing job lengths, and how it is protected against starvation and gaming.

## u02: Paging, TLBs and multi-level page tables

`SIL-701/ostep/u02`

**Form A**

- **a1.** A design has 48-bit virtual addresses, 16 KiB pages and 8-byte entries, and every table at every level must fit in one page. How many levels are needed, how many index bits does the top level use, how much page-table memory does a process that touches a single page need, and how large would a linear table be?
- **a2.** A loop reads `int a[5000]` once in order. Elements are 4 bytes, pages are 4 KiB, and `a[0]` sits at page offset 3840. The TLB starts empty. Counting data accesses only, how many TLB misses occur and what is the hit rate? If the TLB holds only 4 entries with LRU replacement, how many misses does a second identical pass take?

**Form B**

- **b1.** A design has 40-bit virtual addresses, 8 KiB pages and 8-byte entries, and every table at every level must fit in one page. How many levels are needed, how many index bits does the top level use, how much page-table memory does a process that touches a single page need, and how large would a linear table be?
- **b2.** A loop reads `double d[3000]` once in order. Elements are 8 bytes, pages are 4 KiB, and `d[0]` sits at page offset 4000. The TLB starts empty. Counting data accesses only, how many TLB misses occur and what is the hit rate? If the TLB holds 8 entries with LRU replacement, how many misses does a second identical pass take?

**Explain (both forms).** Explain what a multi-level page table trades against a linear one, and where the TLB fits in.

## u03: Locks, condition variables and deadlock

`SIL-701/ostep/u03`

**Form A**

- **a1.** Worker: `lock(m); while (jobs == 0) wait(cv, m); jobs = jobs - 1; unlock(m)`. Submitter: `signal(cv); lock(m); jobs = jobs + 1; unlock(m)`. One worker, one submit call, Mesa semantics. Give an interleaving in which the worker never wakes, state the value of `jobs` at that point, and give the fix.
- **a2.** Three threads take two locks each, in this order: T1 takes A then B, T2 takes B then C, T3 takes C then A. Give an interleaving that deadlocks, name the deadlock condition that a lock order removes, and change the code of exactly one thread so that no deadlock is possible.

**Form B**

- **b1.** Worker: `lock(m); while (jobs == 0) { unlock(m); block_until_signal(cv); lock(m); } jobs = jobs - 1; unlock(m)`. Submitter: `lock(m); jobs = jobs + 1; signal(cv); unlock(m)`. Here `block_until_signal` sleeps until the next signal on cv. One worker, one submit call. Give an interleaving in which the worker never wakes, state the value of `jobs`, and give the fix.
- **b2.** Lock acquisition orders are: T1 takes A then B, T2 takes B then C, T3 takes A then C. Can these three deadlock? A fourth thread T4 that takes C then A is added. Give the smallest set of threads that can now deadlock with an interleaving, and the one-thread change that removes every deadlock.

**Explain (both forms).** Explain the four conditions that must hold for a deadlock and one practical way to break each.

## u04: File-system layout and crash consistency

`SIL-701/ostep/u04`

**Form A**

- **a1.** A file system has 4 KiB blocks and 4-byte block pointers; an inode has 12 direct pointers, one single-indirect and one double-indirect pointer. Give the maximum file size in bytes. For byte offset 50,000,000, give the file block number, the pointer path that reaches it with the index at each level, and the number of disk reads needed if only the inode is cached.
- **a2.** An append adds 3 data blocks to a file and changes the inode and the data bitmap. Count the block writes, journal and checkpoint together and ignoring the journal superblock, under data journaling and under ordered journaling. Then state what the file looks like after recovery if, under data journaling, the crash comes just after TxE reaches disk and before any checkpoint write.

**Form B**

- **b1.** A file system has 4 KiB blocks and 8-byte block pointers; an inode has 10 direct pointers, one single-indirect and one double-indirect pointer. Give the maximum file size in bytes. For byte offset 9,000,000, give the file block number, the pointer path that reaches it with the index at each level, and the number of disk reads needed if only the inode is cached.
- **b2.** An append adds 5 data blocks to a file and changes the inode, the data bitmap and one newly allocated indirect block. Count the block writes, journal and checkpoint together and ignoring the journal superblock, under data journaling and under ordered journaling. Then state what the file looks like after recovery if, under ordered journaling, the crash comes after the data blocks, TxB and the metadata are on disk and before TxE.

**Explain (both forms).** Explain why a journal makes a multi-block update atomic and what recovery does after a crash.
