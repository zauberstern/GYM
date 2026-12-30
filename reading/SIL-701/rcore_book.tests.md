# rCore-Tutorial-Book-v3: Test Forms

`SIL-701` · [assignment sheets](rcore_book.md) · [answer key](rcore_book.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Trap contexts, task switching, stride scheduling and address spaces in rCore

`SIL-701/rcore_book/u01`

**Form A**

- **a1.** A stride scheduler uses BIG_STRIDE 180; tasks A, B, C have priorities 3, 4, 6 and strides start at 0. The smallest stride runs and adds BIG_STRIDE divided by its priority; ties go to the earlier letter. Give the order of the first 8 slices, the three strides after them, and the task that runs 9th.
- **a2.** rCore places each application's trap context in the page at virtual address 0xFFFFFFFFFFFFE000. Give its three Sv39 indices and say why this 64-bit address is legal under Sv39. Then give the `satp` value that activates a root page table in physical page 0x81234 with ASID 0.

**Form B**

- **b1.** A stride scheduler uses BIG_STRIDE 210; tasks A, B, C have priorities 2, 5, 7 and strides start at 0. The smallest stride runs and adds BIG_STRIDE divided by its priority; ties go to the earlier letter. Give the order of the first 8 slices, the three strides after them, and the task that runs 9th.
- **b2.** Give the three Sv39 indices of virtual address 0xFFFFFFC000000000 and say whether it is a legal Sv39 address. Is 0x0000004000000000 legal? Then give the `satp` value that activates a root page table in physical page 0x80A3F with ASID 5.

**Explain (both forms).** Explain what happens in rCore, from chapter 4 onward, between a user program's `ecall` and the first line of the Rust trap handler, and why the trap context is not kept on the kernel stack as in chapter 2.
