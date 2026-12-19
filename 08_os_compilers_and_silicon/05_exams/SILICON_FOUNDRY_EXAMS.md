# Track 8 (`SIL-701`) — Proctored Exams & Silicon Foundry Defense

> **Exam Policy:** Closed-book, timed, logged with `scripts/gym_watch.py` (`0` unflagged paste bursts). Every pass requires runnable proof + oral/written defense.

---

## Mandatory Examination Gates

| Exam | Duration | Format | Pass Threshold |
| :--- | :-: | :--- | :--- |
| **EX-SIL-01: OS & Virtual Memory Closed-Book Comp** | `120 min` | Written trace + C/Rust kernel patch: walk a 3-level Sv39 page-table translation by hand, diagnose a Mesa-semantics condvar race, and prove crash consistency of ordered vs. data journaling. | `>= 85%` + zero logical bugs |
| **EX-SIL-02: Compiler Codegen & RegAlloc Live Exam** | `120 min` | Implement a live liveness-analysis + interference-graph coloring pass on a fresh TAC IR subset and emit valid RISC-V assembly. | `100%` passing hidden IR test cases |
| **EX-SIL-03: Live Kernel Performance & Lock-Free Triage** | `90 min` | Given an unknown stalling Linux/C++20 service: (1) isolate the root cause via Brendan Gregg's USE Method + Off-CPU Flame Graph, (2) fix a subtle ARM64 `memory_order_relaxed` visibility bug under TSan. | Root cause proved + `>= 4×` p99 improvement + `0` TSan warnings |
| **EX-SIL-04: Silicon Foundry Oral Defense** | `45 min` | Unscripted architecture & kernel defense walking from Verilog pipeline hazard forwarding → RISC-V trap frame → `rCore` syscall → C++20 cache-line MESI coherence. | Zero hand-waving on hardware/OS boundary |
