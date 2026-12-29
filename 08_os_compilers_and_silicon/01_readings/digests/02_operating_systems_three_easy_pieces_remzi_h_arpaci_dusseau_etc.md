# Reading Guide: Operating Systems Three Easy Pieces (Remzi H. Arpaci-Dusseau etc.)

- **Work:** *Operating Systems: Three Easy Pieces (OSTEP)*: Remzi H. Arpaci-Dusseau & Andrea C. Arpaci-Dusseau
- **Track / Course:** `SIL-701`
- **Why it is on the list:** The modern OS triad (Virtualization, Concurrency, Persistence) paired directly with Tsinghua rCore/xv6
- **Format & Scope:** `PDF` · `834 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Engineers treat processes, virtual memory, threads, and filesystems as magic OS abstractions: leading to catastrophic tail-latency spikes from page-cache thrashing, TLB shootdowns, lock convoys, and un-`fsync`ed crash corruption.

---

## 2. Main ideas

1. **Piece 1: Virtualization:** CPU scheduling (MLFQ, CFS/Stride), Limited Direct Execution (trap/syscall), address translation, multi-level page tables, TLBs, and page replacement (Clock/LRU).
2. **Piece 2: Concurrency:** Thread scheduling, hardware atomic locks, condition variables (Mesa semantics: always `while`, never `if`), semaphores, and deadlock prevention.
3. **Piece 3: Persistence:** Disk/SSD I/O physics, inode-based filesystems (FFS), crash consistency (`fsck`, Journaling/WAL, Copy-on-Write), and Log-Structured File Systems (LFS).

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Journaling (WAL) vs. Copy-on-Write (CoW) Filesystems** | Journaling (ext4) gives predictable in-place reads and fast crash recovery; CoW (ZFS/Btrfs) enables instant atomic snapshots and end-to-end checksums. | Data journaling doubles write I/O; CoW suffers write amplification and fragmentation on random small overwrites (like databases). | Match filesystem to workload and disable double-journaling/CoW where the DBMS already manages WAL. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** CPU Virtualization: Processes, Traps, Syscalls & Scheduling (MLFQ / CFS)
- [ ] **02.** Memory Virtualization: Paging, Multi-Level Page Tables, TLBs & Swapping
- [ ] **03.** Concurrency: Locks, Futexes, Condition Variables & Deadlock Theory
- [ ] **04.** I/O Devices, NVMe/SSD Internals & RAID Trade-Offs
- [ ] **05.** Filesystem Architecture: Inodes, Directories & Fast File System (FFS)
- [ ] **06.** Crash Consistency: `fsync`, Journaling (Ordered vs. Data) & Log-Structured FS

---

## 5. Recall questions

<!-- Q: Why must a thread waiting on a Condition Variable ALWAYS re-check its predicate inside a `while` loop rather than an `if` statement? -->
<!-- A: Under Mesa semantics (POSIX/Rust/C++), another thread can sneak in and invalidate the condition between `signal()` and the woken thread re-acquiring the mutex, plus OS kernels allow spurious wakeups. Always loop with `while (!ready) cond.wait(lock)`. -->

<!-- Q: Why does calling `write()` on a file NOT guarantee durability after a power loss? -->
<!-- A: `write()` only copies bytes into the OS kernel's volatile page cache; durability requires calling `fsync()` on the file descriptor AND `fsync()` on the parent directory if the file was newly created or renamed. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
