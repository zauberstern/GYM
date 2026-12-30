# The Craft of Research: Test Forms

`RES-901` · [assignment sheets](craft_of_research.md) · [answer key](craft_of_research.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: From a topic to a question to a problem

`RES-901/craft_of_research/u01`

**Form A**

- **a1.** A draft proposal says: This project is about vector databases. I will build a benchmark and report the results. Name the two things missing and rewrite the opening as a three-step statement on the topic of approximate nearest neighbour indexes under updates.
- **a2.** For each of these, say whether it is a practical or a conceptual problem and name its condition and its cost: (a) our nightly backup takes 9 hours and overlaps the morning peak; (b) nobody knows why a log-structured store's tail latency doubles when the disk is 80% full.

**Form B**

- **b1.** A draft proposal says: My topic is serverless computing. I will survey the platforms and measure cold starts. Name the two things missing and rewrite the opening as a three-step statement on the topic of cold start time and memory snapshots.
- **b2.** For each of these, say whether it is a practical or a conceptual problem and name its condition and its cost: (a) it is not known whether learned indexes keep their lookup advantage when keys arrive in sorted bursts; (b) our build takes 40 minutes, so engineers merge without running the tests.

**Explain (both forms).** Explain why a proposal that only names a topic and a plan of work is not yet a research proposal, and what turns it into one.

## u02: Claims, reasons, evidence, responses and warrants

`RES-901/craft_of_research/u02`

**Form A**

- **a1.** Result: with a new buffer pool policy, a database's 99th percentile latency on one benchmark falls from 48 ms to 31 ms at a pool of 8 GB; at 64 GB both policies give 12 ms. Write the claim, reason, evidence and warrant, and one acknowledgment with a response.
- **a2.** A reviewer says of your paper: the reason is true and the claim may be true, but I do not see why one follows from the other. Your reason is that the system passed 10000 randomised crash tests; your claim is that its recovery is correct. Which part of the argument is missing, what would it say, and how can the reviewer still attack it?

**Form B**

- **b1.** Result: a new join algorithm runs a query set in 210 s against 300 s for the baseline when the data fits in memory; when the data is 4 times memory it takes 900 s against 850 s. Write the claim, reason, evidence and warrant, and one acknowledgment with a response.
- **b2.** A reviewer says: I accept your measurements, but why should they convince me of your claim? Your reason is that your scheduler cut mean job completion time by 22% on a trace from one cluster in 2019; your claim is that it suits production clusters in general. Which part of the argument is at fault, what would it have to say, and what are two honest repairs?

**Explain (both forms).** Explain how the five parts of a research argument fit together and why a claim in a paper needs to be qualified.
