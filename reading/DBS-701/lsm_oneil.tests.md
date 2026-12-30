# The Log-Structured Merge-Tree (LSM-Tree): Test Forms

`DBS-701` · [assignment sheets](lsm_oneil.md) · [answer key](lsm_oneil.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Rolling merges and the multi-component cost argument

`DBS-701/lsm_oneil/u01`

**Form A**

- **a1.** Model from the paper: with a memory component $C_0$ and $K$ disk components, the merge I/O per inserted entry is proportional to the sum of the size ratios between adjacent components, and the sum is smallest when all ratios are equal. $C_0$ holds 1 GB and the largest component must hold 729 GB. Give the equal ratio and the component sizes for 3 disk components, the cost factor with one and with three disk components, and the improvement.
- **a2.** In an LSM-tree with 3 disk components and ratio $r = 9$, moving one page of entries down one component reads and writes about $r$ pages of the larger component. Entries are 100 bytes and pages 4,000 bytes. How many page I/Os does one insert cost in total? If a sequential page I/O takes 0.05 ms, compare with a B-tree insert that costs 2 random I/Os of 10 ms each.

**Form B**

- **b1.** Model from the paper: with a memory component $C_0$ and $K$ disk components, the merge I/O per inserted entry is proportional to the sum of the size ratios between adjacent components, and the sum is smallest when all ratios are equal. $C_0$ holds 250 MB and the largest component must hold 256 GB (256,000 MB). Give the equal ratio and the cost factor for 2 disk components and for 5, compare both with a single disk component, and name one cost of choosing 5.
- **b2.** In an LSM-tree with 5 disk components and ratio $r = 4$, moving one page of entries down one component reads and writes about $r$ pages of the larger component. Entries are 125 bytes and pages 8,000 bytes. How many page I/Os does one insert cost in total? If a sequential page I/O takes 0.08 ms, compare with a B-tree insert that costs 2 random I/Os of 8 ms each.

**Explain (both forms).** Explain the argument of the LSM-tree paper for why deferring and batching index inserts lowers the cost per insert.
