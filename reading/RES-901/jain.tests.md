# The Art of Computer Systems Performance Analysis: Techniques for Experimental Design, Measurement, Simulation, and Modeling: Test Forms

`RES-901` · [assignment sheets](jain.md) · [answer key](jain.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Confidence intervals, paired comparisons and sample size

`RES-901/jain/u01`

**Form A**

- **a1.** Six runs of a build take 52.1, 49.8, 51.4, 50.6, 53.0 and 50.3 seconds. (a) Give the 95% confidence interval for the mean and the t value used. (b) Using the normal quantile 1.960 and these estimates, how many runs are needed for the mean to be known within $\pm 1\%$ at 95% confidence?
- **a2.** Systems A and B run the same six workloads. Response times in ms, A: 105, 98, 121, 87, 134, 110. B: 99, 95, 118, 88, 125, 104. Do the systems differ at 90% confidence? State the t value used.

**Form B**

- **b1.** Seven runs of a query take 8.42, 8.61, 8.35, 8.50, 8.72, 8.40 and 8.57 seconds. (a) Give the 95% confidence interval for the mean and the t value used. (b) Using the normal quantile 1.960 and these estimates, how many runs are needed for the mean to be known within $\pm 0.5\%$ at 95% confidence?
- **b2.** Systems A and B run the same seven workloads. Throughput in requests per second, A: 64, 71, 58, 80, 67, 75, 62. B: 66, 69, 60, 79, 70, 73, 63. Do the systems differ at 95% confidence? State the t value used.

**Explain (both forms).** Explain how you decide from measurements whether one system is faster than another, and how many runs you need.

## u02: Factorial designs with two levels: effects, variation and replication

`RES-901/jain/u02`

**Form A**

- **a1.** A $2^3$ design measures response time for factors A, B and C. Responses in the order $(A,B,C)$ = $(-,-,-)$, $(+,-,-)$, $(-,+,-)$, $(+,+,-)$, $(-,-,+)$, $(+,-,+)$, $(-,+,+)$, $(+,+,+)$: 14, 22, 10, 34, 46, 58, 50, 86. Compute $q_0$ and all seven effects, and the share of variation explained by the two largest.
- **a2.** A $2^2$ design is run with 3 replications. Observations for $(A,B)$ = $(-,-)$: 15, 18, 12; $(+,-)$: 45, 48, 51; $(-,+)$: 25, 28, 19; $(+,+)$: 75, 75, 81. Compute the effects, the error sum of squares, and the 90% confidence half-width for an effect with the t value used. Is the interaction significant?

**Form B**

- **b1.** A $2^3$ design measures latency for factors A, B and C. Responses in the order $(A,B,C)$ = $(-,-,-)$, $(+,-,-)$, $(-,+,-)$, $(+,+,-)$, $(-,-,+)$, $(+,-,+)$, $(-,+,+)$, $(+,+,+)$: 100, 80, 60, 40, 96, 68, 64, 20. Compute $q_0$ and all seven effects, and the share of variation explained by the two largest.
- **b2.** A $2^2$ design is run with 3 replications. Observations for $(A,B)$ = $(-,-)$: 28, 31, 34; $(+,-)$: 40, 43, 37; $(-,+)$: 22, 25, 19; $(+,+)$: 30, 36, 33. Compute the effects, the error sum of squares, and the 90% confidence half-width for an effect with the t value used. Is the interaction significant?

**Explain (both forms).** Explain why you would plan your evaluation as a two-level factorial design with replications, and what it gives you that one-at-a-time runs do not.
