# SIL-701: Operating Systems & Compilers

| Group | Units | Planned hours | Result decided by | Evidence tier |
| :--- | :---: | :---: | :--- | :--- |
| Advanced elective | `8` | `240h` | Published course autograders and a recorded closed-book exam | B (public artifact with a recorded defence) |

---

## I. Scope, Systems Nuance & Hardware Reality

1. **Eliminating Abstraction Illusions:** High-level engineers guess when tail latency spikes. Building a Rust RISC-V OS kernel (`rCore`), a 5-stage compiler (`minidecaf`), a user-space TCP stack (`CS144`), and an FPGA pipelined CPU grounds every software claim in page tables, TLB shootdowns, MESI cache coherence, and branch prediction.
2. **Weak-Memory Concurrency & Safe Reclamation:** Lock-free code that passes x86-64 TSO can silently corrupt data on weakly ordered ARM64/Apple Silicon. Covers C++20 `memory_order_acquire`/`release`, cache-line alignment (`alignas(64)`) to eliminate false sharing, and Epoch-Based Reclamation / Hazard Pointers against ABA corruption.
3. **Scientific Performance Triage:** Anchored in Brendan Gregg's *Systems Performance* (USE Method, On-CPU vs. Off-CPU Flame Graphs, `perf`/`bpftrace` eBPF tracing) so every latency claim is backed by kernel-level evidence.

---

## II. Course materials

| Stage | Directory / Artifact | Purpose |
| :--- | :--- | :--- |
| **1. Readings** | [`01_readings/digests/00_INDEX.md`](01_readings/digests/00_INDEX.md) | 3 reading guides (*OSTEP*, Brendan Gregg *Systems Performance*, Anthony Williams *C++ Concurrency in Action*) |
| **2. Lectures** | [`02_lectures/`](02_lectures/) | Tsinghua DCST (`rCore`/`minidecaf`/`thu-cs-lab`) and MIT `6.S081` architecture notes |
| **3. Recitations** | [`03_recitations/`](03_recitations/) | Manual Sv39 page-table walks, SSA liveness traces, and C++ memory-order proofs |
| **4. Assignments** | [`04_assignments/OS_AND_COMPILER_LABS.md`](04_assignments/OS_AND_COMPILER_LABS.md) | 6 runnable systems builds (`rCore`, `minidecaf`, `CS144` TCP, C++20 SPSC ring buffer, eBPF flame-graph kill) |
| **5. Exams** | [`05_exams/SYSTEMS_EXAMS.md`](05_exams/SYSTEMS_EXAMS.md) | Closed-book OS/compiler exams, live kernel perf triage, and 45m systems oral defense |

---

## III. Open-Source Labs & Reference Spine

| Module | Tsinghua Public Source | Open-Access Mirror & Canon | Verifiable Capstone |
| :--- | :--- | :--- | :--- |
| **1. Rust OS Kernel** | [rCore-Tutorial-Book-v3](https://github.com/rcore-os/rCore-Tutorial-Book-v3) · [rCore-Code](https://github.com/LearningOS/rCore-Tutorial-Code) · [uCore](https://github.com/bszxsf/ucore_os_lab) | MIT 6.S081 (`xv6` RISC-V) · *OSTEP* | 9-chapter RISC-V OS kernel in Rust (traps, Sv39 VM, scheduler, EasyFS, IPC) |
| **2. 5-Stage Compiler** | [minidecaf-tutorial](https://github.com/decaf-lang/minidecaf-tutorial) · [decaf-2019](https://github.com/xumingkuan/decaf-2019) | Cooper & Torczon · Dragon Book · MIT 6.035 | PA1-PA5 OO Compiler (parse -> typecheck -> TAC -> SSA opt -> regalloc -> RISC-V) |
| **3. Arch & Networks** | [thu-cs-lab](https://github.com/thu-cs-lab) (`thinpad_top`, `tanlabs`, `TCP-Lab-Docs`, `HPC-Lab-Docs`) | Hennessy & Patterson · Stanford CS144 · CMU 15-418 | User-space TCP stack + pipelined RISC-V Verilog CPU + SIMD/parallel kernels |
| **4. Perf & Lock-Free C++20** | [PKUanonym/REKCARC-TSC-UHT](https://github.com/PKUanonym/REKCARC-TSC-UHT) · [iiisthu](https://github.com/iiisthu) | Brendan Gregg *Systems Performance* · Anthony Williams | USE/eBPF Flame-Graph bottleneck kill + cache-aligned SPSC ring buffer (0 TSan races) |

---

## IV. Completion and outside assessment

- **Pass bar:** Public repositories whose CI passes the rCore, minidecaf and CS144 lab test suites, plus one past exam from a public operating systems course, picked by the public beacon from the registered list, sat closed-book in one recorded take and marked at 70% or higher against the published solutions.
- **Stretch:** Lock-free SPSC ring buffer with a clean ThreadSanitizer run and a benchmark write-up.
- **Readiness check before the outside assessment:** 9 kernel labs and 5 compiler stages.
- **Recorded defences needed:** 1 on beacon-picked course material, 1 closed-book exam paper. Each is registered before it starts and published whether it passes or fails.
- **Pass mark for a defence:** The change asked for in the picked lab passes that lab's published test suite on camera.
- **Pass mark for the exam paper:** 70% or higher against the published solutions. The marked script is published with the recording so anyone can re-mark it. The papers the beacon picks from are listed in [`ledger/defence_bank.json`](../ledger/defence_bank.json).
- **Reading units and tests:** [`reading/SIL-701/`](../reading/SIL-701/README.md). Each core source is split into units with a closed-book test; `make reading` shows which are open.
- **Where the result is recorded:** [`ledger/external_proofs.json`](../ledger/external_proofs.json), with a link anyone can open. Units count as earned only once that link exists. See [`00_REQUIREMENTS.md`](../00_REQUIREMENTS.md).
- **Harder problems:** [`00_ADVANCED_PROBLEMS.md`](../00_ADVANCED_PROBLEMS.md#sil-701).
