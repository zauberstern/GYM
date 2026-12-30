# WiscKey: Separating Keys from Values in SSD-Conscious Storage: Assignment Sheets

`DBS-701` · Lanyu Lu, Thanumalai Sankaranarayana Pillai, Andrea Arpaci-Dusseau, Remzi Arpaci-Dusseau · USENIX FAST 2016 · [course reading page](README.md) · [test forms](wisckey.tests.md) · [answer key](wisckey.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Key-value separation, the value log and its garbage collection

`DBS-701/wisckey/u01` · read: Sections on background and motivation (write and read amplification) and on the WiscKey design (sections 2 and 3) · 4 hours

**Before reading, attempt these two questions.**

1. In an LSM-tree, which part of an entry has to be kept sorted, and which part makes up most of the bytes that compaction rewrites?
2. If values live in a separate append-only log, what new work appears that an ordinary LSM-tree does not have?

**Worked example.** Model: the LSM-tree stores only the key and a pointer into the value log; the value log stores key and value once. Effective write amplification is the bytes written to the device per byte of key and value the user wrote. Keys are 24 bytes, pointers 16 bytes, values 4,096 bytes, and the LSM-tree has write amplification 12. Compute the effective write amplification, ignoring garbage collection.

1. User bytes per pair: $24 + 4096 = 4120$.
2. The tree writes key and pointer 12 times: $12 \cdot 40 = 480$ bytes.
3. The value log writes the pair once: 4,120 bytes.
4. Effective write amplification: $(480 + 4120) / 4120$.

Answer: About 1.12, against 12 for an LSM-tree that keeps values inline.

**Now you, with some steps given.** Same sizes as the worked example (24-byte keys, 16-byte pointers, 4,096-byte values). The store holds $10^9$ pairs. How large is the data in the value log, how large is the LSM-tree, and what does the ratio mean for lookups?

1. Value log: $10^9 \cdot 4120$ bytes is 4,120 GB.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain the design of WiscKey and the three problems that separating keys from values creates.

Sit it: `make sit UNIT=DBS-701/wisckey/u01`
