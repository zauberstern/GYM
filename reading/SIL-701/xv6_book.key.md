# xv6: a simple, Unix-like teaching operating system: Answer Key

`SIL-701` · [assignment sheets](xv6_book.md) · [test forms](xv6_book.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Sv39 page tables and the xv6 address space

**Opening questions**

1. Bits 38 to 30, 29 to 21 and 20 to 12 are three 9-bit indices and bits 11 to 0 are the offset. In the entry, bits 9 to 0 are flags and the 44-bit physical page number starts at bit 10.
2. The address is 0x3FFFFFF000: level-2 index 255, level-1 index 511, level-0 index 511.

**The steps left to you**

1. Compute the level-2 and level-1 indices.
2. Extract the page number from the entry and check its low 9 bits.
3. Add the 21-bit offset.

Answer: Level-2 index 233, level-1 index 219. Page number 0x86200, whose low 9 bits are zero as required. Offset 0xC7D8E, physical address 0x862C7D8E.

**Form A**

- **a1.** Indices 150, 81, 455 (level 2, 1, 0), offset 0xF10. Page number 0x82934, physical address 0x82934F10. Low byte 0xD7: V, R, W, U, A, D set, X clear. A user store succeeds, since V, W and U are set.
- **a2.** 5120 user pages need $5120/512 = 10$ level-0 tables under one level-1 table. The top two pages share one level-0 table under a second level-1 table (root index 255). With the root: $10 + 1 + 1 + 1 + 1 = 14$ pages, 57,344 bytes.

**Form B**

- **b1.** Indices 127, 6, 495 (level 2, 1, 0), offset 0x00D. Page number 0x861EF, physical address 0x861EF00D. Low byte 0x1B: V, R, X, U set; W, A, D clear. A user store raises a store page fault because W is clear.
- **b2.** 263,680 user pages need 515 level-0 tables, which span two level-1 tables (root indices 0 and 1). The top two pages need one more level-1 and one more level-0 table. With the root: $515 + 2 + 2 + 1 = 520$ pages, 2,129,920 bytes.

**Explanation: one point for each**

- The kernel page table maps RAM and devices at virtual addresses equal to their physical addresses, so the kernel can use physical addresses directly.
- Each process has its own page table, with user memory from address 0 upward and the U flag set on user pages.
- The trampoline is mapped at the same top virtual address in every user table and in the kernel table, without the U flag.
- Trap entry and exit code must switch `satp` while it is running, and it keeps running only because its own address means the same in both tables.
- Each kernel stack has an unmapped guard page below it, so an overflow faults instead of overwriting other memory.

## u02: Traps, system calls and page faults

**Opening questions**

1. `sepc` gets the old pc and `scause` the cause. The hardware does not switch page tables, does not switch stacks and saves no general registers; the kernel's trampoline code does all three.
2. `ecall` has done its job, so execution continues with the next instruction. A faulting load or store has not happened yet and must be executed again.

**The steps left to you**

1. Count the parent's faults and copies.
2. For the child, split its 10 writes by the count of the frame at that moment.
3. On exit, free every frame whose count drops to 0.

Answer: 20 faults and 16 copies (10 by the parent, 6 by the child). 80 frames before the exit and 64 after. The parent's next write faults, because its entry is still read-only, but the count is now 1, so there is no copy.

**Form A**

- **a1.** 18 faults (6 each). C1: 6 copies, counts 3 to 2. C2: pages 0 to 3 have count 2 and pages 6, 7 have count 3, so 6 copies. P: pages 0 to 3 now have count 1, no copy; pages 4 and 5 have count 2, so 2 copies. Total 14 copies, $30 + 14 = 44$ frames.
- **a2.** `ecall`: `scause` 8 (environment call from user mode); the kernel runs the system call, puts the result in the saved `a0`, and resumes at 0x1F50. Store: `scause` 15 (store page fault) with `stval` 0x5123; the kernel allocates a zeroed page, maps it at 0x5000, and resumes at 0x2A10 so the store runs again.

**Form B**

- **b1.** 24 faults (8 each). C1: 8 copies, leaving P's originals at count 1. After the second fork C1's 8 copies have count 2 and the other 42 frames count 3. C2: 5 copies of pages 0 to 4 and 3 copies of pages 8 to 10. P: its 8 originals have count 1, no copy. Total 16 copies, $50 + 16 = 66$ frames.
- **b2.** `ecall`: `scause` 8 (environment call from user mode); the kernel runs the system call, puts the result in the saved `a0`, and resumes at 0x0B3C. Load: `scause` 13 (load page fault) with `stval` 0x9FF8; the kernel allocates a zeroed page, maps it at 0x9000, and resumes at 0x3C04 so the load runs again.

**Explanation: one point for each**

- `ecall` raises the privilege level, saves the pc in `sepc`, sets `scause` and jumps to the address in `stvec`, which points into the trampoline.
- `uservec` saves all user registers in the process's trapframe, loads the kernel stack pointer and kernel page table, and jumps to `usertrap`.
- `usertrap` points `stvec` at the kernel's own vector, saves `sepc` in the trapframe, adds 4 to it and calls `syscall`, which dispatches on register `a7`.
- The return value is written to the saved `a0` in the trapframe, not to the live register.
- `usertrapret` and `userret` restore `stvec`, `sepc`, the user page table and the registers, and `sret` returns to user mode.

## u03: Spinlocks, scheduling, sleep and wakeup

**Opening questions**

1. If an interrupt handler on the same CPU tried to take the same lock it would spin forever, because the holder cannot run until the handler returns.
2. Depth 1, 2, 1, 0. Interrupts come back on only at the last release, when the depth reaches 0 and they were on before the first acquire.

**The steps left to you**

1. Place the whole of up in that gap.
2. Say what `wakeup` finds.
3. State what `sleep(chan, lk)` does differently.

Answer: Yes. Down sees count 0 and releases the lock; up runs fully, sets count to 1 and wakes nobody; down then sleeps forever. `sleep(chan, lk)` acquires the process lock before releasing lk, and `wakeup` must take that process lock to inspect the process, so it cannot run in the gap.

**Form A**

- **a1.** CPU 1 takes X's lock, CPU 2 takes Y's lock, then each spins for the other's lock forever with interrupts off, so neither CPU does anything else again. Fix: always acquire the two locks in a fixed order, for example lower address first. With src equal to dst the second acquire finds the lock already held by this CPU and xv6 panics.
- **a2.** The waiter holds lk, tests `done == 0` and finds it true. Before it enters `sleep`, the other CPU sets done to 1 and calls `wakeup`, which sees the waiter still running and wakes nobody. The waiter then sleeps and nothing wakes it. Fix: the waker must hold lk while it changes done and calls wakeup, so that it cannot run between the waiter's test and its sleep.

**Form B**

- **b1.** The system call takes tlk; a timer interrupt arrives on the same CPU before the release; the handler spins on tlk, and the holder can never run to release it, so the CPU spins forever. xv6's acquire turns interrupts off (`push_off`) and its release turns them on again when no lock is held. Lock ordering does not help: only one lock is involved.
- **b2.** `wakeup` makes every process sleeping on the channel runnable, so both receivers wake. The first to reacquire the lock takes the item and sets `q.n` to 0. The second returns from `sleep`, does not test again, sets `q.n` to -1 and reads `q.buf[-1]`. Fix: `while (q.n == 0)` in place of `if`.

**Explanation: one point for each**

- The caller holds the condition lock while it tests the condition, so a waker that also takes that lock cannot change the condition during the test.
- `sleep` acquires the process's own lock before it releases the condition lock.
- `wakeup` must acquire each process's lock to look at its state and channel, so it cannot examine the sleeper until the sleeper is fully marked as sleeping.
- The process lock is released by the scheduler only after the switch away from the process is complete.
- After waking, `sleep` reacquires the condition lock, and the caller tests the condition again in a loop because another process may have got there first.

## u04: The xv6 file system and its log

**Opening questions**

1. The write of the log header block with a non-zero block count. Before it the transaction does not exist after a crash; after it recovery will install every logged block.
2. $12 + 256 = 268$ blocks, which is 274,432 bytes.

**The steps left to you**

1. Count the writes that install the blocks at their home locations.
2. Add the write that erases the transaction.
3. Locate the 7th write in that sequence and apply the recovery rule.

Answer: 5 log writes, 1 header write, 5 installs, 1 header write with count 0: 12 writes. After the 7th, the header is committed and one block is installed. Recovery reads count 5, copies all 5 logged blocks to their home locations again, and clears the header; the system call's effect is complete.

**Form A**

- **a1.** $11 + 256 + 256^2 = 65{,}803$ blocks. Offset 20,000,000 is file block 19531; minus the first 267 leaves 19264, so index 75 in the doubly indirect block and index 64 in the second-level block.
- **a2.** Writes 1 to 4 copy the blocks to the log, 5 is the header with count 4, 6 to 9 install, 10 clears the header. After write 4 the header still says 0: recovery does nothing and the operation has not happened at all. After write 7 the header says 4: recovery installs all 4 blocks, repeating two, and clears the header. Installing writes complete block images, so doing it twice gives the same result.

**Form B**

- **b1.** $10 + 2 \cdot 256 + 256^2 = 66{,}058$ blocks. Offset 40,000,000 is file block 39062; minus the first 522 leaves 38540, so index 150 in the doubly indirect block and index 140 in the second-level block.
- **b2.** Writes 1 to 6 copy the blocks to the log, 7 is the header with count 6, 8 to 13 install, 14 clears the header. After write 6 the header still says 0: recovery does nothing and the operation has not happened at all. After write 13 every block is installed but the header still says 6: recovery installs all 6 again and clears the header. Installing writes complete block images, so doing it twice gives the same result.

**Explanation: one point for each**

- A system call brackets its file-system work with `begin_op` and `end_op`, and writes blocks with `log_write` in place of a direct disk write.
- `log_write` only records the block number and pins the buffer in the cache; nothing reaches the disk yet.
- `begin_op` waits if the log is committing or if the reserved space of all running operations might not fit in the log.
- The commit runs when the last outstanding operation calls `end_op`, so all operations in the group become durable together (group commit).
- A block written several times in one transaction takes one log slot (absorption), and large writes are split into several transactions to fit the fixed log size.
