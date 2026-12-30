# xv6: a simple, Unix-like teaching operating system: Test Forms

`SIL-701` · [assignment sheets](xv6_book.md) · [answer key](xv6_book.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Sv39 page tables and the xv6 address space

`SIL-701/xv6_book/u01`

**Form A**

- **a1.** Walk virtual address 0x258A3C7F10 through Sv39: give the three indices and the offset. The level-0 entry is 0x20A4D0D7. Give the physical address, list the flags, and say whether a store from user mode succeeds.
- **a2.** An xv6 user page table maps 20 MiB of user memory starting at virtual address 0, plus the trampoline and trapframe pages in the two highest pages below MAXVA. How many page-table pages does it use in total, and how many bytes is that?

**Form B**

- **b1.** Walk virtual address 0x1FC0DEF00D through Sv39: give the three indices and the offset. The level-0 entry is 0x2187BC1B. Give the physical address, list the flags, and say whether a store from user mode succeeds.
- **b2.** An xv6 user page table maps 1 GiB plus 6 MiB of user memory starting at virtual address 0, plus the trampoline and trapframe pages in the two highest pages below MAXVA. How many page-table pages does it use in total, and how many bytes is that?

**Explain (both forms).** Explain how the xv6 kernel and a user process each see memory, and why the trampoline page is mapped in both.

## u02: Traps, system calls and page faults

`SIL-701/xv6_book/u02`

**Form A**

- **a1.** Copy-on-write kernel as above (copy if the frame count is above 1, otherwise restore write permission). Parent P has 30 writable pages and forks C1, then forks C2. C1 writes pages 0 to 5. C2 then writes pages 0 to 3 and pages 6 and 7. P then writes pages 0 to 5. Give the total number of write faults, the total number of frame copies, and the number of frames in use at the end.
- **a2.** A user process on xv6 with lazy allocation executes `ecall` at pc 0x1F4C. Later, at pc 0x2A10, it stores to address 0x5123, which lies below the process size but has no page yet. For each trap give `scause`, what the kernel does, and the pc at which the process resumes.

**Form B**

- **b1.** Copy-on-write kernel as above (copy if the frame count is above 1, otherwise restore write permission). Parent P has 50 writable pages and forks C1. C1 writes pages 0 to 7 and then itself forks C2. C2 writes pages 0 to 4 and pages 8 to 10. P then writes pages 0 to 7. Give the total number of write faults, the total number of frame copies, and the number of frames in use at the end.
- **b2.** A user process on xv6 with lazy allocation executes `ecall` at pc 0x0B38. Later, at pc 0x3C04, it loads from address 0x9FF8, which lies below the process size but has no page yet. For each trap give `scause`, what the kernel does, and the pc at which the process resumes.

**Explain (both forms).** Explain the path of a system call in xv6 from the user's `ecall` to the return to user space.

## u03: Spinlocks, scheduling, sleep and wakeup

`SIL-701/xv6_book/u03`

**Form A**

- **a1.** A kernel function is `move(src, dst): acquire(&src->lk); acquire(&dst->lk); transfer one item; release(&dst->lk); release(&src->lk)` with xv6 spinlocks. CPU 1 calls `move(X, Y)` while CPU 2 calls `move(Y, X)`. Give the failing interleaving, say what each CPU does from then on, and give a fix. What happens in xv6 if a caller passes the same list as both arguments?
- **a2.** A waiter runs `acquire(&lk); while (done == 0) sleep(&done, &lk); release(&lk)` using the real xv6 `sleep`. The other side runs `done = 1; wakeup(&done)` without taking `lk`. Give an interleaving on two CPUs in which the waiter sleeps forever, and the fix.

**Form B**

- **b1.** A kernel uses a spinlock whose `acquire` does not turn interrupts off. `read_ticks()` runs `acquire(&tlk); t = ticks; release(&tlk)` in a system call, and the timer interrupt handler runs `acquire(&tlk); ticks += 1; release(&tlk)`. Give a failing sequence that needs only one CPU, say what that CPU does from then on, and give the fix xv6 uses. Would a fixed lock order help?
- **b2.** A receiver runs `acquire(&q.lk); if (q.n == 0) sleep(&q, &q.lk); q.n -= 1; item = q.buf[q.n]; release(&q.lk)` and a sender runs `acquire(&q.lk); q.buf[q.n] = x; q.n += 1; wakeup(&q); release(&q.lk)`, using the real xv6 `sleep` and `wakeup`. Two receivers are asleep and one item is sent. Give the interleaving that goes wrong, the value of `q.n` afterwards, and the fix.

**Explain (both forms).** Explain why xv6's `sleep` takes a lock as its second argument and how that prevents a lost wakeup.

## u04: The xv6 file system and its log

`SIL-701/xv6_book/u04`

**Form A**

- **a1.** An xv6 inode is changed to 11 direct block numbers, one singly indirect and one doubly indirect block (1024-byte blocks, 256 numbers per block). Give the maximum file size in blocks. For byte offset 20,000,000 give the file block number and the two indices used inside the doubly indirect tree.
- **a2.** An xv6 transaction with 4 modified blocks commits. Number the disk writes of the commit from 1. Describe the state after recovery if the crash comes right after write 4, and if it comes right after write 7. Why is it harmless that recovery repeats installs that had already been done?

**Form B**

- **b1.** An xv6 inode is changed to 10 direct block numbers, two singly indirect blocks and one doubly indirect block (1024-byte blocks, 256 numbers per block). Give the maximum file size in blocks. For byte offset 40,000,000 give the file block number and the two indices used inside the doubly indirect tree.
- **b2.** An xv6 transaction with 6 modified blocks commits. Number the disk writes of the commit from 1. Describe the state after recovery if the crash comes right after write 6, and if it comes right after write 13. Why is it harmless that recovery repeats installs that had already been done?

**Explain (both forms).** Explain how the xv6 log lets several system calls share one transaction and still gives each of them all-or-nothing behaviour.
