# Systems Benchmarking Crimes: Test Forms

`RES-901` · [assignment sheets](heiser_crimes.md) · [answer key](heiser_crimes.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Benchmarking faults, overhead arithmetic and means of ratios

`RES-901/heiser_crimes/u01`

**Form A**

- **a1.** A compiler paper runs 7 of the 12 programs of a standard suite, says the other five did not build with the new compiler, and reports the geometric mean of the 7 as the suite score. Name the benchmarking fault, give the reason it misleads, and give the repair.
- **a2.** Three benchmarks take 8 s, 50 s and 90 s on the baseline and 2 s, 100 s and 60 s on the new system. Compute the three speedups, their arithmetic mean, their geometric mean, and the ratio of total times. Which mean should be reported, and what does the total add?

**Form B**

- **b1.** A paper on a new memory allocator measures a loop that allocates and frees 64-byte objects, finds it 35% faster than the standard allocator, and concludes that applications will run 35% faster. Name the benchmarking fault, give the reason it misleads, and give the repair.
- **b2.** Three benchmarks take 6 s, 80 s and 45 s on the baseline and 2 s, 120 s and 30 s on the new system. Compute the three speedups, their arithmetic mean, their geometric mean, and the ratio of total times. Which mean should be reported, and what does the total add?

**Explain (both forms).** Explain to a reviewer how you guarded your own evaluation against the main groups of benchmarking faults.
