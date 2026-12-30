# Congestion Control for Large-Scale RDMA Deployments: Test Forms

`ACC-801` · [assignment sheets](dcqcn.md) · [answer key](dcqcn.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: RDMA over Ethernet: ECN marking, priority flow control and DCQCN

`ACC-801/dcqcn/u01`

**Form A**

- **a1.** An egress queue marks ECN with a lower threshold of 100 KB, an upper threshold of 400 KB and a maximum probability of 0.2: no marking below the lower threshold, a linear rise to the maximum at the upper threshold, and every packet marked above it. Give the marking probability at depths of 80, 250, 400 and 450 KB, and the expected number of marked packets in 100 microseconds at 250 KB when 1500-byte packets arrive at 25 Gbit/s.
- **a2.** Use headroom = line rate times (two one-way cable delays plus the sender's response time) plus two maximum-size frames. A link runs at 40 Gbit/s over 300 m of cable at 5 ns per metre, the maximum frame is 9000 bytes and the sender reacts within 2000 ns. Give the headroom per port and priority, and the total reserved on a switch with 32 such ports and 2 lossless priorities.

**Form B**

- **b1.** An egress queue marks ECN with a lower threshold of 50 KB, an upper threshold of 150 KB and a maximum probability of 0.05: no marking below the lower threshold, a linear rise to the maximum at the upper threshold, and every packet marked above it. Give the marking probability at depths of 50, 90, 140 and 160 KB, and the expected number of marked packets in 50 microseconds at 90 KB when 1000-byte packets arrive at 40 Gbit/s.
- **b2.** Use headroom = line rate times (two one-way cable delays plus the sender's response time) plus two maximum-size frames. A link runs at 25 Gbit/s over 10 m of cable at 5 ns per metre, the maximum frame is 4200 bytes and the sender reacts within 1000 ns. Give the headroom per port and priority, and the total reserved on a switch with 48 such ports and 1 lossless priority.

**Explain (both forms).** Explain how DCQCN keeps a RoCEv2 network from depending on priority flow control, naming what the switch, the receiver and the sender each do.

## u02: Reading and producing an evaluation: percentiles, tails and timelines

`ACC-801/dcqcn/u02`

**Form A**

- **a1.** A run records 1000 request latencies in buckets: 0 to 5 ms, 400; 5 to 10 ms, 300; 10 to 25 ms, 200; 25 to 100 ms, 80; 100 to 1000 ms, 20. Estimate the 50th, 90th and 99th percentiles by linear interpolation inside a bucket, and say which of the three is poorly determined and why.
- **a2.** A server runs a batch of $B$ requests that arrive together: prefill takes 20 ms plus 10 ms per request, each request's first token appears when prefill ends, and every later decode step takes 20 ms plus 1 ms per request and yields one token for every request. Each request generates 100 tokens. For $B = 1$ and $B = 8$ give the time to first token, the inter-token latency and the throughput in tokens per second from arrival to last token.

**Form B**

- **b1.** A run records 1000 request latencies in buckets: 0 to 20 ms, 550; 20 to 40 ms, 250; 40 to 80 ms, 150; 80 to 200 ms, 40; 200 to 2000 ms, 10. Estimate the 50th, 90th and 99th percentiles by linear interpolation inside a bucket, and say what can honestly be stated about the 99.9th percentile.
- **b2.** A server runs a batch of $B$ requests that arrive together: prefill takes 40 ms plus 5 ms per request, each request's first token appears when prefill ends, and every later decode step takes 15 ms plus 2 ms per request and yields one token for every request. Each request generates 200 tokens. For $B = 2$ and $B = 16$ give the time to first token, the inter-token latency and the throughput in tokens per second from arrival to last token.

**Explain (both forms).** Explain what a published latency figure must state before a reader can rebuild it from the raw telemetry.
