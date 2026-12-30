# System Design Interview: An Insider's Guide (volume 1): Answer Key

`SYS-601` · [assignment sheets](xu_vol1.md) · [test forms](xu_vol1.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Estimates, rate limits, consistent hashing and the first building blocks

**Opening questions**

1. About 1,200 per second ($10^8 / 86400 \approx 1157$).
2. Going from N to N+1 changes the remainder of nearly every hash, so about N/(N+1) of the keys change server. On a hash ring only the keys between the new server and its predecessor move, about 1/(N+1) of them.

**The steps left to you**

1. Work out how many tokens are added between t = 0 and t = 2 s.
2. Compare that number with the size of the second burst.

Answer: First burst: 20 accepted, 10 rejected. Second burst: 10 tokens have been added, so 10 accepted and 2 rejected.

**Form A**

- **a1.** Writes: $2 \times 10^8 / (30 \times 86400) \approx 77$ per second. Reads: 50 times that, about 3,860 per second. Links after 5 years: $2 \times 10^8 \times 60 = 1.2 \times 10^{10}$; storage $1.2 \times 10^{10} \times 500$ bytes = 6 TB. $62^5 \approx 9.2 \times 10^8$ is too small and $62^6 \approx 5.7 \times 10^{10}$ is enough, so 6 characters.
- **a2.** 5 to A, 20 to B, 44 to B, 50 to C, 85 to A (wraps), 95 to A (wraps). After B is removed only 20 and 44 move, both to C. The other four keys stay where they were.

**Form B**

- **b1.** Messages per day: $8 \times 10^8$. Average: $8 \times 10^8 / 86400 \approx 9260$ per second. Peak: about 37,000 per second. Per day: $8 \times 10^8 \times 200$ bytes = 160 GB. After 3 years: $160 \times 1095 = 175200$ GB, about 175 TB.
- **b2.** 10 to A, 100 to B, 135 to C, 200 to C, 300 to A (wraps), 355 to A (wraps). After D joins at 180 only the key at 135 moves, from C to D. The key at 200 stays on C.

**Explanation: one point for each**

- Requests per second decide whether one machine is enough and how many servers a tier needs.
- The read to write ratio decides whether to add caches and read replicas or to spend the effort on the write path.
- Storage per year decides whether the data fits one node or must be partitioned, and feeds the cost estimate.
- Peak rather than average load sizes the system, so the peak factor must be stated.
- The estimate is rough on purpose: rounded inputs, stated assumptions and the arithmetic shown, so a listener can check it.
