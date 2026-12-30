# Operating Systems: Three Easy Pieces: Assignment Sheets

`SIL-701` · Remzi H. Arpaci-Dusseau and Andrea C. Arpaci-Dusseau · Arpaci-Dusseau Books, version 1.x (51 numbered chapters; numbers as in the local copy and at ostep.org) · [course reading page](README.md) · [test forms](ostep.tests.md) · [answer key](ostep.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: CPU scheduling: FIFO, SJF, STCF, round robin and MLFQ

`SIL-701/ostep/u01` · read: Chapters 7 to 9 (scheduling introduction, multi-level feedback queue, proportional share) · 5 hours

The edition's own exercises: The simulation homework at the end of chapters 7 and 8, run with your own seeds

**Before reading, attempt these two questions.**

1. Three jobs of lengths 100, 10 and 10 ms arrive at time 0 in that order. Give the average turnaround time under FIFO and under SJF.
2. Round robin with a short quantum is compared with SJF on jobs that all arrive together. Which metric gets better, which gets worse, and why?

**Worked example.** Jobs A, B, C arrive at times 0, 2, 4 with lengths 7, 4, 1 ms. Trace STCF (pre-emptive shortest job first) and give each turnaround time and the average.

1. At 0 only A exists, so A runs from 0 to 2 and has 5 ms left.
2. At 2 B arrives with 4 ms, less than A's 5, so B pre-empts and runs from 2 to 4, leaving 2 ms.
3. At 4 C arrives with 1 ms, less than B's 2, so C runs from 4 to 5 and finishes.
4. B resumes from 5 to 7 and finishes. A runs from 7 to 12.
5. Turnaround is completion minus arrival: A $12-0=12$, B $7-2=5$, C $5-4=1$.

Answer: A 12 ms, B 5 ms, C 1 ms; average $18/3 = 6$ ms.

**Now you, with some steps given.** The same three jobs (arrivals 0, 2, 4; lengths 7, 4, 1 ms) are run under non-pre-emptive SJF. Give each turnaround time, the average turnaround and the average response time.

1. A is the only job at time 0, and without pre-emption it runs to completion at 7.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how a multi-level feedback queue approximates SJF without knowing job lengths, and how it is protected against starvation and gaming.

Sit it: `make sit UNIT=SIL-701/ostep/u01`

<a id="u02"></a>

## u02: Paging, TLBs and multi-level page tables

`SIL-701/ostep/u02` · read: Chapters 18 to 20 (paging introduction, TLBs, smaller tables) · 5 hours

The edition's own exercises: The simulation homework at the end of chapter 20

**Before reading, attempt these two questions.**

1. A 32-bit address space uses 4 KiB pages and 4-byte page-table entries. How large is one linear page table?
2. What must happen to TLB contents on a context switch if entries carry no address-space identifier, and what does an identifier save?

**Worked example.** A machine has 16-bit virtual addresses, 64-byte pages and 1-byte page-table entries (valid bit plus 7-bit frame number) in a two-level table whose tables each fill one page. Translate virtual address 0xABCD, given that directory entry 10 is valid with frame 0x33 and that entry 47 of the table in frame 0x33 is valid with frame 0x5A.

1. A 64-byte page gives a 6-bit offset, leaving a 10-bit page number.
2. A page holds 64 one-byte entries, so the lower level takes 6 bits and the directory takes the top 4 bits.
3. 0xABCD is 1010 101111 001101 in binary: directory index 10, table index 47, offset 13.
4. Directory entry 10 points to frame 0x33; entry 47 there gives frame 0x5A.
5. Physical address is frame times 64 plus offset: $90 \cdot 64 + 13 = 5773$.

Answer: Directory index 10, table index 47, offset 13; physical address 0x168D.

**Now you, with some steps given.** On the same machine translate virtual address 0x3E59, given that directory entry 3 is valid with frame 0x20 and entry 57 of the table in frame 0x20 is valid with frame 0x71. How many memory references does one translation cost on a TLB miss, not counting the final data access?

1. The split is 4 bits of directory index, 6 bits of table index and 6 bits of offset.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain what a multi-level page table trades against a linear one, and where the TLB fits in.

Sit it: `make sit UNIT=SIL-701/ostep/u02`

<a id="u03"></a>

## u03: Locks, condition variables and deadlock

`SIL-701/ostep/u03` · read: Chapters 28, 30, 31 and 32 (locks, condition variables, semaphores, common concurrency problems) · 5 hours

The edition's own exercises: The code homework at the end of chapter 30

**Before reading, attempt these two questions.**

1. Under Mesa semantics, why must a thread re-test its condition in a `while` loop after `wait` returns?
2. Thread A runs `wait(s1); print X; post(s2)`, thread B runs `wait(s2); print Y; post(s1)`, thread C runs `print Z`. Semaphore s1 starts at 1 and s2 at 0. List every possible output and the final values of s1 and s2.

**Worked example.** A job counter is shared by workers and submitters. Worker: `lock(m); if (jobs == 0) wait(cv, m); jobs = jobs - 1; unlock(m)`. Submitter: `lock(m); jobs = jobs + 1; signal(cv); unlock(m)`. Condition variables have Mesa semantics. With two workers W1, W2 and one submit call, give an interleaving that leaves `jobs` negative, and the fix.

1. W1 runs first, sees `jobs == 0` and waits, releasing m.
2. The submitter sets `jobs` to 1 and signals; W1 becomes runnable but does not yet hold m.
3. W2 arrives, takes m, sees `jobs == 1`, skips the wait, decrements to 0 and unlocks.
4. W1 now reacquires m and continues after `wait` without re-testing, and decrements to -1.
5. The test was true when the signal was sent but false when W1 ran, which is exactly what Mesa semantics allow.

Answer: Order W1 waits, submit, W2 takes the job, W1 resumes: `jobs` ends at -1. Fix: replace `if` by `while` so the condition is re-tested with the lock held.

**Now you, with some steps given.** The worker is changed to `if (jobs == 0) { lock(m); wait(cv, m); unlock(m); }` followed by `lock(m); jobs = jobs - 1; unlock(m)`. The submitter is unchanged. With one worker and one submit call, give an interleaving in which the worker sleeps forever although a job exists, and name the error.

1. The test `jobs == 0` is made without holding m, so the submitter can run completely between the test and the `wait`.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain the four conditions that must hold for a deadlock and one practical way to break each.

Sit it: `make sit UNIT=SIL-701/ostep/u03`

<a id="u04"></a>

## u04: File-system layout and crash consistency

`SIL-701/ostep/u04` · read: Chapters 40 and 42 (file-system implementation, FSCK and journaling) · 5 hours

The edition's own exercises: The simulation homework at the end of chapters 40 and 42

**Before reading, attempt these two questions.**

1. Appending one block to an existing file in a simple inode-based file system changes which three on-disk structures?
2. In ordered journaling, what is ordered before what, and what does that order rule out?

**Worked example.** A file system with ordered metadata journaling appends one block to a file in five steps: (1) write data block D to its final place, (2) write TxB, the inode I and the bitmap B to the journal, (3) write TxE, (4) checkpoint I and B to their home locations, (5) mark the transaction free. Describe the file after recovery if the machine crashes between steps 2 and 3, and if it crashes between steps 3 and 4.

1. Recovery scans the journal and replays only transactions that have both TxB and a matching TxE.
2. Crash between 2 and 3: no TxE, so the transaction is ignored. The old inode and old bitmap stand.
3. D has been written, but into a block the bitmap still calls free, so no structure refers to it.
4. Crash between 3 and 4: the transaction is complete, so recovery copies I and B to their home locations.
5. The replayed inode points to D, which was written in step 1, so the new block holds the right data.

Answer: Between 2 and 3: the append never happened and the file system is consistent. Between 3 and 4: the append is fully present after replay, with correct data.

**Now you, with some steps given.** The same append is done by a file system that journals metadata but writes D only after step 5, with no ordering rule. The machine crashes after step 4 and before D is written. Describe the file after recovery, and say whether the metadata is consistent.

1. The transaction has TxB and TxE and has even been checkpointed, so the inode and bitmap on disk describe the longer file.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why a journal makes a multi-block update atomic and what recovery does after a crash.

Sit it: `make sit UNIT=SIL-701/ostep/u04`
