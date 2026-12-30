# ARIES: A Transaction Recovery Method Supporting Fine-Granularity Locking and Partial Rollbacks Using Write-Ahead Logging: Answer Key

`DBS-701` · [assignment sheets](aries.md) · [test forms](aries.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Restart recovery: analysis, redo, undo and compensation records

**Opening questions**

1. Repeating history brings every page to its exact state at the crash, so that undo can then work logically from a known state and log its own compensation records. Skipping loser updates would leave pages in states that the log records and pageLSNs do not describe.
2. To the next record of the same transaction that still has to be undone (the prevLSN of the record just compensated). After a crash during undo, recovery jumps there and never undoes the same update twice, so rollback work is bounded.

**The steps left to you**

1. Decide for LSN 50, 90, 100 and 120 whether redo applies, using the pageLSN on disk.
2. Start T1's undo from the undoNextLSN of its last compensation record, not from LSN 90.
3. Write the compensation records in decreasing order of the LSN they undo.

Answer: Losers T1 (lastLSN 120) and T3 (lastLSN 100). Redo applies 90, 100 and 120; 50 is skipped because P3 has pageLSN 50. Undo writes compensation records for 100 (undoNextLSN 80), 80 (none), 50 (undoNextLSN 10) and 10 (none). LSN 90 is not undone again.

**Form A**

- **a1.** Transaction table: T2 lastLSN 120, T3 lastLSN 110, T4 lastLSN 130, all to be undone (T1 was removed by its end record). Dirty page table: P5 recLSN 10, P7 recLSN 30, P8 recLSN 80, P6 recLSN 130. Redo starts at LSN 10.
- **a2.** Redo applies 80, 110, 120 and 130. It skips 10 and 60 (P5 has pageLSN 60), 30 (P7 has pageLSN 30) and 20 (P6's recLSN is 130, so the page is not even read). Undo: compensation record for 130 (none; T4 ends), for 120 (undoNextLSN 80), for 80 (undoNextLSN 20), for 20 (none; T2 ends). T3 needs no new compensation record: its last one has undoNextLSN none, so it only gets an end record.

**Form B**

- **b1.** Transaction table: T1 lastLSN 120, to be undone; T3 lastLSN 100, to be undone; T4 committed with lastLSN 140 (it only needs an end record). T2 was removed by its end record. Dirty page table: P1 recLSN 10, P3 recLSN 30, P4 recLSN 90, P2 recLSN 130. Redo starts at LSN 10.
- **b2.** Redo applies 100, 120 and 130. It skips 10 and 70 (P1 has pageLSN 70), 30 (P3 has pageLSN 30), 90 (P4 has pageLSN 90) and 20 (P2's recLSN is 130). Undo: compensation record for 100 (undoNextLSN 70), for 70 (none; T3 ends), for 10 (none; T1 ends). T1's undo starts from the undoNextLSN 10 of its record at 120, so LSN 90 is not undone again. T4 is a winner and is not touched.

**Explanation: one point for each**

- Analysis scans forward from the last checkpoint and rebuilds the transaction table (who was active) and the dirty page table (which pages may be stale and from which LSN).
- Redo scans forward from the smallest recLSN and repeats every logged change, including those of losers and compensation records, that the page on disk does not yet contain.
- The test for redo is the pageLSN: a change is applied only if the page's pageLSN is below the record's LSN, which makes redo idempotent.
- Undo walks the losers backwards, always taking the largest LSN still to undo, and writes a compensation record for each undone update.
- Compensation records are redo-only and carry undoNextLSN, so a crash during recovery never undoes an update twice and recovery always makes progress.
