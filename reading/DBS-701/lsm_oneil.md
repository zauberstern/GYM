# The Log-Structured Merge-Tree (LSM-Tree): Assignment Sheets

`DBS-701` · Patrick O'Neil, Edward Cheng, Dieter Gawlick, Elizabeth O'Neil · Acta Informatica 33(4), 1996 · [course reading page](README.md) · [test forms](lsm_oneil.tests.md) · [answer key](lsm_oneil.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Rolling merges and the multi-component cost argument

`DBS-701/lsm_oneil/u01` · read: Sections on the two-component LSM-tree algorithm and on cost-performance and the multi-component LSM-tree (sections 2 and 3) · 4 hours

**Before reading, attempt these two questions.**

1. Why is inserting into a large B-tree index expensive on a disk when the keys arrive in random order?
2. What does a rolling merge do to turn that into sequential I/O?

**Worked example.** Model from the paper: with a memory component $C_0$ and $K$ disk components, the merge I/O per inserted entry is proportional to the sum of the size ratios between adjacent components, and the sum is smallest when all ratios are equal. $C_0$ holds 100 MB and the largest component must hold 100 GB (100,000 MB). Compare the merge cost factor of a two-component tree (one disk component) with a tree of 3 disk components, and give the component sizes.

1. The total ratio from $C_0$ to the largest component is $100{,}000 / 100 = 1000$.
2. One disk component: the single ratio is 1000, so the factor is 1000.
3. Three disk components with equal ratios: $r = 1000^{1/3} = 10$, sizes 1 GB, 10 GB, 100 GB.
4. Sum of ratios: $10 + 10 + 10 = 30$.

Answer: Factor 1000 with one disk component, 30 with three (sizes 1 GB, 10 GB, 100 GB): about 33 times less merge I/O per insert.

**Now you, with some steps given.** Model from the paper: with a memory component $C_0$ and $K$ disk components, the merge I/O per inserted entry is proportional to the sum of the size ratios between adjacent components, and the sum is smallest when all ratios are equal. $C_0$ holds 250 MB and the largest component must hold 2,000 GB (2,000,000 MB). Give the equal ratio for 3 disk components, the component sizes, and the cost factors with one and with three disk components.

1. Total ratio: $2{,}000{,}000 / 250 = 8000$.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain the argument of the LSM-tree paper for why deferring and batching index inserts lowers the cost per insert.

Sit it: `make sit UNIT=DBS-701/lsm_oneil/u01`
