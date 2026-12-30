# rCore-Tutorial-Book-v3: Assignment Sheets

`SIL-701` · Yifan Wu and the rCore-OS community (Tsinghua University) · Third version, online edition (chapters 0 to 9), in Chinese · [course reading page](README.md) · [test forms](rcore_book.tests.md) · [answer key](rcore_book.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Trap contexts, task switching, stride scheduling and address spaces in rCore

`SIL-701/rcore_book/u01` · read: Chapters 2 to 5 (batch system and traps; multiprogramming and time sharing; address spaces; processes) · 4 hours

The edition's own exercises: The programming exercises at the end of chapters 3 to 5 are the graded labs themselves

**Before reading, attempt these two questions.**

1. A task switch written as an ordinary function call saves `ra`, `sp` and `s0` to `s11`. How many bytes is that on RV64, and why are the other registers not saved?
2. What are the three fields of `satp` under Sv39, and what value selects Sv39?

**Worked example.** A stride scheduler uses BIG_STRIDE 120. Tasks A, B, C have priorities 2, 3, 5 and all strides start at 0. The task with the smallest stride runs for one slice and then adds its pass, BIG_STRIDE divided by priority; ties go to the earlier letter. Give the order of the first 10 slices and the number of slices each task received.

1. Passes are $120/2 = 60$, $120/3 = 40$ and $120/5 = 24$.
2. All strides are 0, so A runs (60), then B (40), then C (24).
3. C is smallest at 24 and runs again (48); B at 40 runs (80); C at 48 runs (72).
4. A at 60 runs (120); C at 72 runs (96); B at 80 runs (120); C at 96 runs (120).
5. After 10 slices all strides are 120, and the counts are A 2, B 3, C 5.

Answer: A B C C B C A C B C; A 2, B 3, C 5 slices, in proportion to the priorities.

**Now you, with some steps given.** Same scheduler with BIG_STRIDE 60 and priorities A 1, B 2, C 3. Give the order of the first 6 slices and the number each task received.

1. Passes are 60, 30 and 20, and ties go to the earlier letter.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain what happens in rCore, from chapter 4 onward, between a user program's `ecall` and the first line of the Rust trap handler, and why the trap context is not kept on the kernel stack as in chapter 2.

Sit it: `make sit UNIT=SIL-701/rcore_book/u01`
