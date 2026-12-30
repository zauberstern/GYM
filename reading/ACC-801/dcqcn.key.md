# Congestion Control for Large-Scale RDMA Deployments: Answer Key

`ACC-801` · [assignment sheets](dcqcn.md) · [test forms](dcqcn.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: RDMA over Ethernet: ECN marking, priority flow control and DCQCN

**Opening questions**

1. The sender marked the packet ECN-capable, ECT(0), and a congested switch changed it to Congestion Experienced where it might otherwise have dropped it. The receiver must report this to the sender: in TCP by setting ECE on its acknowledgements until it sees CWR, in RoCEv2 with DCQCN by sending a congestion notification packet.
2. Any two of: a pause stops a whole priority class on a port, so flows that are not congested are blocked behind those that are; pauses spread upstream hop by hop; flows are treated unfairly depending on which port they enter by; pause storms or cyclic buffer dependencies can stall a fabric.

**The steps left to you**

1. Add the two cable delays and the response time.
2. Multiply by the line rate.
3. Add two frames of 1500 bytes: one the switch may be sending when it wants to pause, one the sender has already started.

Answer: $(1000 + 600) * 12.5 = 20000$ bytes, plus 3000 bytes, gives 23000 bytes per port and priority.

**Form A**

- **a1.** 80 KB: 0. 250 KB: $(250 - 100)/300 * 0.2 = 0.1$. 400 KB: 0.2. 450 KB: 1. At 25 Gbit/s, 100 microseconds carry 312500 bytes or 208.3 packets, of which about 20.8 are marked.
- **a2.** 40 Gbit/s is 5 bytes per nanosecond; the cable delay is 1500 ns. $(3000 + 2000) * 5 = 25000$ bytes, plus $2 * 9000 = 18000$, gives 43000 bytes. For $32 * 2 = 64$ queues that is 2752000 bytes, about 2.75 MB.

**Form B**

- **b1.** 50 KB: 0. 90 KB: $(90 - 50)/100 * 0.05 = 0.02$. 140 KB: 0.045. 160 KB: 1. At 40 Gbit/s, 50 microseconds carry 250000 bytes or 250 packets, of which 5 are marked.
- **b2.** 25 Gbit/s is 3.125 bytes per nanosecond; the cable delay is 50 ns. $(100 + 1000) * 3.125 = 3437.5$ bytes, plus $2 * 4200 = 8400$, gives 11837.5 bytes. For 48 queues that is 568200 bytes, about 0.57 MB. The two frames, not the cable, dominate on a short link.

**Explanation: one point for each**

- The switch marks packets Congestion Experienced with a probability that rises with egress queue depth between two thresholds.
- The receiving adapter, on seeing a marked packet of a flow, sends a congestion notification packet back to the sender, at most one per flow per short interval.
- The sender cuts that flow's rate multiplicatively by an amount that tracks how often notifications arrive, and raises it again in stages when they stop.
- The ECN thresholds must be reached before the pause threshold, so that senders slow down per flow before a pause blocks a whole priority class.
- Priority flow control stays on as the last resort that guarantees no loss, and its headroom must cover what arrives while a pause takes effect.

## u02: Reading and producing an evaluation: percentiles, tails and timelines

**Opening questions**

1. The median and the 99th percentile (the 990th sample) are at most 40 ms. The 99.9th percentile is only known to lie between 40 and 900 ms, and the ten tail samples can add anything from 0.4 to 9 ms to the mean, so neither is determined by this histogram.
2. A percentile is a rank in one population, and ranks do not average. Seconds with few requests count as much as busy ones, and a burst of slow requests inside one second moves only one of the sixty values. The raw samples or the histograms must be merged first.

**The steps left to you**

1. Subtract each arrival time from 90 ms and average.
2. The other 49 tokens of each request take 49 steps of 20 ms.
3. Divide 200 tokens by the total time.

Answer: Times to first token: 90, 80, 65 and 52 ms, mean 71.75 ms. The last token appears at $90 + 980 = 1070$ ms, so throughput is $200/1.07 = 187$ tokens per second.

**Form A**

- **a1.** Cumulative counts: 400, 700, 900, 980, 1000. Median: $5 + (500 - 400)/300 * 5 = 6.7$ ms. 90th: the 900th sample is at the edge of the 10 to 25 ms bucket, 25 ms. 99th: $100 + (990 - 980)/20 * 900 = 550$ ms by interpolation, but it rests on 20 samples in a bucket 900 ms wide, so only 100 to 1000 ms is supported.
- **a2.** $B = 1$: first token at 30 ms, 21 ms between tokens, total $30 + 99 * 21 = 2109$ ms, 47.4 tokens per second. $B = 8$: first token at 100 ms, 28 ms between tokens, total $100 + 99 * 28 = 2872$ ms, $800/2.872 = 278.6$ tokens per second. Throughput rises 5.9 times while time to first token rises 3.3 times.

**Form B**

- **b1.** Cumulative counts: 550, 800, 950, 990, 1000. Median: $500/550 * 20 = 18.2$ ms. 90th: $40 + (900 - 800)/150 * 40 = 66.7$ ms. 99th: the 990th sample is at the edge of the 80 to 200 ms bucket, 200 ms. The 99.9th percentile is the 999th sample, among 10 samples in a bucket 1800 ms wide: only that it lies between 200 and 2000 ms.
- **b2.** $B = 2$: first token at 50 ms, 19 ms between tokens, total $50 + 199 * 19 = 3831$ ms, $400/3.831 = 104.4$ tokens per second. $B = 16$: first token at 120 ms, 47 ms between tokens, total $120 + 199 * 47 = 9473$ ms, $3200/9.473 = 337.8$ tokens per second. Throughput rises 3.2 times while time to first token rises 2.4 times.

**Explanation: one point for each**

- The load: arrival pattern and rate or the number of concurrent clients, the request mix, and whether new requests were sent on schedule or only after earlier ones returned.
- Where each timestamp was taken, on which clock, and what the interval covers (for time to first token: from arrival, including queueing, to the first token).
- How percentiles were computed: from raw samples or from histograms with stated bucket edges, merged over the run and never averaged across intervals.
- The run length, the warm-up that was dropped and the sample count, which must be large enough for the tail quoted.
- What was held fixed and recorded: hardware, software versions, the commit, the configuration, and how failed or timed-out requests were counted.
