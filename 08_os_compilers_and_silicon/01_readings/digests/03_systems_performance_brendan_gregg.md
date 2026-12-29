# Reading Guide: Systems Performance (Brendan Gregg)

- **Work:** *Systems Performance: Enterprise and the Cloud (2nd Ed.)*: Brendan Gregg
- **Track / Course:** `SIL-701 / SYS-601`
- **Why it is on the list:** Scientific performance engineering: USE Method, Flame Graphs, eBPF & kernel-to-CPU profiling
- **Format & Scope:** `PDF` · `2161 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Most engineers debug production latency by guessing ('maybe add a cache?' or 'bump the instance size'), wasting weeks and millions in cloud spend while missing the actual CPU stall, lock contention, or disk queue saturation.

---

## 2. Main ideas

1. **Methodical Bottleneck Isolation:** Apply the **USE Method** (Utilization, Saturation, Errors) across every hardware/kernel resource, **Flame Graphs** (on-CPU & off-CPU) to visualize stack latency visually, and **eBPF (`bpftrace` / `perf`)** for zero-overhead live production kernel tracing.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **eBPF / `perf` Sampling Profiling vs. App-Level APM Agents** | Kernel-level visibility down to syscalls, page faults, TCP retransmits, and CPU IPC with <1–2% overhead. | Requires Linux kernel literacy, symbols/frame-pointers (`-fno-omit-frame-pointer`), and elevated capabilities in containers. | Use OpenTelemetry for distributed request correlation + `perf`/eBPF Flame Graphs for deep single-node bottleneck kills. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Performance Methodologies: USE Method, RED Method & Workload Characterization
- [ ] **02.** Observability Tooling: `perf`, Flame Graphs (On-CPU & Off-CPU) & eBPF (`bpftrace`)
- [ ] **03.** CPU Architecture: IPC, Cache Misses, Branch Mispredictions & Scheduler Run-Queue Latency
- [ ] **04.** Memory Subsystem: Page Cache, Swapping, NUMA & Allocator Fragmentation
- [ ] **05.** File Systems, Disk/NVMe Queue Depth & Network Stack (TCP/Socket Buffers)

---

## 5. Recall questions

<!-- Q: Explain Brendan Gregg's USE Method and what each letter measures. -->
<!-- A: For every resource (CPU, memory, disk, NIC, locks), inspect **U**tilization (% time busy or capacity used), **S**aturation (extra queued work waiting to be serviced), and **E**rrors (error event count). It systematically uncovers ~80% of server bottlenecks in minutes. -->

<!-- Q: What does an Off-CPU Flame Graph reveal that a standard On-CPU Flame Graph completely hides? -->
<!-- A: On-CPU Flame Graphs only sample threads actively executing instructions; Off-CPU Flame Graphs trace threads blocked waiting on mutexes, disk I/O, or network sockets, exposing lock contention and I/O stalls. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
