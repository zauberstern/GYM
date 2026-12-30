# ARIES: A Transaction Recovery Method Supporting Fine-Granularity Locking and Partial Rollbacks Using Write-Ahead Logging: Test Forms

`DBS-701` · [assignment sheets](aries.md) · [answer key](aries.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Restart recovery: analysis, redo, undo and compensation records

`DBS-701/aries/u01`

**Form A**

- **a1.** Each transaction's records are chained by prevLSN in log order. Analysis starts at the begin checkpoint record of the last complete checkpoint. Log (LSN: record): 10: T1 update P5; 20: T2 update P6; 30: T1 update P7; 40: begin checkpoint; 50: end checkpoint (transaction table: T1 lastLSN 30, T2 lastLSN 20; dirty page table: P5 recLSN 10, P7 recLSN 30); 60: T3 update P5; 70: T1 commit; 80: T2 update P8; 90: T1 end; 100: T3 abort; 110: T3 CLR for LSN 60 on P5, undoNextLSN none; 120: T2 update P7; 130: T4 update P6. Then the system crashes. Give the transaction table and the dirty page table at the end of analysis, and the LSN at which redo starts.
- **a2.** Same log as in the previous problem: 10: T1 update P5; 20: T2 update P6; 30: T1 update P7; 40: begin checkpoint; 50: end checkpoint (transaction table: T1 lastLSN 30, T2 lastLSN 20; dirty page table: P5 recLSN 10, P7 recLSN 30); 60: T3 update P5; 70: T1 commit; 80: T2 update P8; 90: T1 end; 100: T3 abort; 110: T3 CLR for LSN 60 on P5, undoNextLSN none; 120: T2 update P7; 130: T4 update P6. On disk, P5 has pageLSN 60, P6 has pageLSN 20 and P7 has pageLSN 30; P8 was never written. Which records does redo apply, and which compensation records does undo write, in order, each with its undoNextLSN?

**Form B**

- **b1.** Each transaction's records are chained by prevLSN in log order. Analysis starts at the begin checkpoint record of the last complete checkpoint. Log (LSN: record): 10: T1 update P1; 20: T2 update P2; 30: T2 update P3; 40: T2 commit; 50: begin checkpoint; 60: end checkpoint (transaction table: T1 lastLSN 10, T2 committed with lastLSN 40; dirty page table: P1 recLSN 10, P3 recLSN 30); 70: T3 update P1; 80: T2 end; 90: T1 update P4; 100: T3 update P3; 110: T1 abort; 120: T1 CLR for LSN 90 on P4, undoNextLSN 10; 130: T4 update P2; 140: T4 commit. Then the system crashes. Give the transaction table and the dirty page table at the end of analysis, and the LSN at which redo starts.
- **b2.** Same log as in the previous problem: 10: T1 update P1; 20: T2 update P2; 30: T2 update P3; 40: T2 commit; 50: begin checkpoint; 60: end checkpoint (transaction table: T1 lastLSN 10, T2 committed with lastLSN 40; dirty page table: P1 recLSN 10, P3 recLSN 30); 70: T3 update P1; 80: T2 end; 90: T1 update P4; 100: T3 update P3; 110: T1 abort; 120: T1 CLR for LSN 90 on P4, undoNextLSN 10; 130: T4 update P2; 140: T4 commit. On disk, P1 has pageLSN 70, P2 has pageLSN 20, P3 has pageLSN 30 and P4 has pageLSN 90. Which records does redo apply, and which compensation records does undo write, in order, each with its undoNextLSN?

**Explain (both forms).** Explain the three passes of ARIES restart and why each needs the one before it.
