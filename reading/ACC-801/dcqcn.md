# Congestion Control for Large-Scale RDMA Deployments: Assignment Sheets

`ACC-801` · Yibo Zhu, Haggai Eran, Daniel Firestone, Chuanxiong Guo, Marina Lipshteyn, Yehonatan Liron, Jitendra Padhye, Shachar Raindel, Mohamad Haj Yahia and Ming Zhang · ACM SIGCOMM 2015, pages 523 to 536 · [course reading page](README.md) · [test forms](dcqcn.tests.md) · [answer key](dcqcn.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: RDMA over Ethernet: ECN marking, priority flow control and DCQCN

`ACC-801/dcqcn/u01` · read: The sections that state why priority flow control alone is not enough, the DCQCN algorithm (congestion point, notification point, reaction point) and the buffer settings; read sections 5 and 6 of RFC 3168 first for the ECN field · 4 hours

**Before reading, attempt these two questions.**

1. The two-bit ECN field of an IP packet reads `10` when it leaves the sender and `11` when it arrives. What happened on the path, and what must the receiving end do about it?
2. Priority flow control makes an Ethernet hop lossless. Name two harms it causes when it is the only answer to congestion.

**Worked example.** A switch marks ECN on an egress queue with a lower threshold of 40 KB, an upper threshold of 200 KB and a maximum probability of 0.1: no marking below the lower threshold, a linear rise to the maximum at the upper threshold, and every packet marked above it. Give the marking probability at queue depths of 30, 120, 200 and 250 KB, and the expected number of marked packets per millisecond at 120 KB when 1000-byte packets arrive at 10 Gbit/s.

1. 30 KB is below the lower threshold: probability 0.
2. At 120 KB: $(120 - 40)/(200 - 40) * 0.1 = 0.05$.
3. At 200 KB the probability is the maximum, 0.1; at 250 KB it is 1.
4. 10 Gbit/s is 1.25 million bytes per millisecond, or 1250 packets; $1250 * 0.05 = 62.5$ are marked.

Answer: 0, 0.05, 0.1 and 1; about 62.5 marked packets per millisecond at 120 KB.

**Now you, with some steps given.** A switch port sends a pause frame when its buffer for a priority crosses a threshold. Use headroom = line rate times (two one-way cable delays plus the sender's response time) plus two maximum-size frames. The link runs at 100 Gbit/s over 100 m of cable at 5 ns per metre, the maximum frame is 1500 bytes and the sender reacts within 600 ns. How many bytes of headroom must be reserved above the threshold?

1. 100 Gbit/s is 12.5 bytes per nanosecond, and the one-way cable delay is $100 * 5 = 500$ ns.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how DCQCN keeps a RoCEv2 network from depending on priority flow control, naming what the switch, the receiver and the sender each do.

Sit it: `make sit UNIT=ACC-801/dcqcn/u01`

<a id="u02"></a>

## u02: Reading and producing an evaluation: percentiles, tails and timelines

`ACC-801/dcqcn/u02` · read: The evaluation sections (the microbenchmarks and the benchmark traffic), read for how medians and tail percentiles are reported and what is held fixed between runs · 4 hours

**Before reading, attempt these two questions.**

1. A latency histogram holds 1000 samples: 990 are at or below 40 ms and 10 lie somewhere between 40 ms and 900 ms. What can be said about the median and the 99th percentile, and what cannot be said about the mean and the 99.9th percentile?
2. Why is the average of sixty per-second 99th percentiles not the 99th percentile of the minute?

**Worked example.** A run records 1000 request latencies in buckets: 0 to 10 ms, 620; 10 to 20 ms, 250; 20 to 50 ms, 90; 50 to 100 ms, 30; 100 to 500 ms, 10. Estimate the 50th, 95th, 99th and 99.9th percentiles by linear interpolation inside a bucket, and say which estimate is least trustworthy.

1. Cumulative counts at the bucket edges are 620, 870, 960, 990 and 1000.
2. The 500th sample is in the first bucket: $500/620 * 10 = 8.1$ ms.
3. The 950th is in the 20 to 50 ms bucket: $20 + (950 - 870)/90 * 30 = 46.7$ ms.
4. The 990th is exactly at the upper edge of the 50 to 100 ms bucket: 100 ms.
5. The 999th is in the last bucket: $100 + (999 - 990)/10 * 400 = 460$ ms, from 10 samples spread over a bucket 400 ms wide.

Answer: About 8.1 ms, 46.7 ms, 100 ms and 460 ms. The 99.9th percentile is the weak one: all that the data supports is that it lies between 100 and 500 ms.

**Now you, with some steps given.** A server collects requests for a 40 ms window that opens at time 0, then runs one prefill for the batch that takes 30 ms plus 5 ms per request, emits every request's first token when prefill ends, and afterwards emits one token per request every 20 ms. Four requests arrive at 0, 10, 25 and 38 ms and each generates 50 tokens. Give each request's time to first token, the mean, and the throughput in tokens per second from time 0 to the last token.

1. The window closes at 40 ms and prefill takes $30 + 4 * 5 = 50$ ms, so the first tokens appear at 90 ms.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain what a published latency figure must state before a reader can rebuild it from the raw telemetry.

Sit it: `make sit UNIT=ACC-801/dcqcn/u02`
