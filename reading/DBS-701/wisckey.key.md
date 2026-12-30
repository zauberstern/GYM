# WiscKey: Separating Keys from Values in SSD-Conscious Storage: Answer Key

`DBS-701` · [assignment sheets](wisckey.md) · [test forms](wisckey.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Key-value separation, the value log and its garbage collection

**Opening questions**

1. Only the keys have to be sorted. The values are usually most of the bytes, so compaction spends most of its writes moving data whose order does not matter.
2. Space in the log held by deleted or overwritten values must be reclaimed by a garbage collector, range scans turn into random reads of the log, and a crash can leave the tree and the log out of step, so lookups must validate what a pointer leads to.

**The steps left to you**

1. Compute the tree size from 40 bytes per entry.
2. Divide.
3. Relate tree size to the number of levels and to caching.

Answer: The tree holds 40 GB, 103 times less than the 4,120 GB of data. It has fewer levels and much more of it fits in memory, so a lookup costs few tree reads plus one read of the value log.

**Form A**

- **a1.** $(15 \cdot 44 + 2080) / 2080 = 1.32$. Tree: $2 \cdot 10^9 \cdot 44$ bytes is 88 GB. Value log: $2 \cdot 10^9 \cdot 2080$ bytes is 4,160 GB.
- **a2.** Freeing a chunk yields 40% of it for new data at the cost of rewriting 60%, so the log writes $1 / (1 - 0.6) = 2.5$ bytes per user byte. Effective: $(15 \cdot 44 + 2.5 \cdot 2080) / 2080 = 2.82$.

**Form B**

- **b1.** 512-byte values: $(10 \cdot 28 + 528) / 528 = 1.53$. 64-byte values: $(10 \cdot 28 + 80) / 80 = 4.5$. The gain shrinks as values approach the size of key plus pointer; for small values separation saves little and still costs an extra read.
- **b2.** The log writes $1 / (1 - 0.75) = 4$ bytes per user byte. Effective: $(10 \cdot 28 + 4 \cdot 528) / 528 = 4.53$.

**Explanation: one point for each**

- Only keys and value pointers go into the LSM-tree; values are appended once to a value log.
- Compaction rewrites small entries, so write amplification falls and the tree is small enough to cache.
- Range scans must fetch values from scattered log positions; the design relies on parallel random reads being fast on SSDs.
- The log needs garbage collection: live values are found by looking the key up in the tree and are re-appended, which costs writes that grow with the live fraction.
- Crash consistency: a lookup checks that the pointer lands inside the log and on the right key, and the log itself can serve as the write-ahead log for the tree.
