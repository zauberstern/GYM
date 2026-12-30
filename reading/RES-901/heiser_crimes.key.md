# Systems Benchmarking Crimes: Answer Key

`RES-901` · [assignment sheets](heiser_crimes.md) · [test forms](heiser_crimes.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Benchmarking faults, overhead arithmetic and means of ratios

**Opening questions**

1. If the processor was not fully loaded in both runs, the server may hide extra work by using more processor time. Overhead must be compared as processing cost per unit of work, such as processor time per request.
2. The arithmetic mean of ratios depends on which system is used as the reference and is dominated by large ratios. The geometric mean gives the same ranking whichever system is the reference.

**The steps left to you**

1. Compute the relative growth of the overhead itself.
2. Compute the slowdown of the extended system against the baseline hypervisor, taking native cost as 100.

Answer: Fault: downplaying overheads by confusing percentage points with percent. The overhead grows by a factor $13/6 = 2.17$, an increase of 117%. Against the baseline hypervisor the extended system costs $113/106 = 1.066$, that is 6.6% more.

**Form A**

- **a1.** Fault: selective benchmarking, in the form of benchmark sub-setting without strong justification. Reason: the programs left out may be the ones that expose weaknesses, and a figure for a subset is not the suite's score and cannot be compared with published scores. Repair: run all 12, or name the five, explain each omission, state that the comparison is incomplete, and report per-program results without calling the mean a suite score.
- **a2.** Speedups: 4.0, 0.5, 1.5. Arithmetic mean 2.00. Geometric mean $(4.0 \times 0.5 \times 1.5)^{1/3} = 3^{1/3} = 1.44$. Total time 148 s against 162 s, a ratio of $148/162 = 0.91$: run once each, the set is 9.5% slower on the new system. Report the geometric mean, 1.44, for the normalised scores; the arithmetic mean is not consistent (taking the new system as reference gives a mean of 0.97 for the baseline, not $1/2.00$). The total shows the summary depends on weighting, so the three individual results must be reported as well.

**Form B**

- **b1.** Fault: improper handling of results, in the form of pretending a micro-benchmark represents overall performance. Reason: applications spend only part of their time in the allocator and use many object sizes and lifetimes, so a gain on one isolated operation says little about whole-program speed, and effects such as fragmentation and cache behaviour are not exercised. Repair: keep the micro-benchmark to explain where the gain comes from, and support the performance claim with full applications or a standard suite, including cases where the allocator may be slower.
- **b2.** Speedups: 3.0, 0.667, 1.5. Arithmetic mean 1.72. Geometric mean $(3.0 \times 0.667 \times 1.5)^{1/3} = 3^{1/3} = 1.44$. Total time 131 s against 152 s, a ratio of $131/152 = 0.86$: run once each, the set is 16.0% slower on the new system. Report the geometric mean, 1.44, for the normalised scores; the arithmetic mean is not consistent (taking the new system as reference gives a mean of 0.83 for the baseline, not $1/1.72 = 0.58$). The total shows the summary depends on weighting, so the three individual results must be reported as well.

**Explanation: one point for each**

- Selection: the full suite and the full input range are run, including the cases where the system is expected to lose.
- Handling of results: overhead is computed as cost per unit of work against the baseline, with variance reported and geometric means for normalised scores.
- Choice of benchmarks: they exercise the property claimed, and data used to tune a model is not reused to validate it.
- Comparison: the baseline is the proper reference and the current state of the art, tuned as carefully as the new system.
- Information: the platform is specified, results are given per benchmark, and absolute numbers accompany every ratio.
