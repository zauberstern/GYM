# The Log-Structured Merge-Tree (LSM-Tree): Answer Key

`DBS-701` · [assignment sheets](lsm_oneil.md) · [test forms](lsm_oneil.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Rolling merges and the multi-component cost argument

**Opening questions**

1. Each insert lands on a different leaf, which is usually not in memory: one random read and later one random write of a whole page to add one small entry.
2. It reads a run of leaf pages of the larger component in key order, merges in the sorted entries waiting in the smaller component, and writes the result out as new full pages in multi-page blocks. One page write then carries many new entries.

**The steps left to you**

1. Take the cube root.
2. Multiply up from $C_0$ to get the sizes.
3. Sum the ratios and compare with 8000.

Answer: $r = 20$; sizes 5 GB, 100 GB, 2,000 GB; factor 60 against 8000, about 133 times less.

**Form A**

- **a1.** $r = 729^{1/3} = 9$; sizes 9 GB, 81 GB, 729 GB. Factor 729 with one disk component and $9 + 9 + 9 = 27$ with three: 27 times less merge I/O.
- **a2.** 40 entries per page. Per component: $2r / 40 = 0.45$ page I/Os per entry; over 3 components 1.35 page I/Os, or about 0.07 ms. The B-tree insert costs 20 ms, roughly 300 times more.

**Form B**

- **b1.** Total ratio 1024. Two components: $r = 32$, factor 64. Five components: $r = 4$, factor 20. One component: 1024. Five components give the least merge I/O, but a lookup may have to search up to 5 disk components, and more merges run at once.
- **b2.** 64 entries per page. Per component: $2r / 64 = 0.125$ page I/Os per entry; over 5 components 0.625 page I/Os, or 0.05 ms. The B-tree insert costs 16 ms, 320 times more.

**Explanation: one point for each**

- A B-tree insert pays random page I/O for one entry when the index does not fit in memory.
- The LSM-tree collects inserts in a memory component and moves them to disk by merging in key order.
- A merge reads and writes large sequential blocks, and each page written carries many new entries, so the I/O per entry is a fraction of a page.
- With several components of geometrically growing size the merge cost is proportional to the sum of the ratios, smallest when the ratios are equal.
- The price is paid by reads, which may have to look in every component, and by the delay before an entry reaches the largest component.
