# SIGPLAN Empirical Evaluation Checklist: Test Forms

`RES-901` · [assignment sheets](sigplan_checklist.md) · [answer key](sigplan_checklist.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Reviewing a proposal and a paper against the checklist

`RES-901/sigplan_checklist/u01`

**Form A**

- **a1.** Your proposal's planned experiment reads: we will show that our key-value store is faster. We will run a write-only workload with uniformly random keys, 3 runs per system, and report the best run. Give three checklist categories it fails, each with the reason and the repair.
- **a2.** A figure plots latency with a vertical axis starting at 40 ms; the two bars are 44 ms and 52 ms. By what factor does the second bar look taller, what is the true ratio, and which checklist category is at fault? Give two acceptable repairs.

**Form B**

- **b1.** Your proposal's planned experiment reads: we will demonstrate that our static analysis finds more bugs. We will run it on 5 open-source projects that we picked after trying it on 40, count the warnings it prints, and compare with a competing tool's numbers copied from its 2015 paper. Give three checklist categories it fails, each with the reason and the repair.
- **b2.** A figure plots throughput with a vertical axis starting at 900 requests per second; the two bars are 920 and 1000. By what factor does the second bar look taller, what is the true ratio, and which checklist category is at fault? Why does the same category also object to reporting the result as 1.08695 times?

**Explain (both forms).** Explain how you would use the checklist to review your own 10-page proposal before any experiment is run.
