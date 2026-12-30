# The Art of Computer Systems Performance Analysis: Techniques for Experimental Design, Measurement, Simulation, and Modeling: Assignment Sheets

`RES-901` · Raj Jain · Wiley, 1991, first edition · [course reading page](README.md) · [test forms](jain.tests.md) · [answer key](jain.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Confidence intervals, paired comparisons and sample size

`RES-901/jain/u01` · read: Chapter 12 (summarizing measured data) and chapter 13 (comparing systems using sample data), including the section on determining sample size · 11 hours

The edition's own exercises: Exercises at the end of chapter 13 on confidence intervals and on comparing two systems

**Before reading, attempt these two questions.**

1. Two systems are each run on the same six workloads. Why is it wrong to compare them with two separate confidence intervals for their means?
2. With few runs, why is the t distribution used for the confidence interval of a mean, and what happens to the interval as the number of runs grows?

**Worked example.** Systems A and B run the same five workloads. Run times in seconds, A: 30.1, 45.3, 28.7, 51.0, 39.4. B: 28.6, 44.1, 27.9, 48.2, 38.0. Is B faster than A at 95% confidence?

1. The observations are paired, so take differences A minus B: 1.5, 1.2, 0.8, 2.8, 1.4.
2. Mean difference $\bar{d} = 7.7/5 = 1.54$. Sum of squared deviations 2.272, so $s = \sqrt{2.272/4} = 0.754$.
3. Standard error $s/\sqrt{5} = 0.337$. The quantile is $t_{0.975;4} = 2.776$, so the half-width is $2.776 \times 0.337 = 0.936$.
4. Interval: $1.54 \pm 0.936 = (0.60, 2.48)$. It does not include zero.

Answer: Yes. The 95% confidence interval for the mean difference is (0.60, 2.48) seconds with $t_{0.975;4} = 2.776$; it excludes zero, so B is faster.

**Now you, with some steps given.** Two configurations run the same six queries. Times in ms, first: 210, 180, 250, 195, 225, 240. Second: 204, 183, 241, 190, 221, 229. Do they differ at 90% confidence?

1. Differences first minus second: 6, -3, 9, 5, 4, 11, with mean $32/6 = 5.33$.
2. For a 90% interval with 6 pairs the quantile is $t_{0.95;5} = 2.015$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how you decide from measurements whether one system is faster than another, and how many runs you need.

Sit it: `make sit UNIT=RES-901/jain/u01`

<a id="u02"></a>

## u02: Factorial designs with two levels: effects, variation and replication

`RES-901/jain/u02` · read: Chapter 16 (introduction to experimental design), chapter 17 (two-level full factorial designs) and chapter 18 (two-level factorial designs with replications) · 11 hours

The edition's own exercises: Exercises at the end of chapters 17 and 18

**Before reading, attempt these two questions.**

1. Why does changing one factor at a time fail to show an interaction between two factors?
2. In a two-level design without replication, why can you not say whether an effect is statistically significant?

**Worked example.** A $2^2$ design measures throughput for cache size A (low, high) and thread count B (low, high). Results for $(A,B)$ = $(-,-)$, $(+,-)$, $(-,+)$, $(+,+)$ are 20, 36, 28, 60. Compute the mean, the effects of A, B and AB in the model $y = q_0 + q_A x_A + q_B x_B + q_{AB} x_A x_B$, and the share of variation each explains.

1. $q_0 = (20+36+28+60)/4 = 36$.
2. $q_A = (-20+36-28+60)/4 = 12$ and $q_B = (-20-36+28+60)/4 = 8$.
3. $q_{AB} = (20-36-28+60)/4 = 4$.
4. Total variation: $SST = 4(12^2 + 8^2 + 4^2) = 896$. Shares: A $576/896 = 64.3\%$, B $256/896 = 28.6\%$, AB $64/896 = 7.1\%$.

Answer: $q_0 = 36$, $q_A = 12$, $q_B = 8$, $q_{AB} = 4$. A explains 64.3% of the variation, B 28.6% and the interaction 7.1%.

**Now you, with some steps given.** A $2^2$ design is run with 3 replications. Observations for $(A,B)$ = $(-,-)$: 10, 12, 14; $(+,-)$: 20, 21, 25; $(-,+)$: 16, 18, 20; $(+,+)$: 21, 24, 27. Compute the effects and decide which are significant at 95% confidence.

1. Cell means are 12, 22, 18, 24, so $q_0 = 19$, $q_A = 4$, $q_B = 2$, $q_{AB} = -1$.
2. The error has $2^2(3-1) = 8$ degrees of freedom and $t_{0.975;8} = 2.306$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why you would plan your evaluation as a two-level factorial design with replications, and what it gives you that one-at-a-time runs do not.

Sit it: `make sit UNIT=RES-901/jain/u02`
