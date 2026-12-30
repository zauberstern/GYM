# Systems Performance: Enterprise and the Cloud: Assignment Sheets

`LNX-601` · Brendan Gregg · Addison-Wesley, 2020, second edition (16 chapters) · [course reading page](README.md) · [test forms](gregg_sysperf.tests.md) · [answer key](gregg_sysperf.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Methodology, latency percentiles and honest benchmarks

`LNX-601/gregg_sysperf/u01` · read: Chapter 2 (Methodologies: the USE method, latency, percentiles and distributions) and chapter 12 (Benchmarking) · 5 hours

**Before reading, attempt these two questions.**

1. Of 1,000 requests, 985 take 1 ms and 15 take 200 ms. Give the mean, the p99 by the nearest-rank rule, and the chance that a user who sends 100 independent requests meets at least one slow one.
2. State the three questions the USE method asks of every resource, and give one Linux command that answers each for the CPUs.

**Worked example.** A run records 10,000 request latencies in buckets by upper bound in microseconds: 100: 6,200; 200: 2,900; 400: 700; 800: 150; 1,600: 40; 3,200: 9; 6,400: 1. Using the nearest-rank rule and reporting the bucket's upper bound, give p50, p99 and p99.99, and say how far the p99.99 can be trusted.

1. Cumulative counts: 6,200; 9,100; 9,800; 9,950; 9,990; 9,999; 10,000.
2. p50 is rank 5,000, inside the first bucket: at most 100 microseconds.
3. p99 is rank 9,900, which falls in the fourth bucket (ranks 9,801 to 9,950): at most 800 microseconds.
4. p99.99 is rank 9,999, which falls in the sixth bucket (ranks 9,991 to 9,999): at most 3,200 microseconds.
5. Only one sample lies above rank 9,999, so one more or one fewer outlier moves the p99.99 by a whole bucket. It needs a run at least ten times longer before it means much.

Answer: p50 at most 100, p99 at most 800, p99.99 at most 3,200 microseconds; the p99.99 rests on a single sample.

**Now you, with some steps given.** After tuning, a run of 20,000 requests gives, by upper bound in microseconds: 100: 15,000; 200: 4,400; 400: 560; 800: 36; 1,600: 3; 3,200: 1. Give p50, p99 and p99.99 by the same rule and state the change in p99 and p99.99 against the untuned run (800 and 3,200).

1. Cumulative counts: 15,000; 19,400; 19,960; 19,996; 19,999; 20,000.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why a benchmark report gives latency percentiles and not only a mean, and what the report must contain before another person can trust and repeat it.

Sit it: `make sit UNIT=LNX-601/gregg_sysperf/u01`

<a id="u02"></a>

## u02: CPUs: run queues, NUMA placement, interrupts and isolated cores

`LNX-601/gregg_sysperf/u02` · read: Chapter 6 (CPUs: architecture, run queues, NUMA, methodology, observability tools and tuning) · 5 hours

**Before reading, attempt these two questions.**

1. `vmstat 1` on a host with 8 CPUs shows `r` at 24 with `us` plus `sy` at 100 and `id` at 0. What does `r` count, and how many tasks are waiting?
2. What does each of the kernel parameters `isolcpus=`, `nohz_full=` and `rcu_nocbs=` take away from the CPUs it names?

**Worked example.** A host has 16 CPUs numbered 0 to 15. A network card has four receive queues with IRQs 120 to 123. CPUs 4 to 7 are to take these interrupts, one queue each. Give the hexadecimal value to write to each `/proc/irq/N/smp_affinity`, the mask that covers CPUs 4 to 7 together, and one thing that would undo the setting.

1. Bit n of the mask stands for CPU n, and the file takes hexadecimal without a prefix.
2. CPU 4 is bit 4, value 16, hexadecimal 10. CPUs 5, 6 and 7 are 20, 40 and 80.
3. So `echo 10 > /proc/irq/120/smp_affinity`, then 20 to IRQ 121, 40 to IRQ 122 and 80 to IRQ 123.
4. All four bits together: 10 + 20 + 40 + 80 = f0.
5. The `irqbalance` service rewrites affinities periodically, so stop it or exclude these IRQs. Check with `cat /proc/irq/120/smp_affinity_list`, which must print 4.

Answer: Masks 10, 20, 40, 80; combined f0. `irqbalance` would overwrite them unless stopped or configured to leave them.

**Now you, with some steps given.** On the same host CPUs 8 to 15 are reserved for the application. Give the hexadecimal mask for CPUs 8 to 15, the `taskset` command that starts `./ingestd` on them, the kernel command-line fragment that isolates them, and one consequence of isolation for a process with several threads.

1. Bits 8 to 15 are the second byte of the mask.

4 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain what you change on a host so that one latency-critical thread suffers as little interference as possible, and how you check that each change took effect.

Sit it: `make sit UNIT=LNX-601/gregg_sysperf/u02`

<a id="u03"></a>

## u03: Memory: page faults, TLB reach, huge pages and reclaim

`LNX-601/gregg_sysperf/u03` · read: Chapter 7 (Memory: virtual memory, paging, the TLB, page sizes, methodology, observability tools and tuning) · 5 hours

**Before reading, attempt these two questions.**

1. A second-level TLB has 1,536 entries. How much memory can it map with 4 KiB pages, and how much with 2 MiB pages?
2. What separates a minor page fault from a major one, and which of the two can add milliseconds to a request?

**Worked example.** A service needs a 12 GiB heap backed by explicit 2 MiB huge pages, plus 256 MiB of headroom. Compute `vm.nr_hugepages`, give the commands that set it now and at boot, and say how to confirm that the kernel really reserved the pages.

1. 12 GiB is 12,288 MiB, so 6,144 pages of 2 MiB.
2. 256 MiB is another 128 pages: 6,272 in total, 12,544 MiB.
3. `sysctl -w vm.nr_hugepages=6272` reserves them now.
4. A file such as `/etc/sysctl.d/90-hugepages.conf` with the line `vm.nr_hugepages = 6272` repeats it at boot.
5. `grep Huge /proc/meminfo` must show `HugePages_Total: 6272` and `Hugepagesize: 2048 kB`. On a fragmented system the kernel may reserve fewer than asked, with no error; then reserve on the kernel command line with `hugepages=6272`.
6. The reserved memory is taken from general use at once, whether or not the service is running.

Answer: 6,272 pages (12,544 MiB). `sysctl -w vm.nr_hugepages=6272`, the same line in `/etc/sysctl.d`, and `HugePages_Total` in `/proc/meminfo` equal to 6272.

**Now you, with some steps given.** A two-node host with 64 GiB of memory must give a 24 GiB buffer pool 1 GiB huge pages, half on each node. Give the kernel command-line fragment, the file that shows node 0's share, and the number of TLB entries needed to map the pool with 1 GiB pages and with 2 MiB pages.

1. 1 GiB pages are reserved at boot with `hugepagesz=1G` followed by `hugepages=N`.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain what happens between a process asking the allocator for 1 GiB and that memory being resident, and why huge pages change the cost.

Sit it: `make sit UNIT=LNX-601/gregg_sysperf/u03`

<a id="u04"></a>

## u04: Disks, queue depth, and tracing with perf and Ftrace

`LNX-601/gregg_sysperf/u04` · read: Chapter 9 (Disks), with the tool chapters 13 (perf) and 14 (Ftrace) read for the commands used here · 5 hours

**Before reading, attempt these two questions.**

1. `iostat -x 1` shows an NVMe device with `r/s` 40000, `r_await` 0.20, `aqu-sz` 8.0 and `%util` 100. Is the device saturated? Say what `%util` measures and check `aqu-sz` against the other two figures.
2. Which two `perf` commands sample the stacks of all CPUs at 99 Hz for 30 seconds and then print the samples as text for a flame graph?

**Worked example.** A `fio` job does 4 KiB random reads with one thread at I/O depth 32 and reports 160,000 IOPS. Compute the mean latency and the throughput in MiB/s. The same device alone, at depth 1, answers in 80 microseconds; compute IOPS at depth 1 and say what depth 32 bought and cost.

1. With a full queue, requests in flight equal throughput times mean latency (Little's law).
2. Latency is 32 divided by 160,000 per second: 200 microseconds.
3. Throughput is 160,000 times 4 KiB, 640,000 KiB/s, which is 625 MiB/s.
4. At depth 1 the rate is 1 divided by 80 microseconds: 12,500 IOPS.
5. Depth 32 gave 12.8 times the throughput while each request took 2.5 times as long.

Answer: 200 microseconds and 625 MiB/s at depth 32; 12,500 IOPS at depth 1; 12.8 times the throughput for 2.5 times the latency.

**Now you, with some steps given.** The same job at I/O depth 128 reports 200,000 IOPS. Compute the mean latency and the throughput in MiB/s, compare both with depth 32 (160,000 IOPS, 200 microseconds), and say which depth suits a service with a latency target.

1. Mean latency is depth divided by IOPS.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how to read a CPU flame graph and what it cannot show.

Sit it: `make sit UNIT=LNX-601/gregg_sysperf/u04`
