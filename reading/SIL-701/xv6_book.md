# xv6: a simple, Unix-like teaching operating system: Assignment Sheets

`SIL-701` · Russ Cox, Frans Kaashoek and Robert Morris · RISC-V edition, 2024 revision (ten chapters: interfaces, organisation, page tables, traps, interrupts, locking, scheduling, file system, concurrency revisited, summary) · [course reading page](README.md) · [test forms](xv6_book.tests.md) · [answer key](xv6_book.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Sv39 page tables and the xv6 address space

`SIL-701/xv6_book/u01` · read: Chapters 2 and 3 (operating system organisation; page tables) · 5 hours

The edition's own exercises: The exercises at the end of chapter 3, and the walk in `kernel/vm.c` read line by line

**Before reading, attempt these two questions.**

1. How does Sv39 split a virtual address, and where is the physical page number in a 64-bit page-table entry?
2. xv6 maps the trampoline at MAXVA minus one page, with MAXVA equal to $2^{38}$. Give the three Sv39 indices of that address.

**Worked example.** Walk virtual address 0x123456ABC through an Sv39 table. Give the three indices and the offset. The level-0 entry found is 0x21FC8C5F: give the physical address and the flags that are set.

1. Offset is the low 12 bits: 0xABC.
2. Shift right by 12 to get the page number 0x123456, then take 9 bits at a time: level-0 index $= 86$, level-1 index $= 282$, level-2 index $= 4$.
3. The entry's page number is the entry shifted right by 10: 0x21FC8C5F >> 10 = 0x87F23.
4. Physical address is page number times 4096 plus offset: 0x87F23ABC.
5. The low byte of the entry is 0x5F, binary 0101 1111: V, R, W, X, U and A are set; G and D are clear.

Answer: Indices 4, 282, 86 (level 2, 1, 0), offset 0xABC; physical address 0x87F23ABC; flags V R W X U A.

**Now you, with some steps given.** Walk virtual address 0x3A5B6C7D8E. This time the level-1 entry is itself a leaf (a 2 MiB superpage) with value 0x218800D7. Give the level-2 and level-1 indices, the physical address, and the condition on the entry's page number that makes it a legal superpage.

1. With a level-1 leaf the low 21 bits of the virtual address are the offset inside the superpage.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how the xv6 kernel and a user process each see memory, and why the trampoline page is mapped in both.

Sit it: `make sit UNIT=SIL-701/xv6_book/u01`

<a id="u02"></a>

## u02: Traps, system calls and page faults

`SIL-701/xv6_book/u02` · read: Chapter 4 (traps and system calls, including page-fault exceptions) and chapter 5 (interrupts and device drivers) · 5 hours

The edition's own exercises: Trace one `write` call through `uservec`, `usertrap`, `syscall` and `userret` in the source

**Before reading, attempt these two questions.**

1. On a trap from user mode, which register receives the old program counter and which the cause, and what does the hardware not do?
2. Why does the kernel add 4 to the saved pc after a system call but not after a page fault it has repaired?

**Worked example.** A kernel has copy-on-write fork with per-frame reference counts. On a write fault it copies the frame if the count is above 1 and otherwise just restores write permission. A parent with 40 writable pages forks. The child writes 5 distinct pages. Then the parent writes 3 of those same 5 pages and 2 other pages. Count the page faults, the frame copies, the frames in use at the end, and the frames still shared.

1. After fork all 40 frames have count 2 and are read-only in both tables.
2. Each of the child's 5 writes faults; count is 2, so each copies. The 5 originals drop to count 1.
3. The parent's 3 writes to those pages fault, but the count is 1, so the handler only sets the write bit: no copy.
4. The parent's 2 other writes fault with count 2 and copy.
5. Faults $5 + 3 + 2 = 10$, copies $5 + 2 = 7$, frames $40 + 7 = 47$, still shared $40 - 5 - 2 = 33$.

Answer: 10 faults, 7 copies, 47 frames in use, 33 frames still shared by both.

**Now you, with some steps given.** Same kernel. A parent with 64 writable pages forks. The parent writes 10 distinct pages. The child then writes 4 of those 10 and 6 other pages, and exits. Count the faults and copies up to the exit, the frames in use just before and just after the exit, and say whether the parent's next write to a page neither process has written causes a copy.

1. A write to a page whose frame count is 2 copies; a write to a frame with count 1 only restores the write bit.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain the path of a system call in xv6 from the user's `ecall` to the return to user space.

Sit it: `make sit UNIT=SIL-701/xv6_book/u02`

<a id="u03"></a>

## u03: Spinlocks, scheduling, sleep and wakeup

`SIL-701/xv6_book/u03` · read: Chapters 6, 7 and 9 (locking; scheduling; concurrency revisited) · 5 hours

The edition's own exercises: The exercises at the end of chapters 6 and 7 that ask you to remove or move a lock and predict the failure

**Before reading, attempt these two questions.**

1. Why does xv6 turn interrupts off whenever a CPU holds a spinlock?
2. A CPU has interrupts enabled and runs `acquire(&a); acquire(&b); release(&a); release(&b)`. Give the nesting depth kept by `push_off` after each call and say when interrupts are enabled again.

**Worked example.** A counting semaphore is written for xv6 as: down: `while (s->count == 0) sleep_nolock(s); acquire(&s->lk); s->count -= 1; release(&s->lk)` and up: `acquire(&s->lk); s->count += 1; wakeup(s); release(&s->lk)`, where `sleep_nolock(chan)` marks the process sleeping on chan and yields. Two CPUs run one down and one up. Give an interleaving that loses the wakeup, and the fix.

1. CPU 1 in down tests `s->count == 0`, finds it true, and has not yet called `sleep_nolock`.
2. CPU 2 runs up completely: count becomes 1 and `wakeup(s)` scans the process table, finding nobody asleep on s.
3. CPU 1 now marks itself sleeping on s and yields.
4. No further wakeup is coming, so the process sleeps although count is 1.
5. The cause is that the test and the transition to sleeping are not atomic with respect to up.

Answer: Test in down, whole of up, then sleep: lost wakeup. Fix: hold `s->lk` around the loop and call `sleep(s, &s->lk)`, which releases the lock only after taking the process lock that `wakeup` also needs.

**Now you, with some steps given.** A second attempt at down: `acquire(&s->lk); while (s->count == 0) { release(&s->lk); sleep_nolock(s); acquire(&s->lk); } s->count -= 1; release(&s->lk)`. The up code is unchanged. Is the wakeup still lost? Give the interleaving or the reason it cannot happen.

1. Between `release(&s->lk)` and the moment `sleep_nolock` marks the process as sleeping, no lock is held.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why xv6's `sleep` takes a lock as its second argument and how that prevents a lost wakeup.

Sit it: `make sit UNIT=SIL-701/xv6_book/u03`

<a id="u04"></a>

## u04: The xv6 file system and its log

`SIL-701/xv6_book/u04` · read: Chapter 8 (file system: buffer cache, logging, block allocator, inodes, directories, path names) · 5 hours

The edition's own exercises: Read `kernel/log.c` and `bmap` in `kernel/fs.c` next to the chapter

**Before reading, attempt these two questions.**

1. Which single disk write commits a transaction in the xv6 log?
2. The xv6 inode has 12 direct block numbers and one singly indirect block, with 1024-byte blocks and 4-byte block numbers. What is the largest file, in blocks and in bytes?

**Worked example.** In standard xv6 (1024-byte blocks, 12 direct block numbers, one singly indirect block of 256 numbers), which block does `bmap` return for byte offset 150,000 of a file, by what path, and which byte inside that block is it?

1. File block number is the offset divided by the block size: 150000 div 1024 = 146.
2. 146 is at least 12, so it is not a direct block; subtract 12 to get 134.
3. 134 is below 256, so the block number is entry 134 of the indirect block.
4. The byte within the block is $150000 - 146 \cdot 1024 = 496$.

Answer: File block 146, reached through the indirect block at entry 134; byte 496 of that block.

**Now you, with some steps given.** A system call's transaction has modified 5 distinct blocks when it commits. List the disk writes the xv6 log performs, in order and with counts. Then say what recovery does if the machine crashes after the 7th of those writes.

1. Commit first copies each modified block from the cache into the log area: 5 writes.
2. The 6th write is the header block with count 5: this is the commit point.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how the xv6 log lets several system calls share one transaction and still gives each of them all-or-nothing behaviour.

Sit it: `make sit UNIT=SIL-701/xv6_book/u04`
