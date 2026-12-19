<img src="../assets/sigils/accademia_linceorum.jpg" align="right" width="92" alt="Collegium Yao" />

# 🔌 Track 8 (`SIL-701` — P3 Yao/DCST Frontier): OS Kernels, Compilers, Networks & Silicon

> **Philosophical Grounding (*Aristotle's Hylomorphism & Plato's Cave Inverted*):** Matter (silicon gates & Verilog) receives Form (ISA, Rust OS kernel, 5-stage Compiler IR, hardware TCP/IP router). Building from FPGA gates to an OS kernel to a compiler destroys every abstraction illusion: *there is no magic — only electrons, clock edges, and invariants*.
> **Priority Lock:** `P3 — Season III+ / Grand Yao Fellowship`. Do **not** pull focus from Season I–II P0 sprints (`SYS/ALG`, `AWS`, `Deutsch`, `DBMS v0.1`).

---

## Tsinghua DCST & Open-Source Mirror Spine

| Module | Tsinghua Public Repo / Portal | Open-Access Mirror & Canon | Capstone Build (External Repo) |
| :--- | :--- | :--- | :--- |
| **1. Rust OS Kernel** | [rCore-Tutorial-Book-v3](https://github.com/rcore-os/rCore-Tutorial-Book-v3) · [rCore-Tutorial-Code](https://github.com/LearningOS/rCore-Tutorial-Code) · [uCore](https://github.com/bszxsf/ucore_os_lab) | MIT 6.S081 (`xv6` on RISC-V) · *OSTEP* | 9-chapter RISC-V OS kernel in Rust (traps, Sv39 virtual memory, preemptive scheduler, EasyFS, IPC) |
| **2. 5-Stage Compiler** | [minidecaf-tutorial](https://github.com/decaf-lang/minidecaf-tutorial) · [decaf-2019](https://github.com/xumingkuan/decaf-2019) | Cooper & Torczon · Dragon Book · MIT 6.035 | PA1–PA5 OO Compiler (LL/LR parsing → type checking → TAC → SSA/DCE opt → graph-coloring regalloc → RISC-V) |
| **3. FPGA CPU & Arch** | [thu-cs-lab](https://github.com/thu-cs-lab) (`thinpad_top`, `supervisor-rv`, `Digital-Design-Docs`) | Hennessy & Patterson · MIT 6.004 | Pipelined RISC-V CPU in Verilog/SystemVerilog with hazard forwarding & branch prediction |
| **4. Networks & HPC** | [thu-cs-lab](https://github.com/thu-cs-lab) (`Router-Lab-Docs`, `tanlabs`, `TCP-Lab-Docs`, `HPC-Lab-Docs`) | Stanford CS144 (TCP) · CMU 15-418 / CS149 | User-space TCP stack + FPGA hardware router + SIMD/CUDA parallel kernel |
| **5. Kernel Perf & Lock-Free C++20** | [`01_readings/digests/00_COMPENDIUM_INDEX.md`](01_readings/digests/00_COMPENDIUM_INDEX.md) (**3/3 — 100%**) | *OSTEP* · Brendan Gregg *Systems Performance* · Anthony Williams *C++ Concurrency in Action* | USE Method + On/Off-CPU Flame Graph eBPF audit + cache-aligned SPSC lock-free ring buffer (TSan clean) |

## Master Archives
- [PKUanonym/REKCARC-TSC-UHT](https://github.com/PKUanonym/REKCARC-TSC-UHT) — Complete Tsinghua DCST archive, exams & bibliography.
- [iiisthu on GitHub](https://github.com/iiisthu) — IIIS labs (`OS2021_Fall`, `gpupool`, `llm_course_public`).

## Go / No-Go Gate (*The Silicon Foundry — Collegium Silicii*)
Boot your own Rust RISC-V kernel on QEMU passing all 9 `rCore` lab suites, compile a non-trivial program through your own 5-stage `minidecaf` compiler to RISC-V assembly, **AND** pass a Brendan Gregg USE/Flame-Graph bottleneck kill + lock-free C++20 SPSC ring buffer audit under ThreadSanitizer.
