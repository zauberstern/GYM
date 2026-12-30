# ARIES: A Transaction Recovery Method Supporting Fine-Granularity Locking and Partial Rollbacks Using Write-Ahead Logging: Assignment Sheets

`DBS-701` · C. Mohan, Don Haderle, Bruce Lindsay, Hamid Pirahesh, Peter Schwarz · ACM Transactions on Database Systems 17(1), 1992 · [course reading page](README.md) · [test forms](aries.tests.md) · [answer key](aries.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Restart recovery: analysis, redo, undo and compensation records

`DBS-701/aries/u01` · read: Sections on the overview of ARIES, data structures, normal processing and restart processing (sections 3 to 6 in the journal version) · 8 hours

**Before reading, attempt these two questions.**

1. During redo, ARIES repeats changes of transactions it is about to roll back. Why not skip them?
2. What does the undoNextLSN field of a compensation log record point to, and what does it buy?

**Worked example.** Each transaction's records are chained by prevLSN in log order. Analysis starts at the begin checkpoint record of the last complete checkpoint. Log (LSN: record): 10: T1 update P1; 20: T2 update P2; 30: begin checkpoint; 40: end checkpoint (transaction table: T1 lastLSN 10, T2 lastLSN 20; dirty page table: P1 recLSN 10, P2 recLSN 20); 50: T1 update P3; 60: T2 commit; 70: T2 end; 80: T3 update P2; 90: T1 update P1; 100: T3 update P4. Then the system crashes. On disk, P1 has pageLSN 10 and P2 has pageLSN 80; P3 and P4 were never written. Give the tables after analysis, the redo start point, the records redone, and the compensation records written by undo in order.

1. Analysis starts at LSN 30 with the checkpoint's tables. 50 adds P3 with recLSN 50 and sets T1's lastLSN to 50. 60 and 70 commit and remove T2. 80 adds T3 (P2 is already in the dirty page table with recLSN 20). 90 sets T1's lastLSN to 90. 100 adds P4 with recLSN 100 and sets T3's lastLSN to 100.
2. Transaction table: T1 lastLSN 90, T3 lastLSN 100, both to be undone. Dirty page table: P1 10, P2 20, P3 50, P4 100.
3. Redo starts at the smallest recLSN, 10. LSN 10 is skipped (pageLSN of P1 is 10). 20 and 80 are skipped (pageLSN of P2 is 80). 50, 90 and 100 are redone.
4. Undo takes the largest LSN still to undo each time: 100 (T3), 90 (T1), 80 (T3), 50 (T1), 10 (T1). Each compensation record's undoNextLSN is the prevLSN of the record it undoes.

Answer: Losers T1 and T3. Dirty page table P1 10, P2 20, P3 50, P4 100. Redo from LSN 10 redoes 50, 90, 100. Compensation records in order: for 100 (undoNextLSN 80), for 90 (undoNextLSN 50), for 80 (none; T3 ends), for 50 (undoNextLSN 10), for 10 (none; T1 ends).

**Now you, with some steps given.** Each transaction's records are chained by prevLSN in log order. Analysis starts at the begin checkpoint record of the last complete checkpoint. Take the log of the worked example (10: T1 update P1; 20: T2 update P2; 30: begin checkpoint; 40: end checkpoint (transaction table: T1 lastLSN 10, T2 lastLSN 20; dirty page table: P1 recLSN 10, P2 recLSN 20); 50: T1 update P3; 60: T2 commit; 70: T2 end; 80: T3 update P2; 90: T1 update P1; 100: T3 update P4) and append: 110: T1 abort; 120: T1 CLR for LSN 90 on P1, undoNextLSN 50. Then the system crashes. On disk, P1 has pageLSN 10, P2 has pageLSN 80 and P3 has pageLSN 50; P4 was never written. Give the transaction table after analysis, the records redone and the compensation records written by undo.

1. Analysis ends with T1 lastLSN 120 and T3 lastLSN 100; the dirty page table is as before: P1 10, P2 20, P3 50, P4 100.
2. A compensation record is redone like an update when the page's pageLSN is below its LSN.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain the three passes of ARIES restart and why each needs the one before it.

Sit it: `make sit UNIT=DBS-701/aries/u01`
