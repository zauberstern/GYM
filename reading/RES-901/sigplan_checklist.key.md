# SIGPLAN Empirical Evaluation Checklist: Answer Key

`RES-901` · [assignment sheets](sigplan_checklist.md) · [test forms](sigplan_checklist.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Reviewing a proposal and a paper against the checklist

**Opening questions**

1. Because an evaluation can only be judged against a claim. Without explicit claims of stated scope a reader cannot tell whether the experiments chosen support them or what was left out.
2. Run times vary from run to run. Without several trials and a measure of spread, a difference between two single numbers may be noise.

**The steps left to you**

1. Name the category for the chart.
2. Compute the visible ratio of bar heights above the axis start and the true ratio.

Answer: Relevant metrics, experimental design, and presentation of results (truncated axis). Visible heights are $92-90 = 2$ and $98-90 = 8$, a factor of 4. The true ratio is $98/92 = 1.065$, a difference of 6.5%.

**Form A**

- **a1.** Any three of these, each with reason and repair. Clearly stated claims: faster is unscoped; state the workloads, the metric and the limits. Principled benchmark choice: one write-only uniform workload is not representative; use a standard suite such as mixes with reads and skewed keys, or justify the choice. Adequate data analysis: 3 runs and best-of hide variation; use enough runs for a confidence interval and report mean or median with spread. Suitable comparison: the systems compared and their tuning are not named; name a state-of-the-art baseline and tune each with equal effort. Relevant metrics: throughput alone; add latency percentiles and space.
- **a2.** Visible heights are $44-40 = 4$ and $52-40 = 12$, so the second looks 3 times as tall. The true ratio is $52/44 = 1.18$. Category: presentation of results. Repairs: start the axis at zero; or keep the truncated axis only with a clear axis break and the numbers printed on the bars; adding error bars is expected in either case.

**Form B**

- **b1.** Any three of these, each with reason and repair. Principled benchmark choice: 5 projects picked after seeing results on 40 is selection; fix the set before running, or report all 40. Relevant metrics: warnings printed is a proxy; measure confirmed true bugs and the false positive rate. Suitable comparison: numbers copied from an old paper, on other versions and machines, are not a fair baseline; run the current version of the competing tool on the same projects. Clearly stated claims: more bugs is unscoped; state which bug classes and which kinds of project. Experimental design: say how warnings are judged to be real bugs, so the judging can be repeated.
- **b2.** Visible heights are $920-900 = 20$ and $1000-900 = 100$, so the second looks 5 times as tall. The true ratio is $1000/920 = 1.087$. Category: presentation of results. Six significant figures claim a precision the measurements do not have; the digits reported should match the spread of the runs, for example 1.09 with its confidence interval.

**Explanation: one point for each**

- Write each claim down with its scope and limits first, since every other category is judged against the claims.
- Check that the planned baseline is the best available one and that both systems get equal tuning effort.
- Check that the benchmarks are a standard or justified set fixed in advance, and that the metrics measure the claimed effect directly and include its costs.
- Plan the number of trials and the statistics (spread, confidence intervals, a suitable summary for ratios) before running anything.
- Record the platform and the settings so the experiment can be repeated, and plan figures with honest axes and precision; keep the filled-in checklist with the proposal.
