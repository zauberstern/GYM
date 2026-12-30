# Systems Performance: Enterprise and the Cloud: Answer Key

`LNX-601` · [assignment sheets](gregg_sysperf.md) · [test forms](gregg_sysperf.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Methodology, latency percentiles and honest benchmarks

**Opening questions**

1. Mean $(985 + 3000)/1000 = 3.985$ ms. The p99 is the 990th value in sorted order, which is 200 ms. $1 - 0.985^{100} \approx 0.78$, so about 78%.
2. Utilisation, saturation and errors. Utilisation: `mpstat -P ALL 1`. Saturation: the `r` column of `vmstat 1` compared with the CPU count, or run-queue latency. Errors: machine-check and other hardware messages in `dmesg` or the journal.

**The steps left to you**

1. Compute the three ranks for 20,000 samples.
2. Find the bucket that holds each rank.
3. Express each change as a ratio.

Answer: Ranks 10,000, 19,800 and 19,998. p50 at most 100, p99 at most 400, p99.99 at most 1,600 microseconds. Both tail figures are halved.

**Form A**

- **a1.** Cumulative: 21,000; 45,000; 49,300; 49,900; 49,980; 49,995; 50,000. Ranks 25,000, 49,500 and 49,995. p50 at most 100, p99 at most 400, p99.99 at most 1,600 microseconds.
- **a2.** The closed-loop generator records one sample of 2 s among about 58,000 of 1 ms, so it reports a p99 of about 1 ms. On schedule, 2,000 requests fall in the stall and wait 2,000 ms down to 1 ms; 1,900 of them wait more than 100 ms (3.2% of 60,000). The slowest 1% is 600 requests, and the 600th slowest waited about 1.4 s, so the true p99 is about 1.4 s. This error is coordinated omission.

**Form B**

- **b1.** Cumulative: 22,000; 34,000; 39,000; 39,550; 39,930; 39,992; 40,000. Ranks 20,000, 39,600 and 39,996. p50 at most 50, p99 at most 800, p99.99 at most 3,200 microseconds.
- **b2.** The closed-loop generator records one sample of 3 s among about 58,500 fast ones, so it reports a p99 of about 0.2 ms. On schedule, 1,500 requests fall in the stall and wait 3,000 ms down to 2 ms in steps of 2 ms; 1,450 of them wait more than 100 ms (2.4% of 60,000). The slowest 1% is 600 requests, and the 600th slowest waited about 1.8 s, so the true p99 is about 1.8 s. This error is coordinated omission.

**Explanation: one point for each**

- Latency distributions are skewed and often have several modes, so the mean describes no real request and hides the tail.
- A percentile states what share of requests was slower than the figure; a user who sends many requests meets the tail often.
- A high percentile needs many samples: p99.99 of 10,000 requests rests on one or two values.
- Latency must be measured from the intended send time at a fixed rate; a generator that waits for each reply under-reports every stall.
- The report states hardware, kernel version, tunables, load settings, warm-up and run length, shows several runs, and says what was observed on the host during the run to confirm what limited it.

## u02: CPUs: run queues, NUMA placement, interrupts and isolated cores

**Opening questions**

1. `r` counts runnable tasks, both those running and those waiting for a CPU. With 8 running, about 16 wait, two for every one on a CPU: the CPUs are saturated.
2. `isolcpus` removes them from the scheduler's load balancing, so only explicitly pinned tasks run there. `nohz_full` stops the periodic scheduler tick while a single task is runnable on the CPU. `rcu_nocbs` moves RCU callback processing to kernel threads that can run on other CPUs.

**The steps left to you**

1. Write the mask.
2. Use the CPU-list form of `taskset`.
3. Combine the three boot parameters from the reading.
4. Recall that the scheduler does not balance tasks across isolated CPUs.

Answer: Mask ff00. `taskset -c 8-15 ./ingestd`. Boot with `isolcpus=8-15 nohz_full=8-15 rcu_nocbs=8-15` and confirm with `cat /sys/devices/system/cpu/isolated`. Because isolated CPUs are not load balanced, threads allowed on all eight stay on one of them; each thread must be pinned to its own CPU.

**Form A**

- **a1.** `numactl --cpunodebind=1 --membind=1 ./ingestd`. CPUs 8 to 15 are ff00 and CPUs 24 to 31 are ff000000, so the mask is ff00ff00. `/sys/devices/system/cpu/cpu8/topology/thread_siblings_list` names the sibling (with this numbering it prints `8,24`).
- **a2.** All receive work, 182,000 interrupts per second and the softirq processing behind them, lands on CPU0, which is saturated while three CPUs idle. Remedy 1, if the card has more queues: `ethtool -L eth0 combined 4` and give each queue's IRQ its own CPU through `smp_affinity`. Remedy 2, software steering: `echo e > /sys/class/net/eth0/queues/rx-0/rps_cpus` spreads protocol processing over CPUs 1 to 3 (mask e is binary 1110).

**Form B**

- **b1.** `numactl --cpunodebind=0 --membind=0 ./storaged`. CPUs 0 to 11 are fff and CPUs 24 to 35 are fff000000, so the mask is fff000fff. `numastat -p PID` (or `numastat -p storaged`) lists the process's memory per node; node 1 must be at or near zero.
- **b2.** Mask 04 is CPU 2: both queue interrupts and their softirq work share the one CPU the service thread is pinned to, so the thread is pre-empted by interrupt work. `echo 10 > /proc/irq/77/smp_affinity` and `echo 20 > /proc/irq/78/smp_affinity`, then `systemctl stop irqbalance` (or exclude the IRQs) so that the masks are not rewritten. Verify that the CPU2 column stops rising in `/proc/interrupts`.

**Explanation: one point for each**

- Pin the thread to one dedicated core with `taskset` or `sched_setaffinity`; check with `taskset -p PID` and the processor column of `ps`.
- Isolate that core at boot with `isolcpus`, `nohz_full` and `rcu_nocbs`; check `/proc/cmdline` and `/sys/devices/system/cpu/isolated`.
- Move device interrupts to other cores through `smp_affinity` and stop `irqbalance`; the core's column in `/proc/interrupts` must stay flat.
- Keep the thread, its memory and its device on one NUMA node; check with `numastat -p PID` and the device's `numa_node` file.
- Leave the hyperthread sibling idle and fix the frequency governor; confirm with involuntary context switches in `/proc/PID/status` and with the measured tail latency.

## u03: Memory: page faults, TLB reach, huge pages and reclaim

**Opening questions**

1. 1,536 times 4 KiB is 6 MiB. 1,536 times 2 MiB is 3,072 MiB, which is 3 GiB: 512 times more.
2. A minor fault is served from memory: a zeroed frame, a page already in the page cache or a copy-on-write copy. A major fault must read the page from storage (a file or swap), so the thread blocks for the length of an I/O.

**The steps left to you**

1. Write the fragment for 24 pages and make 1 GiB the default huge page size.
2. Find the per-node count under `/sys/devices/system/node`.
3. Divide 24 GiB by each page size.

Answer: `default_hugepagesz=1G hugepagesz=1G hugepages=24`. `/sys/devices/system/node/node0/hugepages/hugepages-1048576kB/nr_hugepages` must read 12. The pool needs 24 entries with 1 GiB pages and 12,288 with 2 MiB pages.

**Form A**

- **a1.** 4 KiB: 2,048 times 4 KiB is 8 MiB, about 0.1% of 8 GiB. 2 MiB: 2,048 times 2 MiB is 4 GiB, 50%. The array needs 4,096 pages of 2 MiB.
- **a2.** No. Most memory is page cache that can be reclaimed; `available` estimates 22.1 GiB usable without swapping, and nothing is being swapped. Real pressure shows as non-zero `si` and `so`, rising `some` and `full` figures in `/proc/pressure/memory`, page scanning and major faults in `sar -B`, `kswapd` using CPU, or OOM-killer lines in `dmesg`.

**Form B**

- **b1.** 4 KiB: 1,024 times 4 KiB is 4 MiB, about 0.13% of 3 GiB. 2 MiB: 1,024 times 2 MiB is 2 GiB, about 67%. The table needs 1,536 pages of 2 MiB.
- **b2.** The host is short of memory and is thrashing: about 4 MiB per second is read back from swap and 7 MiB per second written out, so threads block on major faults and `wa` is high. `ps -eo pid,rss,comm --sort=-rss | head` ranks processes. Remedies: remove or cap the process that grew (for a unit, `MemoryMax=`), add memory, or lock the latency-critical process in memory with `mlockall` and lower `vm.swappiness`.

**Explanation: one point for each**

- The allocator calls `mmap`; the kernel records a virtual memory area and returns at once without assigning physical memory.
- The first touch of each page raises a minor fault: the kernel takes a zeroed frame, by default from the NUMA node of the CPU that touched it, and writes the page-table entry.
- With 4 KiB pages 1 GiB costs 262,144 faults; with 2 MiB pages it costs 512.
- The TLB caches translations and a miss costs a walk of up to four table levels; a 2 MiB page covers 512 times more per entry and its walk is one level shorter.
- Transparent huge pages do this without reservation but compaction can stall a thread; explicit huge pages are reserved in advance, and a latency-critical service pre-faults and locks its memory at start.

## u04: Disks, queue depth, and tracing with perf and Ftrace

**Opening questions**

1. Not necessarily. `%util` is the share of time with at least one request in flight; a device that serves many requests at once reaches 100% long before its limit. 40,000 per second times 0.0002 s gives 8 in flight, which matches `aqu-sz`. Saturation would show as `r_await` rising with load while `r/s` stops rising.
2. `perf record -F 99 -a -g -- sleep 30`, then `perf script`. The text is folded with `stackcollapse-perf.pl` and drawn with `flamegraph.pl`.

**The steps left to you**

1. Compute 128 divided by 200,000 per second.
2. Convert 200,000 times 4 KiB to MiB/s.
3. Form the two ratios against depth 32.

Answer: 640 microseconds and 781.25 MiB/s. Throughput rose by 25% while latency rose 3.2 times: the device is past its knee, and the extra depth is mostly waiting. A service with a latency target stays near depth 32 or lower.

**Form A**

- **a1.** `mdadm --create /dev/md0 --level=0 --raid-devices=2 /dev/nvme1n1 /dev/nvme2n1`; 1,920 GB usable, with no redundancy. Latency is 64 divided by 96,000 per second, about 667 microseconds. Throughput is 96,000 times 16 KiB, 1,536,000 KiB/s, which is 1,500 MiB/s.
- **a2.** `echo vfs_read > set_graph_function`, `echo function_graph > current_tracer`, `echo 1 > tracing_on`, `sleep 5`, `echo 0 > tracing_on`. Read the file `trace`. Reset with `echo nop > current_tracer` and `echo > set_graph_function`.

**Form B**

- **b1.** `mdadm --create /dev/md0 --level=10 --raid-devices=4 /dev/nvme1n1 /dev/nvme2n1 /dev/nvme3n1 /dev/nvme4n1`; 960 GB usable, since every block is stored twice. Latency is 16 divided by 40,000 per second, 400 microseconds. Throughput is 40,000 times 8 KiB, 320,000 KiB/s, which is 312.5 MiB/s.
- **b2.** `echo 4321 > set_event_pid`, `echo 1 > events/sched/sched_switch/enable`, `echo 1 > tracing_on`, `sleep 5`, `echo 0 > events/sched/sched_switch/enable`. Read the file `trace`; each line shows the task switched out, its state and the task switched in. Undo with `echo > set_event_pid`.

**Explanation: one point for each**

- Each box is a function in a sampled stack; the vertical axis is stack depth, with the function that was on the CPU at the top of each tower.
- A box's width is the share of samples that contain that frame, so it is proportional to CPU time spent in the function and everything it calls.
- The horizontal axis is sorted by name to merge equal stacks; it is not time.
- Wide boxes at the top edge are where the CPU is spent directly; the frames beneath them say who asked for it.
- It shows only time on a CPU. Time spent blocked on I/O, locks or sleep needs off-CPU analysis from scheduler events, and stacks are only complete when frame pointers or other unwind data exist.
