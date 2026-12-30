# Systems Benchmarking Crimes: Assignment Sheets

`RES-901` · Gernot Heiser · Author's web page, current version · [course reading page](README.md) · [test forms](heiser_crimes.tests.md) · [answer key](heiser_crimes.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Benchmarking faults, overhead arithmetic and means of ratios

`RES-901/heiser_crimes/u01` · read: The full list: selective benchmarking, improper handling of results, wrong benchmarks, improper comparison, missing information; then the section on benchmarking best practice · 5 hours

**Before reading, attempt these two questions.**

1. A security patch lowers a server's throughput by 5%. Why may the patch's overhead be far more than 5%?
2. Why is the arithmetic mean the wrong average for speedups that are normalised to a baseline?

**Worked example.** Baseline: 10000 requests per second at 60% processor load. With a new isolation layer: 9500 requests per second at 95% load. The paper reports a 5% overhead. Name the fault and compute the real overhead.

1. The fault is treating a throughput drop of $x$% as an overhead of $x$% when the processor load differs between the runs.
2. Baseline cost per request: $0.60 / 10000 = 60$ microseconds of processor time.
3. New cost per request: $0.95 / 9500 = 100$ microseconds.
4. Overhead: $100/60 - 1 = 0.667$.

Answer: The fault is equating throughput loss with overhead. The processing cost per request rises from 60 to 100 microseconds, an overhead of 66.7%, not 5%.

**Now you, with some steps given.** A paper says: the baseline hypervisor has 6% overhead over native; with our extension the overhead is 13%, an increase of only 7%. Name the fault and state the increase correctly.

1. 6% and 13% are both percentages of native cost, so their difference is 7 percentage points, not 7%.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain to a reviewer how you guarded your own evaluation against the main groups of benchmarking faults.

Sit it: `make sit UNIT=RES-901/heiser_crimes/u01`
