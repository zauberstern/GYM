# SIGPLAN Empirical Evaluation Checklist: Assignment Sheets

`RES-901` · Emery D. Berger, Stephen M. Blackburn, Matthias Hauswirth and Michael W. Hicks · ACM SIGPLAN, checklist dated 26 October 2018 · [course reading page](README.md) · [test forms](sigplan_checklist.tests.md) · [answer key](sigplan_checklist.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Reviewing a proposal and a paper against the checklist

`RES-901/sigplan_checklist/u01` · read: The whole checklist: its seven categories, from clearly stated claims to presentation of results, with the examples under each, and the page of frequently asked questions · 5 hours

**Before reading, attempt these two questions.**

1. Why must a paper state its claims before it presents its measurements?
2. Why is a single run per configuration not enough to compare two systems?

**Worked example.** A proposal plans this experiment: implement a new garbage collector, run it once on three small programs written by the author, compare pause times with the default collector at its default settings, and report the mean of the three pause-time ratios in a bar chart. Review it against the checklist's categories and give the fix for each fault.

1. Clearly stated claims: no claim is stated, so say what is claimed (for example lower pause times at equal throughput on a named class of programs) and its limits.
2. Suitable comparison: the baseline is run untuned; compare against the best available collector, each tuned with equal effort.
3. Principled benchmark choice: three author-written kernels are not a justified suite; use a standard suite of full applications or justify the choice.
4. Adequate data analysis: one run each; run many trials and report spread or confidence intervals, and use a summary that suits ratios.
5. Relevant metrics: pause time alone hides the cost; also measure throughput and memory use, since a collector can trade one for the other.

Answer: Faults in five categories: claims, comparison, benchmark choice, data analysis and metrics, each with the fix named.

**Now you, with some steps given.** A paper claims its just-in-time compiler makes programs 30% faster. It measures only the first 5 seconds of each run, on one laptop whose model is not given, and its bar chart has a vertical axis that starts at 90 with bars of height 92 and 98. Name the checklist categories at fault. By what factor does the chart make the second bar look larger than the first, and what is the true ratio?

1. Measuring only the first 5 seconds leaves out steady-state behaviour, so not all important effects are measured: relevant metrics.
2. An unnamed platform means the experiment cannot be repeated: appropriate and clear experimental design.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how you would use the checklist to review your own 10-page proposal before any experiment is run.

Sit it: `make sit UNIT=RES-901/sigplan_checklist/u01`
