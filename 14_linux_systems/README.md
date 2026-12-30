# LNX-601: Linux Systems & the Hardware Boundary

| Group | Units | Planned hours | Result decided by | Evidence tier |
| :--- | :---: | :---: | :--- | :--- |
| Platform track | `6` | `180h` | The Linux Foundation (remotely proctored exam), a public repository with a benchmark report and a recorded defence | A1R (proctored remotely) |

---

## I. Scope

1. **Why this course exists.** Every layer above runs on Linux. LFCS is a two-hour hands-on exam (pass mark 67%) that shows a person can operate and repair a Linux system from a terminal: storage and LVM, systemd, networking, users. This course adds what the exam does not ask: where latency comes from at the boundary between the operating system and the hardware.
2. **Operating and measuring, not theory.** `SIL-701` teaches how a kernel is built. This course uses a running kernel: it tunes one, loads it, and measures the result with `perf`, `ftrace` and eBPF.
3. **A benchmark that can be wrong.** The project reports throughput and tail latency before and after tuning. The harness must reproduce its own numbers before any of them is published, and the report states the machine, the kernel and every setting.

---

## II. Course materials

| Stage | Material | Purpose |
| :--- | :--- | :--- |
| **1. Readings** | *How Linux Works* (Brian Ward); *Systems Performance* (Brendan Gregg); the Linux kernel documentation; the io_uring and XDP tutorials | Administration first, then performance |
| **2. Lecture notes** | One page per LFCS domain and one per tuning knob, each with the command that shows its effect | A personal runbook |
| **3. Sections** | Timed break-and-fix drills on throwaway virtual machines: a script breaks one thing, the clock runs until the named check passes | Speed for LFCS and for the recorded defence |
| **4. Assignments** | The host and data-plane project in [`PROJECT.md`](PROJECT.md) | The public artifact |
| **5. Exams** | The two simulator sessions included with LFCS | Readiness before booking |

---

## III. Topic progression

| Weeks | Strand | Work |
| :-: | :--- | :--- |
| **1-6** | Administration | Essential commands, users and groups, systemd units and timers, LVM and filesystems, networking with `ip` and `nftables`. One break-and-fix drill a week |
| **7-10** | Provisioning | A host built from one command with Ansible or Talos on QEMU and libvirt: sysctl settings, huge pages, CPU isolation, NUMA pinning, software RAID |
| **11-12** | LFCS | Both simulator sessions, then the exam in the assessment week of quarter 4 |
| **13-17** | Data plane | The ingestion service on io_uring in Rust or C++, and the XDP filter in front of it |
| **18-22** | Measurement | The harness, the untuned baseline, one knob at a time, flame graphs and `ftrace` captures for each step |
| **23-24** | Assessment | The benchmark report published and the recorded defence |

**Hardware.** The whole course runs on virtual machines on one computer. Device passthrough with an IOMMU needs real hardware and is the stretch goal, not the bar.

**Link to other courses.** The tuned host is the base image for the cluster in `SEC-701`, and its harness measures the DBS-701 storage engine's write path as an optional exercise.

---

## IV. Completion and outside assessment

- **Pass bar:** LFCS passed (Linux Foundation pass mark 67%) with a certificate ID anyone can check; plus a public repository that provisions a tuned host from one command, with an ingestion service built on io_uring and an XDP packet filter, and a benchmark report of throughput and p50, p99 and p99.99 latency before and after tuning, backed by flame graphs and kernel traces; plus one recorded defence in which the public beacon picks a fault from the registered list and it is diagnosed and repaired live on a fresh virtual machine.
- **Stretch:** The same benchmark repeated on physical hardware with a network or NVMe device passed through to a guest.
- **Readiness check before the outside assessment:** Both exam simulator sessions for LFCS at 80% or higher before booking, and the benchmark harness reproducing its own numbers within 5% on three runs.
- **Recorded defences needed:** 1 general defence: a fault diagnosed and repaired live on a fresh virtual machine. It is registered before it starts and published whether it passes or fails.
- **Pass mark for the defence:** The picked fault is found and repaired inside the time limit, the named check passes on screen, and the benchmark's p99 returns to within 10% of the published tuned figure. The list the beacon picks from is in [`00_ADVANCED_PROBLEMS.md`](../00_ADVANCED_PROBLEMS.md#lnx-601).
- **The project:** [`PROJECT.md`](PROJECT.md) states what is built, what is measured and what must be published. The code lives in its own public repository, never inside this one.
- **Reading units and tests:** [`reading/LNX-601/`](../reading/LNX-601/README.md). Each core source is split into units with a closed-book test; `make reading` shows which are open.
- **Where the result is recorded:** [`ledger/external_proofs.json`](../ledger/external_proofs.json), with a link anyone can open. Units count as earned only once that link exists. See [`00_REQUIREMENTS.md`](../00_REQUIREMENTS.md).
- **How the track fits together:** [`00_PLATFORM_TRACK.md`](../00_PLATFORM_TRACK.md).
