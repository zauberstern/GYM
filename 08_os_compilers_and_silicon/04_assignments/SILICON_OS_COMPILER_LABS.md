# Track 8 (`SIL-701`) — Assignments: Rust OS Kernel, 5-Stage Compiler, Kernel Perf & Lock-Free C++20

> **Credibility Rule:** Every assignment below produces a runnable, externally verifiable binary/repo with automated test suites, sanitizer logs (`ASan`/`UBSan`/`TSan`), and `perf`/eBPF flame graphs — zero hand-waving essays.

---

## Assignment Ladder (External Repos Linked to `GYM` Ledger)

| ID | Lab / Capstone | Canonical Anchor | Hard Verification Gate |
| :--- | :--- | :--- | :--- |
| **A01** | **Rust RISC-V OS Kernel (`rCore` Ch. 1–5)** | Tsinghua `rCore` + *OSTEP* Virtualization | Boots on QEMU RISC-V; passes Sv39 virtual memory, trap handling, and preemptive stride scheduler tests. |
| **A02** | **OS Persistence & IPC (`rCore` Ch. 6–9)** | Tsinghua `rCore` + *OSTEP* Persistence | Implements crash-consistent EasyFS (`fsync` + inode bitmap), pipes, signals, and mutex/condvar syscalls. |
| **A03** | **5-Stage OO Compiler (`minidecaf` PA1–PA5)** | Tsinghua `minidecaf` + Cooper & Torczon | Compiles recursive & OO programs through Lexer/Parser → Type Checker → TAC → SSA/DCE Optimization → Graph-Coloring Register Allocator → RISC-V assembly passing 100% test suite. |
| **A04** | **User-Space TCP Stack** | Stanford `CS144` + Tsinghua `TCP-Lab-Docs` | Passes sliding-window retransmission, out-of-order reassembly, congestion control, and 10% packet-loss chaos harness. |
| **A05** | **Cache-Aligned Lock-Free SPSC Ring Buffer (C++20)** | Anthony Williams *C++ Concurrency in Action* | Zero-lock, zero-CAS, `memory_order_acquire`/`release` ring buffer (`alignas(64)`); passes `10^8` messages/sec benchmark + `ThreadSanitizer` (`-fsanitize=thread`) with `0` data races. |
| **A06** | **USE Method & eBPF Flame-Graph Bottleneck Kill** | Brendan Gregg *Systems Performance* | Profile a deliberately degraded multi-threaded server using `perf` / `bpftrace` (On-CPU + Off-CPU Flame Graphs); document before/after p99 latency drop (`>= 5×`) with raw flame-graph SVGs. |
