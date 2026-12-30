# Roofline: An Insightful Visual Performance Model for Multicore Architectures: Answer Key

`ACC-801` · [assignment sheets](roofline.md) · [test forms](roofline.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: The roofline model: operational intensity, the two roofs and the ceilings under them

**Opening questions**

1. At $2000/100 = 20$ operations per byte. To the left the kernel is limited by memory, so it needs less memory traffic per operation (or more bandwidth), not more arithmetic units.
2. 2 operations (one multiply, one add). Traffic: read `x[i]` 8 bytes, read `y[i]` 8 bytes, write `y[i]` 8 bytes, 24 bytes. Intensity $2/24 = 0.083$ operations per byte.

**The steps left to you**

1. Divide operations by bytes and multiply by the bandwidth.
2. Elements per second at the bound is bandwidth divided by bytes per element; compare 12 bytes with 8.

Answer: Intensity $3/12 = 0.25$ operations per byte, bound 200 GFLOP/s. Elements per second are at most $800/12 = 66.7$ billion against $800/8 = 100$ billion, so fusion can gain at most a factor of 1.5.

**Form A**

- **a1.** Intensity $9/12 = 0.75$ operations per byte. Roofs meet at $6000/480 = 12.5$. Bound $480 * 0.75 = 360$ GFLOP/s. Share $306/360 = 85$%. Achieved bandwidth $306/0.75 = 408$ GB/s.
- **a2.** The bound is $1000 * 0.5 = 500$ GFLOP/s, so 700 is above the roof and the numbers cannot all be right. Any two of: the data fitted in cache, so the real memory traffic was lower than counted; operations or bytes per element were miscounted; the bandwidth figure was measured differently or is too low; the timer stopped before the asynchronous kernel had finished, or set-up was left out of the time.

**Form B**

- **b1.** Intensity $4/16 = 0.25$ operations per byte. Roofs meet at $9000/600 = 15$. Bound $600 * 0.25 = 150$ GFLOP/s. Share $120/150 = 80$%. Achieved bandwidth $120/0.25 = 480$ GB/s.
- **b2.** The bound is $400 * 2 = 800$ GFLOP/s, so 700 is consistent and is 87.5% of the roof (350 GB/s achieved). The prediction cannot hold: at this intensity no change that keeps the same memory traffic can gain more than $800/700 = 1.14$ times. Only fewer bytes per operation would move the bound.

**Explanation: one point for each**

- The flat roof is the peak arithmetic throughput and the slanted roof is memory bandwidth times operational intensity; the bound is the smaller of the two.
- Both roofs should be measured on the device with stated benchmarks, since a datasheet bandwidth is rarely what a kernel can reach.
- Operational intensity is operations per byte of traffic to and from main memory for the kernel as written, counted from the code and confirmed with counters where possible.
- The kernel is a point at its intensity and its measured throughput; the figure to state is the share of the roof above it, and for a kernel left of the meeting point that is a share of memory bandwidth.
- Ceilings below the roofs (for example no vectorisation, poor coalescing or low occupancy) name the optimisation that is missing, and the working set must be larger than the caches or the point is not on this chart at all.
