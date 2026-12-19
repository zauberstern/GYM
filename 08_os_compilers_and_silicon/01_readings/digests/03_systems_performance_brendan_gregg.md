# Transformative Digest: Systems Performance (Brendan Gregg)

- **Canonical Work:** *Systems Performance: Enterprise and the Cloud (2nd Ed.)*: Brendan Gregg
- **Track / Course:** `SIL-701 / SYS-601`
- **Curricular Role:** Scientific performance engineering: USE Method, Flame Graphs, eBPF & kernel-to-CPU profiling
- **Format & Scope:** `PDF` · `2161 pages` (raw file locally gitignored; never tracked)
- **Public Distribution Notice:** 100% original transformative synthesis & trade-off analysis: zero verbatim excerpts, exercises, or publisher copy.

---

## I. Problem Space (What Breaks Without This)

1. Most engineers debug production latency by guessing ('maybe add a cache?' or 'bump the instance size'), wasting weeks and millions in cloud spend while missing the actual CPU stall, lock contention, or disk queue saturation.

---

## II. Solution Space (Core Mental Models, Mechanisms & Invariants)

1. **Methodical Bottleneck Isolation:** Apply the **USE Method** (Utilization, Saturation, Errors) across every hardware/kernel resource, **Flame Graphs** (on-CPU & off-CPU) to visualize stack latency visually, and **eBPF (`bpftrace` / `perf`)** for zero-overhead live production kernel tracing.

---

## III. End-to-End Trade-Off Matrix (Pros, Cons, Failure Modes & Alternatives)

| Dimension / Mechanism | Pros (Where It Shines) | Cons & Blind Spots (Where It Fails) | Alternatives / Complements |
| :--- | :--- | :--- | :--- |
| **eBPF / `perf` Sampling Profiling vs. App-Level APM Agents** | Kernel-level visibility down to syscalls, page faults, TCP retransmits, and CPU IPC with <1–2% overhead. | Requires Linux kernel literacy, symbols/frame-pointers (`-fno-omit-frame-pointer`), and elevated capabilities in containers. | Use OpenTelemetry for distributed request correlation + `perf`/eBPF Flame Graphs for deep single-node bottleneck kills. |

---

## IV. Non-Verbatim Thematic Mastery Map

*(Pretest-First: Before starting each unit, write 2 falsifiable questions it must answer. Check off only after closed-book Feynman recall.)*

- [ ] **Unit 01 , ** Performance Methodologies: USE Method, RED Method & Workload Characterization
- [ ] **Unit 02 , ** Observability Tooling: `perf`, Flame Graphs (On-CPU & Off-CPU) & eBPF (`bpftrace`)
- [ ] **Unit 03 , ** CPU Architecture: IPC, Cache Misses, Branch Mispredictions & Scheduler Run-Queue Latency
- [ ] **Unit 04 , ** Memory Subsystem: Page Cache, Swapping, NUMA & Allocator Fragmentation
- [ ] **Unit 05 , ** File Systems, Disk/NVMe Queue Depth & Network Stack (TCP/Socket Buffers)

---

## V. Adversarial Oral Defense & FSRS Active-Recall Cards

<!-- Q: Explain Brendan Gregg's USE Method and what each letter measures. -->
<!-- A: For every resource (CPU, memory, disk, NIC, locks), inspect **U**tilization (% time busy or capacity used), **S**aturation (extra queued work waiting to be serviced), and **E**rrors (error event count). It systematically uncovers ~80% of server bottlenecks in minutes. -->

<!-- Q: What does an Off-CPU Flame Graph reveal that a standard On-CPU Flame Graph completely hides? -->
<!-- A: On-CPU Flame Graphs only sample threads actively executing instructions; Off-CPU Flame Graphs trace threads blocked waiting on mutexes, disk I/O, or network sockets, exposing lock contention and I/O stalls. -->

---

## VI. Personal Feynman Synthesis & Field Notes
*(Add your own closed-book invariants, production benchmarks, or extra `<!-- Q: ... --><!-- A: ... -->` cards below, then run `make sync`.)*
