# rCore-Tutorial-Book-v3: Answer Key

`SIL-701` · [assignment sheets](rcore_book.md) · [test forms](rcore_book.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Trap contexts, task switching, stride scheduling and address spaces in rCore

**Opening questions**

1. 14 registers of 8 bytes: 112 bytes. The switch is called like a function, so the compiler has already saved any caller-saved register it still needs on the stack of the calling task.
2. MODE in bits 63 to 60, ASID in bits 59 to 44 and the root table's physical page number in bits 43 to 0. MODE 8 selects Sv39.

**The steps left to you**

1. Run the first three slices from the all-zero tie.
2. Continue picking the smallest stride until 6 slices are done.
3. Count the slices per task.

Answer: A B C C B C; A 1, B 2, C 3.

**Form A**

- **a1.** Passes 60, 45, 30. Order A B C C B A C B. Strides then: A 120, B 135, C 90. C runs 9th.
- **a2.** Indices 511, 511, 510 (level 2, 1, 0). It is legal because bits 63 to 39 all equal bit 38, which is 1. `satp` is 0x8000000000081234: MODE 8 in the top four bits and the page number in the low bits.

**Form B**

- **b1.** Passes 105, 42, 30. Order A B C C B C B C. Strides then: A 105, B 126, C 120. A runs 9th.
- **b2.** Indices 256, 0, 0 (level 2, 1, 0). It is legal: bits 63 to 39 are all 1 and equal bit 38. 0x0000004000000000 is not legal, because bit 38 is 1 while bits 63 to 39 are 0. `satp` is 0x8000500000080A3F.

**Explanation: one point for each**

- `stvec` points at the trampoline page, which is mapped at the same top virtual address in the kernel's and in every application's address space.
- On entry the CPU is still using the application's page table, so the kernel stack is not reachable; the registers are therefore saved in a trap-context page mapped in the application's own space.
- `sscratch` holds the address of that trap context and is swapped with `sp` to get a place to save registers without losing any.
- The trap context also stores the kernel `satp`, the kernel stack pointer and the handler's address, which the entry code loads before it switches page tables and jumps.
- The jump to the handler must be an indirect jump to an absolute address, because the trampoline code runs at a different address from where it was linked.
