# The Art of Computer Systems Performance Analysis: Techniques for Experimental Design, Measurement, Simulation, and Modeling: Answer Key

`RES-901` · [assignment sheets](jain.md) · [test forms](jain.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Confidence intervals, paired comparisons and sample size

**Opening questions**

1. The observations are paired. Workload-to-workload variation is large and common to both systems; taking the six differences removes it, and one confidence interval for the mean difference is the right test.
2. The standard deviation is itself estimated from the sample, which adds uncertainty; the t quantile with $n-1$ degrees of freedom is larger than the normal one. As $n$ grows the quantile approaches the normal value and the half-width shrinks as $1/\sqrt{n}$.

**The steps left to you**

1. Compute the standard deviation of the differences and the standard error.
2. Form the interval and check whether it contains zero.

Answer: $s = \sqrt{117.33/5} = 4.844$, standard error $4.844/\sqrt{6} = 1.978$, half-width $2.015 \times 1.978 = 3.99$. Interval (1.35, 9.32) ms. It excludes zero, so the second configuration is faster at 90% confidence.

**Form A**

- **a1.** (a) Mean 51.2, $s = \sqrt{7.22/5} = 1.202$, standard error 0.491, $t_{0.975;5} = 2.571$, half-width 1.26. Interval (49.94, 52.46) s. (b) $n = (100 \times 1.960 \times 1.202 / (1 \times 51.2))^2 = 21.2$, so 22 runs.
- **a2.** Paired differences A minus B: 6, 3, 3, -1, 9, 6. Mean 4.33, $s = \sqrt{59.33/5} = 3.445$, standard error 1.406, $t_{0.95;5} = 2.015$, half-width 2.83. Interval (1.50, 7.17) ms. Zero is outside, so they differ: B is faster.

**Form B**

- **b1.** (a) Mean 8.51, $s = \sqrt{0.1036/6} = 0.1314$, standard error 0.0497, $t_{0.975;6} = 2.447$, half-width 0.122. Interval (8.388, 8.632) s. (b) $n = (100 \times 1.960 \times 0.1314 / (0.5 \times 8.51))^2 = 36.6$, so 37 runs.
- **b2.** Paired differences A minus B: -2, 2, -2, 1, -3, 2, -1. Mean $-0.43$, $s = \sqrt{25.71/6} = 2.070$, standard error 0.782, $t_{0.975;6} = 2.447$, half-width 1.91. Interval $(-2.34, 1.49)$. Zero is inside, so the data do not show a difference at 95% confidence.

**Explanation: one point for each**

- A mean from a few runs is an estimate; report it with a confidence interval of half-width $t \cdot s/\sqrt{n}$.
- Use the t quantile with $n-1$ degrees of freedom because the standard deviation is estimated from the same small sample.
- When both systems see the same workloads, take paired differences and build one interval for the mean difference.
- If that interval contains zero the systems are not shown to differ at that confidence; if not, the sign gives the faster one.
- The runs needed for a relative precision of $r$ percent are about $(100 z s / (r \bar{x}))^2$, so halving the interval takes four times the runs.

## u02: Factorial designs with two levels: effects, variation and replication

**Opening questions**

1. An interaction means the effect of one factor depends on the level of the other. One-at-a-time designs never run the combination with both factors changed, so that dependence is not observed.
2. With one observation per combination there is no estimate of experimental error, so effects cannot be compared against noise. Replication gives the error sum of squares needed for confidence intervals.

**The steps left to you**

1. Compute the error sum of squares from the deviations within each cell, then $s_e$.
2. Compute the standard deviation of an effect, $s_e/\sqrt{2^2 \cdot 3}$, and the half-width; test each effect.

Answer: $SSE = 8+14+8+18 = 48$, $s_e = \sqrt{48/8} = 2.449$, $s_q = 2.449/\sqrt{12} = 0.707$, half-width $2.306 \times 0.707 = 1.63$. A ($4 \pm 1.63$) and B ($2 \pm 1.63$) are significant; AB ($-1 \pm 1.63$) includes zero and is not.

**Form A**

- **a1.** $q_0 = 40$, $q_A = 10$, $q_B = 5$, $q_C = 20$, $q_{AB} = 5$, $q_{AC} = 2$, $q_{BC} = 3$, $q_{ABC} = 1$. $SST = 8(100+25+400+25+4+9+1) = 4512$. C explains $3200/4512 = 70.9\%$ and A explains $800/4512 = 17.7\%$.
- **a2.** Cell means 15, 48, 24, 77. $q_0 = 41$, $q_A = 21.5$, $q_B = 9.5$, $q_{AB} = 5$. $SSE = 18+18+42+24 = 102$ with 8 degrees of freedom, $s_e = \sqrt{102/8} = 3.571$, $s_q = 3.571/\sqrt{12} = 1.031$, $t_{0.95;8} = 1.860$, half-width 1.92. The interaction is $5 \pm 1.92$, which excludes zero, so it is significant, as are A and B.

**Form B**

- **b1.** $q_0 = 66$, $q_A = -14$, $q_B = -20$, $q_C = -4$, $q_{AB} = -2$, $q_{AC} = -4$, $q_{BC} = 0$, $q_{ABC} = -2$. $SST = 8(196+400+16+4+16+0+4) = 5088$. B explains $3200/5088 = 62.9\%$ and A explains $1568/5088 = 30.8\%$.
- **b2.** Cell means 31, 40, 22, 33. $q_0 = 31.5$, $q_A = 5$, $q_B = -4$, $q_{AB} = 0.5$. $SSE = 18+18+18+18 = 72$ with 8 degrees of freedom, $s_e = \sqrt{72/8} = 3$, $s_q = 3/\sqrt{12} = 0.866$, $t_{0.95;8} = 1.860$, half-width 1.61. The interaction is $0.5 \pm 1.61$, which includes zero, so it is not significant; A and B are.

**Explanation: one point for each**

- Each factor is set to two levels and every combination is run, so $k$ factors need $2^k$ configurations.
- Effects are computed with the sign table: each effect is the signed sum of the responses divided by $2^k$.
- The design exposes interactions, which one-at-a-time experiments cannot see.
- The share of variation explained by each effect shows which factors matter and which can be fixed in later experiments.
- Replication gives an estimate of experimental error, and with it a confidence interval for each effect, so real effects can be told from noise.
