# Database Internals: A Deep Dive into How Distributed Data Systems Work: Answer Key

`DBS-701` · [assignment sheets](petrov.md) · [test forms](petrov.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Storage engine architecture and B-tree basics

**Opening questions**

1. Every node visited is a page read. High fanout keeps the height at three or four levels for millions of keys, and keys that are compared together sit on the same page.
2. Only the leaves hold records or record pointers. Internal nodes hold separator keys and child pointers, and a separator may be a copy of a key that still sits in a leaf.

**The steps left to you**

1. Insert 100, split the leaf and copy the separator up.
2. The root now has 4 keys: split it and say which key moves up to the new root.

Answer: New root [70]; its left child [30 50] with leaves [10 20], [30 40], [50 60]; its right child [90] with leaves [70 80], [90 100]. Height 3.

**Form A**

- **a1.** Root [8]; left internal node [5] with leaves [1 3], [5 7]; right internal node [12] with leaves [8 9], [12 14]. Check points on the way: after 12 the root is [12] over [3 8], [12]; after 5 the root is [8 12]; inserting 1 splits leaf [1 3 5], gives the root 3 keys and splits it, moving 8 up.
- **a2.** Leaves: $5{,}000{,}000 / 70 = 71{,}429$ (rounded up). Next level: $71{,}429 / 140 = 511$ nodes. Next: $511 / 140 = 4$ nodes. Then the root. 4 levels; a lookup reads 3 pages below the cached root.

**Form B**

- **b1.** Root [15]; left internal node [9] with leaves [2 4], [9 11]; right internal node [22] with leaves [15 18], [22 30]. Check points on the way: after 9 the root is [15 22] over [4 9], [15], [22]; inserting 2 splits leaf [2 4 9], gives the root 3 keys and splits it, moving 15 up.
- **b2.** Leaves: $12{,}000{,}000 / 60 = 200{,}000$. Next level: $200{,}000 / 187.5 = 1{,}067$ nodes (rounded up). Next: $1{,}067 / 187.5 = 6$ nodes. Then the root. 4 levels; with the top two levels cached a lookup reads 2 pages.

**Explanation: one point for each**

- All records are in the leaves, and every leaf is at the same depth.
- An insert goes to one leaf; only an overflowing node splits.
- A leaf split copies a separator up; an internal split moves a key up.
- The tree grows in height only when the root splits, so it grows from the top and stays balanced.
- High fanout keeps the height at a few levels, so a lookup costs a few page reads.

## u02: Page layout, slotted pages and B-tree implementation

**Opening questions**

1. The slot array is a level of indirection: a record can be moved inside the page (for compaction or growth) by changing the offset stored in its slot, and no outside pointer has to change.
2. About half full, because every split leaves a half-full left leaf that is never touched again. A bulk loader (or a right-only append rule) fills each leaf to the chosen fill factor and builds the parents bottom up.

**The steps left to you**

1. Write the slot array in key order.
2. Contiguous free space is the gap between the end of the slot array and offset 86.
3. Total free space is the page size minus header, slots and live cells; a new cell needs its size plus 2 bytes for a slot.

Answer: Slots: key 25 at 156, key 33 at 86, key 40 at 226. Contiguous free space $86 - 22 = 64$ bytes; total free space $256 - 16 - 6 - 120 = 114$ bytes. A 100-byte cell needs 102 bytes: it does not fit now, and it fits after compaction.

**Form A**

- **a1.** Slots: key 35 at 122, key 50 at 212, key 70 at 412. Contiguous free space $122 - 30 = 92$ bytes. Total free space $512 - 24 - 6 - 330 = 152$ bytes. The cell needs 122 bytes with its slot: it does not fit before compaction and fits after.
- **a2.** (a) $(4096 - 24) / (60 + 4) = 63.6$, so 63 cells. (b) $9{,}000 / 4{,}088 = 2.2$, so 3 overflow pages.

**Form B**

- **b1.** Slots: key 15 at 432, key 40 at 262, key 60 at 112. Contiguous free space $112 - 38 = 74$ bytes. Total free space $512 - 32 - 6 - 280 = 194$ bytes. The cell needs 162 bytes with its slot: it does not fit before compaction and fits after.
- **b2.** (a) $(8192 - 32) / (100 + 4) = 78.5$, so 78 cells. (b) $28{,}000 / 8{,}184 = 3.4$, so 4 overflow pages.

**Explanation: one point for each**

- A fixed header, then a slot array growing forward, and cells growing backward from the end of the page.
- Each slot holds the offset of one cell; outside references use the slot number.
- Slots are kept in key order so a binary search runs over the slot array while cells stay where they were written.
- A delete leaves a hole; compaction rewrites the live cells to make the free space contiguous again.
- The header carries what recovery and checks need, such as a checksum, a version or magic number and sibling or rightmost pointers.

## u03: Buffer management, the write-ahead rule and recovery policies

**Opening questions**

1. If the page reached disk first and the system crashed, there would be no record with which to undo the change of an uncommitted transaction, or to know what was changed at all.
2. Steal. Recovery must be able to undo changes that are on disk but belong to transactions that never committed, so the log needs undo information.

**The steps left to you**

1. Evict that page; decide whether it must be written first.
2. Place C, advance the hand and repeat the sweep for the reference to D.

Answer: C evicts D, which is dirty and is written first. Frames C A E, bits 1 1 0, hand at 1. D then evicts E (the hand clears A's bit and finds E with bit 0). Final frames: C, A, D.

**Form A**

- **a1.** 2 hits (the second P and the second Q). Evictions: P, R, S, Q, T. Final frames: V, P, U, R. Forced writes: P, S and Q.
- **a2.** (a) A and C: their pageLSN is not above the flushed LSN. B must wait until the log is flushed through 130. (b) The log must be flushed through LSN 140. No page has to be written (no-force); after the flush B may be written too.

**Form B**

- **b1.** 1 hit (the second L). Evictions: K, L, M, N, O, K. Final frames: M, Q, P, L. Forced writes: L, O and K (K on its second eviction).
- **b2.** (a) Y and Z. X needs the log flushed through 310 and W through 305. (b) The log must be flushed through LSN 320 before the acknowledgement. After that all four pages may be written, and none has to be.

**Explanation: one point for each**

- Steal: a dirty page of an uncommitted transaction may be written to disk; this frees the buffer pool from holding all uncommitted changes.
- Steal means recovery needs undo.
- Force: all pages a transaction changed are written at commit; no-force lets commit write only the log.
- No-force means recovery needs redo.
- Steal with no-force is the usual choice, and it is safe only with the write-ahead rule: log before page, and log flushed through the commit record before the commit is acknowledged.

## u04: B-tree variants and log-structured storage

**Opening questions**

1. It writes a tombstone, a newer entry that hides older versions of the key. The tombstone can be dropped only when a compaction is sure no older version remains below it, for example when merging into the lowest level.
2. After a no the key is certainly not in the table, so the read is skipped. After a yes nothing is certain: the key may be there, or it is a false positive and the read is wasted.

**The steps left to you**

1. Add capacities until the sum reaches 2,000 GB.
2. Apply the model once with $T$ writes per level and once with 1.

Answer: 4 levels (the first three hold only 292 GB). Leveled: $2 + 8 \cdot 4 = 34$. Tiered: $2 + 4 = 6$.

**Form A**

- **a1.** (a) (1, 3, a), (2, 17, b), (5, 21, DEL), (7, 9, g), (9, 12, x). (b) The same without the tombstone: (1, 3, a), (2, 17, b), (7, 9, g), (9, 12, x). In both cases (5, 8, e) and (9, 4, w) are dropped as shadowed.
- **a2.** (a) Capacities 2, 20, 200 GB: 3 levels. Write amplification $2 + 10 \cdot 3 = 32$. (b) $4 + 3 = 7$ runs are checked; expected wasted reads $7 \cdot 0.01 = 0.07$.

**Form B**

- **b1.** (a) (11, 52, m), (13, 31, n), (14, 60, DEL), (20, 58, DEL), (21, 35, DEL). (b) (11, 52, m), (13, 31, n). In both cases (11, 30, k) and (14, 29, p) are dropped as shadowed.
- **b2.** (a) Capacities 0.5, 4, 32, 256 GB: 4 levels (three hold only 36.5 GB). Write amplification $2 + 8 \cdot 4 = 34$. (b) $6 + 4 = 10$ runs are checked; expected wasted reads $10 \cdot 0.02 = 0.2$.

**Explanation: one point for each**

- Writes go to a log and a memtable and reach disk as sorted immutable files, so the write path is sequential.
- A read may have to look in several runs; Bloom filters and per-file key ranges cut the wasted reads.
- Compaction merges runs, drops shadowed entries and tombstones, and is the source of write amplification.
- Leveled compaction keeps one run per level: fewer runs to read and less space, more rewriting.
- Tiered compaction keeps several runs per level: less rewriting, more runs to read and more space held by stale versions.
