# Transformative Digest: Operating Systems Three Easy Pieces (Remzi H. Arpaci-Dusseau etc.)

- **Canonical Work:** *Operating Systems: Three Easy Pieces (OSTEP)* — Remzi H. Arpaci-Dusseau & Andrea C. Arpaci-Dusseau
- **Track / Course:** `SIL-701`
- **Curricular Role:** The modern OS triad (Virtualization, Concurrency, Persistence) paired directly with Tsinghua rCore/xv6
- **Format & Scope:** `PDF` · `834 pages` (raw file locally gitignored; never tracked)
- **Public Distribution Notice:** 100% original transformative synthesis & trade-off analysis — zero verbatim excerpts, exercises, or publisher copy.

---

## I. Problem Space (What Breaks Without This)

1. Engineers treat processes, virtual memory, threads, and filesystems as magic OS abstractions — leading to catastrophic tail-latency spikes from page-cache thrashing, TLB shootdowns, lock convoys, and un-`fsync`ed crash corruption.

---

## II. Solution Space (Core Mental Models, Mechanisms & Invariants)

1. **Piece 1 — Virtualization:** CPU scheduling (MLFQ, CFS/Stride), Limited Direct Execution (trap/syscall), address translation, multi-level page tables, TLBs, and page replacement (Clock/LRU).
2. **Piece 2 — Concurrency:** Thread scheduling, hardware atomic locks, condition variables (Mesa semantics — always `while`, never `if`), semaphores, and deadlock prevention.
3. **Piece 3 — Persistence:** Disk/SSD I/O physics, inode-based filesystems (FFS), crash consistency (`fsck`, Journaling/WAL, Copy-on-Write), and Log-Structured File Systems (LFS).

---

## III. End-to-End Trade-Off Matrix (Pros, Cons, Failure Modes & Alternatives)

| Dimension / Mechanism | Pros (Where It Shines) | Cons & Blind Spots (Where It Fails) | Alternatives / Complements |
| :--- | :--- | :--- | :--- |
| **Journaling (WAL) vs. Copy-on-Write (CoW) Filesystems** | Journaling (ext4) gives predictable in-place reads and fast crash recovery; CoW (ZFS/Btrfs) enables instant atomic snapshots and end-to-end checksums. | Data journaling doubles write I/O; CoW suffers write amplification and fragmentation on random small overwrites (like databases). | Match filesystem to workload and disable double-journaling/CoW where the DBMS already manages WAL. |

---

## IV. Non-Verbatim Thematic Mastery Map

*(Pretest-First: Before starting each unit, write 2 falsifiable questions it must answer. Check off only after closed-book Feynman recall.)*

- [ ] **Unit 01 —** CPU Virtualization: Processes, Traps, Syscalls & Scheduling (MLFQ / CFS)
- [ ] **Unit 02 —** Memory Virtualization: Paging, Multi-Level Page Tables, TLBs & Swapping
- [ ] **Unit 03 —** Concurrency: Locks, Futexes, Condition Variables & Deadlock Theory
- [ ] **Unit 04 —** I/O Devices, NVMe/SSD Internals & RAID Trade-Offs
- [ ] **Unit 05 —** Filesystem Architecture: Inodes, Directories & Fast File System (FFS)
- [ ] **Unit 06 —** Crash Consistency: `fsync`, Journaling (Ordered vs. Data) & Log-Structured FS

---

## V. Adversarial Oral Defense & FSRS Active-Recall Cards

<!-- Q: Why must a thread waiting on a Condition Variable ALWAYS re-check its predicate inside a `while` loop rather than an `if` statement? -->
<!-- A: Under Mesa semantics (POSIX/Rust/C++), another thread can sneak in and invalidate the condition between `signal()` and the woken thread re-acquiring the mutex—plus OS kernels allow spurious wakeups. Always loop with `while (!ready) cond.wait(lock)`. -->

<!-- Q: Why does calling `write()` on a file NOT guarantee durability after a power loss? -->
<!-- A: `write()` only copies bytes into the OS kernel's volatile page cache; durability requires calling `fsync()` on the file descriptor AND `fsync()` on the parent directory if the file was newly created or renamed. -->

---

## VI. Personal Feynman Synthesis & Field Notes
*(Add your own closed-book invariants, production benchmarks, or extra `<!-- Q: ... --><!-- A: ... -->` cards below, then run `make sync`.)*
