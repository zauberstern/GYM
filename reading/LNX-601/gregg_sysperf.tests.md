# Systems Performance: Enterprise and the Cloud: Test Forms

`LNX-601` · [assignment sheets](gregg_sysperf.md) · [answer key](gregg_sysperf.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Methodology, latency percentiles and honest benchmarks

`LNX-601/gregg_sysperf/u01`

**Form A**

- **a1.** A run records 50,000 latencies in buckets by upper bound in microseconds: 50: 21,000; 100: 24,000; 200: 4,300; 400: 600; 800: 80; 1,600: 15; 3,200: 5. By the nearest-rank rule, reporting bucket upper bounds, give p50, p99 and p99.99.
- **a2.** A load generator aims at 1,000 requests per second for 60 s but sends each request only after the previous reply. Every reply takes about 1 ms, except that the server stalls once for 2 s. What p99 does this generator report? If requests had been sent on schedule, one per millisecond, how many would have waited more than 100 ms, and what would the p99 be?

**Form B**

- **b1.** A run records 40,000 latencies in buckets by upper bound in microseconds: 50: 22,000; 100: 12,000; 200: 5,000; 400: 550; 800: 380; 1,600: 62; 3,200: 8. By the nearest-rank rule, reporting bucket upper bounds, give p50, p99 and p99.99.
- **b2.** A load generator aims at 500 requests per second for 120 s but sends each request only after the previous reply. Every reply takes about 0.2 ms, except that the server stalls once for 3 s. What p99 does this generator report? If requests had been sent on schedule, one every 2 ms, how many would have waited more than 100 ms, and what would the p99 be?

**Explain (both forms).** Explain why a benchmark report gives latency percentiles and not only a mean, and what the report must contain before another person can trust and repeat it.

## u02: CPUs: run queues, NUMA placement, interrupts and isolated cores

`LNX-601/gregg_sysperf/u02`

**Form A**

- **a1.** `numactl --hardware` prints `node 0 cpus: 0 1 2 3 4 5 6 7 16 17 18 19 20 21 22 23`, `node 1 cpus: 8 9 10 11 12 13 14 15 24 25 26 27 28 29 30 31` and node distances 10 and 21. `cat /sys/class/net/eth2/device/numa_node` prints 1. Give the `numactl` command that runs `./ingestd` with CPUs and memory on the card's node, the hexadecimal mask of that node's CPUs, and the file that names the hyperthread sibling of CPU 8.
- **a2.** On a 4-CPU host, over 10 s of load the count for IRQ 45 (`eth0-rx-0`) in `/proc/interrupts` rises by 1,820,000 on CPU0 and by 0 on CPUs 1 to 3. `mpstat -P ALL 1` shows CPU0 at 96 `%soft` and the others above 80 `%idle`, and throughput no longer rises with offered load. Diagnose, and give two remedies with their commands.

**Form B**

- **b1.** `numactl --hardware` prints `node 0 cpus: 0 1 2 3 4 5 6 7 8 9 10 11 24 25 26 27 28 29 30 31 32 33 34 35`, `node 1 cpus: 12 13 14 15 16 17 18 19 20 21 22 23 36 37 38 39 40 41 42 43 44 45 46 47` and node distances 10 and 20. `cat /sys/block/nvme0n1/device/numa_node` prints 0. Give the `numactl` command that runs `./storaged` with CPUs and memory on the drive's node, the hexadecimal mask of that node's CPUs, and the command that shows afterwards on which node the process's memory lies.
- **b2.** On an 8-CPU host, IRQ 77 (`eth1-TxRx-0`) and IRQ 78 (`eth1-TxRx-1`) increase only in the CPU2 column of `/proc/interrupts`; `cat /proc/irq/77/smp_affinity` prints `04`. The service thread is pinned to CPU 2 as well, `mpstat` shows CPU2 at 99 `%soft` plus `%usr`, and its p99 has tripled. Diagnose, and give the commands that move IRQ 77 to CPU 4 and IRQ 78 to CPU 5 and keep them there.

**Explain (both forms).** Explain what you change on a host so that one latency-critical thread suffers as little interference as possible, and how you check that each change took effect.

## u03: Memory: page faults, TLB reach, huge pages and reclaim

`LNX-601/gregg_sysperf/u03`

**Form A**

- **a1.** A CPU's second-level data TLB holds 2,048 entries, usable for 4 KiB or 2 MiB pages. A process reads at random across an 8 GiB array. Compute the TLB reach for each page size, the share of the array each reach covers, and the number of 2 MiB pages that back the array.
- **a2.** `free -m` prints total 32000, used 9000, free 600, buff/cache 22400, available 22100. `vmstat 1` shows `si` and `so` at 0. A colleague says the host is out of memory because only 600 MiB is free. Is that right? Name three observations that would show real memory pressure.

**Form B**

- **b1.** A CPU's second-level data TLB holds 1,024 entries, usable for 4 KiB or 2 MiB pages. A process reads at random across a 3 GiB hash table. Compute the TLB reach for each page size, the share of the table each reach covers, and the number of 2 MiB pages that back the table.
- **b2.** A service's p99 rose from 2 ms to 400 ms. `vmstat 1` shows `swpd` 3100000, `free` 51000, `si` 4200, `so` 6900 and `wa` 38; `free -m` shows 180 available. Diagnose, give the command that ranks processes by resident memory, and name two remedies.

**Explain (both forms).** Explain what happens between a process asking the allocator for 1 GiB and that memory being resident, and why huge pages change the cost.

## u04: Disks, queue depth, and tracing with perf and Ftrace

`LNX-601/gregg_sysperf/u04`

**Form A**

- **a1.** Two 960 GB NVMe drives are to form one striped array. Give the `mdadm` command that creates `/dev/md0` from `/dev/nvme1n1` and `/dev/nvme2n1` and the usable capacity. A test of 16 KiB random reads at total I/O depth 64 then reports 96,000 IOPS; compute the mean latency and the throughput in MiB/s.
- **a2.** Give the sequence of writes under `/sys/kernel/tracing` that records, for 5 seconds, the kernel functions called beneath `vfs_read` with the `function_graph` tracer, the file that holds the result, and the writes that put the tracer back to its idle state.

**Form B**

- **b1.** Four 480 GB NVMe drives are to form one RAID 10 array. Give the `mdadm` command that creates `/dev/md0` from `/dev/nvme1n1` to `/dev/nvme4n1` and the usable capacity. A test of 8 KiB random writes at total I/O depth 16 then reports 40,000 IOPS; compute the mean latency and the throughput in MiB/s.
- **b2.** Give the sequence of writes under `/sys/kernel/tracing` that records the `sched_switch` tracepoint for process 4321 only, for 5 seconds, the file that holds the result, and the writes that undo the setup.

**Explain (both forms).** Explain how to read a CPU flame graph and what it cannot show.
