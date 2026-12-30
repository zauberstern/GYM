# Database Internals: A Deep Dive into How Distributed Data Systems Work: Assignment Sheets

`DBS-701` · Alex Petrov · O'Reilly, 2019, first edition. Part I (chapters 1 to 7) is worked through; Part II on distributed systems is consulted only. · [course reading page](README.md) · [test forms](petrov.tests.md) · [answer key](petrov.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Storage engine architecture and B-tree basics

`DBS-701/petrov/u01` · read: Chapters 1 and 2 · 6 hours

**Before reading, attempt these two questions.**

1. Why does a tree stored on disk use nodes with hundreds of children instead of two?
2. In a B+tree, which nodes hold the records or record pointers, and what do the other nodes hold?

**Worked example.** B+tree rules: a leaf holds at most 3 keys; a leaf with 4 keys splits, the left leaf keeps the 2 smallest keys, the right leaf takes the other 2, and the right leaf's first key is copied into the parent. An internal node holds at most 3 keys; with 4 keys it splits by moving its third smallest key up, leaving 2 keys on the left and 1 on the right. Insert 10, 20, 30, 40, 50, 60, 70 in this order into an empty tree and give the final tree.

1. 10, 20, 30 fill the single leaf: [10 20 30].
2. 40 overflows it: split into [10 20] and [30 40], copy 30 up. Root [30].
3. 50 goes to the right leaf: [30 40 50].
4. 60 overflows that leaf: split into [30 40] and [50 60], copy 50 up. Root [30 50].
5. 70 goes to the last leaf: [50 60 70]. The root has 2 keys, so it does not split.

Answer: Root [30 50]; leaves [10 20], [30 40], [50 60 70]. Height 2.

**Now you, with some steps given.** Continue from the tree of the worked example (root [30 50]; leaves [10 20], [30 40], [50 60 70]) with the same rules. Insert 80, 90, 100 and give the final tree.

1. 80 overflows the last leaf: split into [50 60] and [70 80], copy 70 up. Root [30 50 70].
2. 90 goes to the last leaf: [70 80 90].

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how a B+tree stays balanced under inserts, and why that makes it a good structure for a disk.

Sit it: `make sit UNIT=DBS-701/petrov/u01`

<a id="u02"></a>

## u02: Page layout, slotted pages and B-tree implementation

`DBS-701/petrov/u02` · read: Chapters 3 and 4 · 6 hours

**Before reading, attempt these two questions.**

1. A page stores variable-size records. Why do other pages point to a slot number in this page and not to a byte offset?
2. Keys arrive in ascending order and are inserted one at a time with ordinary half splits. How full are the leaves afterwards, and what does a bulk loader do instead?

**Worked example.** Slotted page rules: the header sits at the start of the page, the slot array follows it with one 2-byte slot per cell, kept in key order; cells are written from the end of the page towards the front in arrival order; deleting a cell removes its slot and leaves the cell's bytes as a hole until the page is compacted. A page has 256 bytes and a 16-byte header. Cells arrive as (key, size): (40, 30), (10, 50), (25, 20). Give the slot array with cell offsets and the contiguous free space.

1. Cell for key 40 takes bytes 226 to 255: offset 226.
2. Cell for key 10 takes the 50 bytes before it: offset 176.
3. Cell for key 25 takes the 20 bytes before that: offset 156.
4. Slots are kept in key order: 10, 25, 40. Three slots end at byte $16 + 3 \cdot 2 = 22$.
5. Free space lies between byte 22 and byte 156.

Answer: Slots in order: key 10 at 176, key 25 at 156, key 40 at 226. Contiguous free space: 134 bytes.

**Now you, with some steps given.** Continue with the page of the worked example. Delete key 10, then insert a cell (33, 70). Give the slot array, the contiguous free space and the total free space. Can a 100-byte cell be added now without compaction? After compaction?

1. Deleting key 10 removes its slot; bytes 176 to 225 become a 50-byte hole.
2. The new cell is written below offset 156: it starts at 86.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain the slotted page layout to someone who is about to write the page code for a storage engine.

Sit it: `make sit UNIT=DBS-701/petrov/u02`

<a id="u03"></a>

## u03: Buffer management, the write-ahead rule and recovery policies

`DBS-701/petrov/u03` · read: Chapter 5 · 6 hours

**Before reading, attempt these two questions.**

1. Why must a log record reach disk before the page change it describes?
2. A buffer pool evicts a dirty page of a transaction that has not committed. What is this policy called, and what must recovery be able to do because of it?

**Worked example.** CLOCK rules: an empty frame is filled first, in frame order; a page's reference bit is set to 1 when it is loaded and on every hit; on a miss with no empty frame the hand sweeps from its position, clearing bits that are 1, and evicts the first page whose bit is 0, then moves one frame on. The hand starts at frame 0. The pool has 3 frames. Pages are referenced in the order A B C A D B E A; the references to C and to D are writes that make the page dirty. Give the hits, the evictions in order, the final frames and the evictions that force a page write.

1. A, B, C fill frames 0, 1, 2 with bits 1 1 1. The fourth reference, A, is a hit.
2. D: the hand clears all three bits, returns to frame 0 and evicts A. Frames D B C, bits 1 0 0, hand at 1.
3. B is a hit: bits 1 1 0.
4. E: the hand clears B's bit, finds C with bit 0 at frame 2 and evicts it. C is dirty, so it is written first. Frames D B E, bits 1 0 1, hand at 0.
5. A: the hand clears D's bit, finds B with bit 0 at frame 1 and evicts it. Frames D A E.

Answer: 2 hits. Evictions: A, C, B. Final frames: D, A, E. One forced write: C. D is still in the pool and still dirty.

**Now you, with some steps given.** Continue the worked example from frames D A E with bits 0 1 1 and the hand at frame 2. The next references are C and D (reads). Give the two evictions, the final frames and any forced page write.

1. C: the hand clears E's bit at frame 2, moves to frame 0 and finds D with bit 0.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain the steal and force policies and what each choice costs at run time and at recovery.

Sit it: `make sit UNIT=DBS-701/petrov/u03`

<a id="u04"></a>

## u04: B-tree variants and log-structured storage

`DBS-701/petrov/u04` · read: Chapters 6 and 7 · 7 hours

**Before reading, attempt these two questions.**

1. An LSM-tree never changes a file in place. How does it delete a key, and when can the marker itself be dropped?
2. A Bloom filter for an SSTable answers no for a key. What is certain? It answers yes. What is certain?

**Worked example.** Write amplification model: every entry is written once to the log, once when the memtable is flushed, and then $T$ times at each level under leveled compaction or once at each level under tiered compaction. The first level holds 1 GB, each level is $T = 10$ times larger than the one above, and the store holds 500 GB. How many levels are needed, what is the write amplification under each policy, and what user write rate can a device that sustains 210 MB/s keep up with under each?

1. Level capacities: 1, 10, 100, 1000 GB. The first three hold 111 GB, four hold 1111 GB, so 4 levels.
2. Leveled: $1 + 1 + 10 \cdot 4 = 42$.
3. Tiered: $1 + 1 + 4 = 6$.
4. User rate is device rate divided by write amplification: $210 / 42$ and $210 / 6$.

Answer: 4 levels. Leveled: write amplification 42, 5 MB/s. Tiered: write amplification 6, 35 MB/s.

**Now you, with some steps given.** Write amplification model: every entry is written once to the log, once when the memtable is flushed, and then $T$ times at each level under leveled compaction or once at each level under tiered compaction. The first level holds 4 GB, $T = 8$, and the store holds 2,000 GB. How many levels are needed and what is the write amplification under each policy?

1. Level capacities: 4, 32, 256, 2048 GB.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain what an LSM-tree trades away compared with a B-tree, and how leveled and tiered compaction move that trade.

Sit it: `make sit UNIT=DBS-701/petrov/u04`
