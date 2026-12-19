<img src="../assets/sigils/accademia_linceorum.png" align="right" width="84" alt="Accademia Linceorum" />

# SIL-701: Operating Systems, Compilers, Kernel Performance & Lock-Free C++20

| Priority | Credits | Target Hours | External Judge |
| :--- | :---: | :---: | :--- |
| `P3` (Season III+) | `12` | `180h` | CI-Green `rCore`, `minidecaf`, `CS144` Suites + `0`-Race TSan SPSC Ring Buffer |

---

## I. Scope, Systems Nuance & Hardware Reality

1. **Eliminating Abstraction Illusions:** High-level engineers guess when tail latency spikes. Building a Rust RISC-V OS kernel (`rCore`), a 5-stage compiler (`minidecaf`), a user-space TCP stack (`CS144`), and an FPGA pipelined CPU grounds every software claim in page tables, TLB shootdowns, MESI cache coherence, and branch prediction.
2. **Weak-Memory Concurrency & Safe Reclamation:** Lock-free code that passes x86-64 TSO can silently corrupt data on weakly ordered ARM64/Apple Silicon. Covers C++20 `memory_order_acquire`/`release`, cache-line alignment (`alignas(64)`) to eliminate false sharing, and Epoch-Based Reclamation / Hazard Pointers against ABA corruption.
3. **Scientific Performance Triage:** Anchored in Brendan Gregg's *Systems Performance* (USE Method, On-CPU vs. Off-CPU Flame Graphs, `perf`/`bpftrace` eBPF tracing) so every latency claim is backed by kernel-level evidence.

---

## II. Five-Stage Curriculum Map

| Stage | Directory / Artifact | Purpose |
| :--- | :--- | :--- |
| **1. Readings** | [`01_readings/digests/00_COMPENDIUM_INDEX.md`](01_readings/digests/00_COMPENDIUM_INDEX.md) | **3/3 (100%)** transformative digests (*OSTEP*, Brendan Gregg *Systems Performance*, Anthony Williams *C++ Concurrency in Action*) |
| **2. Lectures** | [`02_lectures/`](02_lectures/) | Tsinghua DCST (`rCore`/`minidecaf`/`thu-cs-lab`) and MIT `6.S081` architecture notes |
| **3. Recitations** | [`03_recitations/`](03_recitations/) | Manual Sv39 page-table walks, SSA liveness traces, and C++ memory-order proofs |
| **4. Assignments** | [`04_assignments/SILICON_OS_COMPILER_LABS.md`](04_assignments/SILICON_OS_COMPILER_LABS.md) | 6 runnable systems builds (`rCore`, `minidecaf`, `CS144` TCP, C++20 SPSC ring buffer, eBPF flame-graph kill) |
| **5. Exams** | [`05_exams/SILICON_FOUNDRY_EXAMS.md`](05_exams/SILICON_FOUNDRY_EXAMS.md) | Closed-book OS/compiler exams, live kernel perf triage, and 45m systems oral defense |

---

## III. Tsinghua DCST & Open-Source Mirror Spine

| Module | Tsinghua Public Source | Open-Access Mirror & Canon | Verifiable Capstone |
| :--- | :--- | :--- | :--- |
| **1. Rust OS Kernel** | [rCore-Tutorial-Book-v3](https://github.com/rcore-os/rCore-Tutorial-Book-v3) · [rCore-Code](https://github.com/LearningOS/rCore-Tutorial-Code) · [uCore](https://github.com/bszxsf/ucore_os_lab) | MIT 6.S081 (`xv6` RISC-V) · *OSTEP* | 9-chapter RISC-V OS kernel in Rust (traps, Sv39 VM, scheduler, EasyFS, IPC) |
| **2. 5-Stage Compiler** | [minidecaf-tutorial](https://github.com/decaf-lang/minidecaf-tutorial) · [decaf-2019](https://github.com/xumingkuan/decaf-2019) | Cooper & Torczon · Dragon Book · MIT 6.035 | PA1-PA5 OO Compiler (parse -> typecheck -> TAC -> SSA opt -> regalloc -> RISC-V) |
| **3. Arch & Networks** | [thu-cs-lab](https://github.com/thu-cs-lab) (`thinpad_top`, `tanlabs`, `TCP-Lab-Docs`, `HPC-Lab-Docs`) | Hennessy & Patterson · Stanford CS144 · CMU 15-418 | User-space TCP stack + pipelined RISC-V Verilog CPU + SIMD/parallel kernels |
| **4. Perf & Lock-Free C++20** | [PKUanonym/REKCARC-TSC-UHT](https://github.com/PKUanonym/REKCARC-TSC-UHT) · [iiisthu](https://github.com/iiisthu) | Brendan Gregg *Systems Performance* · Anthony Williams | USE/eBPF Flame-Graph bottleneck kill + cache-aligned SPSC ring buffer (0 TSan races) |

---

## IV. Graduation & External Verification

- **External Proof Requirement ([`ledger/external_proofs.json`](../ledger/external_proofs.json)):** CI-passing `rCore` QEMU test suite, `minidecaf` RISC-V execution suite, `CS144` TCP chaos suite, and C++20 SPSC ring buffer (`10^8 msg/s`, `0` TSan races).
- **Advanced Depth Extensions:** [`00_ADVANCED_CHALLENGES_AND_NUANCE_BANK.md`](../00_ADVANCED_CHALLENGES_AND_NUANCE_BANK.md#8-sil-701-os-kernels-compilers-perf--lock-free-c20) (ARM64 ABA Exploit & Epoch-Based Reclamation + Compiler Alias-Analysis UB Audit).
