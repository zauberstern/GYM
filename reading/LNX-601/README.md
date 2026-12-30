# LNX-601: Reading and Problem Sets

Generated from [`literature/LNX-601.json`](../../literature/LNX-601.json). Course page: [`14_linux_systems/README.md`](../../14_linux_systems/README.md). How a unit is worked: [`reading/README.md`](../README.md).

The reading prepares the hands-on LFCS exam in Q4 and then supports the tuned-host benchmark and the recorded fault repair in Q5. It is about operating and measuring Linux; operating-system theory is left to SIL-701.

3 core source(s), 8 units, 40 of the course's 180 hours. A sitting is 15 points; 12 passes.

## Sources

| Source | Authors | Kind | Tier | Why it is listed | Reading guide |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [How Linux Works: What Every Superuser Should Know](ward.md) | Brian Ward | book | Core | A compact account of devices, storage, boot, systemd, users and networking, which are the LFCS task domains and the ground the live fault repair is fought on. |  |
| [Systems Performance: Enterprise and the Cloud](gregg_sysperf.md) | Brendan Gregg | book | Core | The standard text on measuring Linux: methodology, CPUs, memory, disks and the tracing tools the benchmark report and the defence depend on. |  |
| [XDP Hands-On Tutorial](xdp_tutorial.md) | xdp-project contributors | course | Core | The lessons build an XDP program from an empty pass-through to a header-parsing filter with maps, which is the packet filter of the ingestion service. |  |
| Linux Foundation Certified System Administrator (LFCS): Domains and Competencies | The Linux Foundation | standard | Reference | The official list of exam domains and their weights; every practice session is ticked off against it. |  |
| The Linux Programming Interface | Michael Kerrisk | book | Reference | The reference for system calls the ingestion service uses directly: sockets, memory mapping, memory locking, scheduling policy and CPU affinity. |  |
| BPF Performance Tools: Linux System and Application Observability | Brendan Gregg | book | Reference | Looked up for ready-made BCC and bpftrace tools when a benchmark run needs a measurement the standard tools do not give. |  |
| The Linux Kernel Documentation (docs.kernel.org) | The Linux kernel developers | standard | Reference | The authority for kernel command-line parameters, sysctl settings, hugetlb pages, IRQ affinity, Ftrace and the BPF verifier. |  |
| Lord of the io_uring | Shuveb Hussain | course | Reference | A free guide with worked examples for submission and completion queues, used while writing the ingestion service's I/O loop. |  |
| Efficient IO with io_uring | Jens Axboe | paper | Reference | The design note by the author of io_uring; read together with the liburing manual pages for the exact semantics of each call. |  |
| What Every Programmer Should Know About Memory | Ulrich Drepper | paper | Reference | Background on CPU caches, TLBs and NUMA for explaining the before and after figures in the benchmark report. |  |
| Learning eBPF | Liz Rice | book | Reference | A short account of the verifier, maps and program types, for when the tutorial's lessons assume more than they explain. |  |
| UNIX and Linux System Administration Handbook | Evi Nemeth, Garth Snyder, Trent R. Hein, Ben Whaley and Dan Mackin | book | Reference | A second opinion on administration tasks in the LFCS domains that Ward treats briefly, such as storage and account management. |  |

## Core sources, unit by unit

### How Linux Works: What Every Superuser Should Know

Brian Ward. No Starch Press, 2021, third edition (17 chapters). To buy or borrow. Unit pointers: checked against the publisher's or author's page. Prepares: the outside exam or platform, the readiness check, the recorded defence.

[Assignment sheets](ward.md) · [test forms](ward.tests.md) · [answer key](ward.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `LNX-601/ward/u01` | [Block devices, LVM, filesystems and persistent mounts](ward.md#u01) | Chapter 3 (Devices) and chapter 4 (Disks and Filesystems), including the sections on LVM, creating and mounting filesystems, `/etc/fstab` and swap | 6 | Q4, week 5 |
| `LNX-601/ward/u02` | [Boot, systemd units, the journal and local users](ward.md#u02) | Chapter 5 (How the Linux Kernel Boots), chapter 6 (How User Space Starts) and chapter 7 (System Configuration: Logging, System Time, Batch Jobs, and Users) | 5 | Q4, week 8 |
| `LNX-601/ward/u03` | [Addresses, routes, listening sockets and reachability](ward.md#u03) | Chapter 9 (Understanding Your Network and Its Configuration) and chapter 10 (Network Applications and Services) | 5 | Q4, week 11 |

### Systems Performance: Enterprise and the Cloud

Brendan Gregg. Addison-Wesley, 2020, second edition (16 chapters). To buy or borrow. Unit pointers: checked against the publisher's or author's page. Prepares: the public artifact, the recorded defence.

[Assignment sheets](gregg_sysperf.md) · [test forms](gregg_sysperf.tests.md) · [answer key](gregg_sysperf.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `LNX-601/gregg_sysperf/u01` | [Methodology, latency percentiles and honest benchmarks](gregg_sysperf.md#u01) | Chapter 2 (Methodologies: the USE method, latency, percentiles and distributions) and chapter 12 (Benchmarking) | 5 | Q5, week 3 |
| `LNX-601/gregg_sysperf/u02` | [CPUs: run queues, NUMA placement, interrupts and isolated cores](gregg_sysperf.md#u02) | Chapter 6 (CPUs: architecture, run queues, NUMA, methodology, observability tools and tuning) | 5 | Q5, week 5 |
| `LNX-601/gregg_sysperf/u03` | [Memory: page faults, TLB reach, huge pages and reclaim](gregg_sysperf.md#u03) | Chapter 7 (Memory: virtual memory, paging, the TLB, page sizes, methodology, observability tools and tuning) | 5 | Q5, week 7 |
| `LNX-601/gregg_sysperf/u04` | [Disks, queue depth, and tracing with perf and Ftrace](gregg_sysperf.md#u04) | Chapter 9 (Disks), with the tool chapters 13 (perf) and 14 (Ftrace) read for the commands used here | 5 | Q5, week 10 |

### XDP Hands-On Tutorial

xdp-project contributors. The `xdp-tutorial` repository of the xdp-project on GitHub, lesson directories as on the main branch in December 2026. Free online: https://github.com/xdp-project/xdp-tutorial. Unit pointers: checked against the publisher's or author's page. Prepares: the public artifact.

[Assignment sheets](xdp_tutorial.md) · [test forms](xdp_tutorial.tests.md) · [answer key](xdp_tutorial.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `LNX-601/xdp_tutorial/u01` | [An XDP packet filter: loading, parsing, maps and verdicts](xdp_tutorial.md#u01) | Lessons `basic01-xdp-pass` to `basic04-pinning-maps` and `packet01-parsing` | 4 | Q5, week 11 |
