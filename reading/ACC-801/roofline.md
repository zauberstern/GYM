# Roofline: An Insightful Visual Performance Model for Multicore Architectures: Assignment Sheets

`ACC-801` · Samuel Williams, Andrew Waterman and David Patterson · Communications of the ACM 52(4), April 2009; section numbers as in the authors' technical report UCB/EECS-2008-134 (October 2008), which has a longer title · [course reading page](README.md) · [test forms](roofline.tests.md) · [answer key](roofline.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: The roofline model: operational intensity, the two roofs and the ceilings under them

`ACC-801/roofline/u01` · read: Sections 3, 4, 5 and 7 as numbered in the technical report (The Roofline Model; Adding Ceilings to the Model; Tying the 3Cs to Operational Intensity; Fallacies about Roofline) · 6 hours

**Before reading, attempt these two questions.**

1. A machine has a peak of 2000 GFLOP/s and a memory bandwidth of 100 GB/s. At what operational intensity does its roofline change from the slanted part to the flat part, and what does a kernel to the left of that point need in order to go faster?
2. The loop `y[i] = a * x[i] + y[i]` runs over double-precision arrays far larger than any cache. Count the floating-point operations and the bytes of memory traffic per iteration and give the operational intensity.

**Worked example.** A GPU has a single-precision peak of 10000 GFLOP/s and a measured memory bandwidth of 800 GB/s. A fused normalisation kernel reads each 4-byte element once, writes it once and performs 3 operations per element. It is measured at 240 GFLOP/s. Give its operational intensity, the roofline bound, the share of the bound reached and the memory bandwidth it achieves.

1. Traffic is $4 + 4 = 8$ bytes per element, so intensity is $3/8 = 0.375$ operations per byte.
2. The roofs meet at $10000/800 = 12.5$ operations per byte; 0.375 is to the left, so the memory roof applies.
3. Bound: $800 * 0.375 = 300$ GFLOP/s.
4. Share reached: $240/300 = 80$%.
5. Achieved bandwidth: $240/0.375 = 640$ GB/s, which is the same 80% of 800 GB/s, as it must be.

Answer: Intensity 0.375 operations per byte, bound 300 GFLOP/s, 80% of the bound reached, 640 GB/s achieved. Stated against the arithmetic peak it is 2.4%, which is why the memory figure is the one to publish.

**Now you, with some steps given.** On the same GPU (800 GB/s, peak 10000 GFLOP/s) the baseline does the same normalisation in two passes: the first reads every 4-byte element and accumulates squares (2 operations per element), the second reads every element again, scales it and writes it (1 operation). Give the baseline's operational intensity and bound, and the largest factor by which the fused kernel can beat it in elements per second.

1. The baseline moves $4 + 4 + 4 = 12$ bytes per element for the same 3 operations.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how to build a roofline for one device and how to place a measured kernel on it so that a reader can check the figure.

Sit it: `make sit UNIT=ACC-801/roofline/u01`
