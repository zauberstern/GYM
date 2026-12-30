# Database Internals: A Deep Dive into How Distributed Data Systems Work: Test Forms

`DBS-701` · [assignment sheets](petrov.md) · [answer key](petrov.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Storage engine architecture and B-tree basics

`DBS-701/petrov/u01`

**Form A**

- **a1.** B+tree rules: a leaf holds at most 2 keys; a leaf with 3 keys splits, the left leaf keeps the 2 smallest keys, the right leaf takes the third, and that third key is copied into the parent. An internal node holds at most 2 keys; with 3 keys it splits by moving its middle key up, leaving 1 key on each side. Insert 8, 3, 12, 5, 1, 9, 14, 7 in this order into an empty tree and give the final tree.
- **a2.** A B+tree stores 5,000,000 records in its leaves. A full leaf holds 100 records, a full internal node has 200 child pointers, and every node is 70% full. How many levels does the tree have, and how many page reads does a point lookup need when only the root is cached?

**Form B**

- **b1.** B+tree rules: a leaf holds at most 2 keys; a leaf with 3 keys splits, the left leaf keeps the 2 smallest keys, the right leaf takes the third, and that third key is copied into the parent. An internal node holds at most 2 keys; with 3 keys it splits by moving its middle key up, leaving 1 key on each side. Insert 15, 4, 22, 9, 30, 2, 11, 18 in this order into an empty tree and give the final tree.
- **b2.** A B+tree stores 12,000,000 records in its leaves. A full leaf holds 80 records, a full internal node has 250 child pointers, and every node is 75% full. How many levels does the tree have, and how many page reads does a point lookup need when the root and the level below it are cached?

**Explain (both forms).** Explain how a B+tree stays balanced under inserts, and why that makes it a good structure for a disk.

## u02: Page layout, slotted pages and B-tree implementation

`DBS-701/petrov/u02`

**Form A**

- **a1.** Slotted page rules: the header sits at the start of the page, the slot array follows it with one 2-byte slot per cell, kept in key order; cells are written from the end of the page towards the front in arrival order; deleting a cell removes its slot and leaves the cell's bytes as a hole until the page is compacted. A page has 512 bytes and a 24-byte header. Operations in order: insert (70, 100), insert (20, 60), insert (50, 140), delete key 20, insert (35, 90), where a pair is (key, cell size). Give the slot array with offsets, the contiguous free space and the total free space, and say whether a 120-byte cell fits before and after compaction.
- **a2.** A 4,096-byte page has a 24-byte header and uses 4-byte slots. (a) How many 60-byte cells fit? (b) A 10,000-byte record keeps its first 1,000 bytes in the cell and the rest in overflow pages that each carry 4,088 payload bytes. How many overflow pages does it need?

**Form B**

- **b1.** Slotted page rules: the header sits at the start of the page, the slot array follows it with one 2-byte slot per cell, kept in key order; cells are written from the end of the page towards the front in arrival order; deleting a cell removes its slot and leaves the cell's bytes as a hole until the page is compacted. A page has 512 bytes and a 32-byte header. Operations in order: insert (15, 80), insert (90, 120), insert (40, 50), delete key 90, insert (60, 150), where a pair is (key, cell size). Give the slot array with offsets, the contiguous free space and the total free space, and say whether a 160-byte cell fits before and after compaction.
- **b2.** An 8,192-byte page has a 32-byte header and uses 4-byte slots. (a) How many 100-byte cells fit? (b) A 30,000-byte record keeps its first 2,000 bytes in the cell and the rest in overflow pages that each carry 8,184 payload bytes. How many overflow pages does it need?

**Explain (both forms).** Explain the slotted page layout to someone who is about to write the page code for a storage engine.

## u03: Buffer management, the write-ahead rule and recovery policies

`DBS-701/petrov/u03`

**Form A**

- **a1.** CLOCK rules: an empty frame is filled first, in frame order; a page's reference bit is set to 1 when it is loaded and on every hit; on a miss with no empty frame the hand sweeps from its position, clearing bits that are 1, and evicts the first page whose bit is 0, then moves one frame on. The hand starts at frame 0. The pool has 4 frames. Pages are referenced in the order P Q R S P T Q U R P V; the first reference to P, the reference to S and the second reference to Q are writes. Give the number of hits, the evictions in order, the final frames in frame order and the evictions that force a page write.
- **a2.** The log has been flushed up to LSN 120. Three dirty pages are in the pool with pageLSN 115 (page A), 130 (page B) and 120 (page C). (a) Which pages may be written to disk now? (b) A transaction's commit record has LSN 140: what must happen before the commit is acknowledged, and must any of the three pages be written for the commit?

**Form B**

- **b1.** CLOCK rules: an empty frame is filled first, in frame order; a page's reference bit is set to 1 when it is loaded and on every hit; on a miss with no empty frame the hand sweeps from its position, clearing bits that are 1, and evicts the first page whose bit is 0, then moves one frame on. The hand starts at frame 0. The pool has 4 frames. Pages are referenced in the order K L M N L O K P L M Q; the first reference to L, the reference to O and the second reference to K are writes. Give the number of hits, the evictions in order, the final frames in frame order and the evictions that force a page write.
- **b2.** The log has been flushed up to LSN 300. Four dirty pages are in the pool with pageLSN 310 (page X), 295 (page Y), 300 (page Z) and 305 (page W). (a) Which pages may be written to disk now? (b) A transaction's commit record has LSN 320: what must happen before the commit is acknowledged, and which pages may be written afterwards?

**Explain (both forms).** Explain the steal and force policies and what each choice costs at run time and at recovery.

## u04: B-tree variants and log-structured storage

`DBS-701/petrov/u04`

**Form A**

- **a1.** Two sorted runs are merged; an entry is (key, sequence number, value) and DEL marks a tombstone. Newer run: (2, 17, b), (5, 21, DEL), (9, 12, x). Older run: (1, 3, a), (5, 8, e), (7, 9, g), (9, 4, w). Give the output run (a) when older data may exist in lower levels, and (b) when the output is the lowest level.
- **a2.** Write amplification model: every entry is written once to the log, once when the memtable is flushed, and then $T$ times at each level under leveled compaction or once at each level under tiered compaction. Leveled compaction, first level 2 GB, $T = 10$, 150 GB of data. (a) How many levels and what write amplification? (b) Level 0 holds 4 files and every run has a Bloom filter with a 1% false positive rate: for a key that does not exist, how many runs are checked and how many file reads are expected?

**Form B**

- **b1.** Two sorted runs are merged; an entry is (key, sequence number, value) and DEL marks a tombstone. Newer run: (11, 52, m), (14, 60, DEL), (20, 58, DEL). Older run: (11, 30, k), (13, 31, n), (14, 29, p), (21, 35, DEL). Give the output run (a) when older data may exist in lower levels, and (b) when the output is the lowest level.
- **b2.** Write amplification model: every entry is written once to the log, once when the memtable is flushed, and then $T$ times at each level under leveled compaction or once at each level under tiered compaction. Leveled compaction, first level 0.5 GB, $T = 8$, 250 GB of data. (a) How many levels and what write amplification? (b) Level 0 holds 6 files and every run has a Bloom filter with a 2% false positive rate: for a key that does not exist, how many runs are checked and how many file reads are expected?

**Explain (both forms).** Explain what an LSM-tree trades away compared with a B-tree, and how leveled and tiered compaction move that trade.
