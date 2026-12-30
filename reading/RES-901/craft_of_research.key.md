# The Craft of Research: Answer Key

`RES-901` · [assignment sheets](craft_of_research.md) · [test forms](craft_of_research.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: From a topic to a question to a problem

**Opening questions**

1. A topic names an area. A problem names something not known or not understood, together with what it costs readers not to know it.
2. So what? The answer must name a larger thing the reader will understand better, or be able to do, once the question is answered.

**The steps left to you**

1. Rewrite step 2 as a real question and add step 3.
2. Classify the problem and name its cost.

Answer: One acceptable repair: I am studying eviction policies for caches whose objects differ in size by a factor of 1000, because I want to find out whether policies tuned for hit ratio lose to size-aware policies on byte hit ratio, in order to help readers understand when published hit ratios mislead about bandwidth saved. The problem is conceptual: the condition is something not known, and the cost is a wrong understanding of a larger question. It is applied research because the answer bears on a practical choice.

**Form A**

- **a1.** Missing: a question (what is not known) and a significance (what readers gain from the answer). A passing rewrite has all three steps, for example: I am studying graph-based nearest neighbour indexes under a steady stream of deletes, because I want to find out how fast recall falls when deleted nodes are only marked and not repaired, in order to help readers judge whether published recall figures, measured on static data, hold for workloads with updates. Tick: narrow topic, a question with more than one possible answer, a consequence for readers.
- **a2.** (a) Practical. Condition: the backup runs into the peak. Cost: slow service for users in the morning. (b) Conceptual. Condition: the cause of the latency rise is not understood. Cost: readers cannot predict or prevent the rise, and cannot answer the larger question of how such stores behave when nearly full. Solving (a) may first need a conceptual problem solved, but (a) itself is practical.

**Form B**

- **b1.** Missing: a question (what is not known) and a significance (what readers gain from the answer). A passing rewrite has all three steps, for example: I am studying cold starts of functions restored from memory snapshots, because I want to find out how much of the remaining start time is page faults on first use and how much is network setup, in order to help readers decide whether further snapshot work can shorten cold starts or the limit now lies elsewhere. Tick: narrow topic, a question with more than one possible answer, a consequence for readers.
- **b2.** (a) Conceptual. Condition: the behaviour under sorted bursts is not known. Cost: readers cannot tell whether results measured on static keys apply to their workloads. (b) Practical. Condition: a 40-minute build. Cost: untested merges and the faults they let through. The answer must name both parts for each; a condition without a cost is not yet a problem.

**Explanation: one point for each**

- A topic names an area and gives no way to decide what to collect or when to stop.
- A question states something not known and can be answered in more than one way.
- The significance answers So what? by naming a larger understanding or decision that depends on the answer.
- A problem has two parts: a condition and a cost or consequence that readers care about.
- In a conceptual problem the condition is not knowing something and the cost is not understanding something larger; stating both is what earns a reader's attention.

## u02: Claims, reasons, evidence, responses and warrants

**Opening questions**

1. A reason is a statement the writer makes in support of a claim. Evidence is the data the reason rests on, which readers could in principle check for themselves.
2. It is the general principle that makes a reason relevant to a claim: when this kind of thing holds, that kind of thing follows. It must be stated when readers may not share it or may not see why the reason bears on the claim.

**The steps left to you**

1. Write the claim the evidence can carry, with limits.
2. Write the reason, point to the evidence, and state the warrant.
3. Acknowledge the result that cuts against the claim.

Answer: Claim: on the 12 files tested the scheme compresses more than the baseline, at a cost in speed. Reason: its ratio is 4.2 against 3.5, which is $4.2/3.5 = 1.2$ times the baseline. Evidence: Table 2, per file. Warrant: when a scheme yields a higher ratio on the same files it compresses those files more. Acknowledgment: it runs at 0.6 times the speed, so better holds only where size matters more than time. The draft fails at the reason, which is not relevant to the claim, and at the unqualified claim.

**Form A**

- **a1.** Marker ticks five parts. Claim limited in scope: the policy lowers tail latency on this benchmark when the pool is small against the data. Reason: at 8 GB the 99th percentile falls from 48 ms to 31 ms, a cut of $17/48 = 35\%$. Evidence: the measured latency distributions, with run counts, in a named figure. Warrant: when a policy gives a lower 99th percentile on the same workload and hardware, it gives better tail latency there. Acknowledgment: at 64 GB there is no difference, so the claim is not made for pools that hold the working set. A claim without the limit, or a reason given as evidence with no data behind it, loses the mark for that part.
- **a2.** The warrant is missing. It would say: when a recovery procedure passes a large number of randomised crash tests that cover its crash points, it is very likely correct. The reviewer can attack the warrant in three ways: it is not true in general (tests show the presence of faults, not their absence); the reason is not a good instance of it (the tests may not cover every crash point, such as crashes during recovery itself); or the claim is stronger than the warrant allows (correct, where the warrant gives only very likely correct for the tested cases). The fix is to weaken the claim or add evidence of coverage.

**Form B**

- **b1.** Marker ticks five parts. Claim limited in scope: the algorithm is faster on this query set when the data fits in memory. Reason: 210 s against 300 s, a cut of $90/300 = 30\%$. Evidence: the measured run times per query, with run counts and spread, in a named table. Warrant: when an algorithm finishes the same queries on the same data and hardware in less time, it is faster there. Acknowledgment: at 4 times memory it is slower, 900 s against 850 s, which is $50/850 = 5.9\%$ more, so the claim is not made for data larger than memory and the paper says so. A claim without the limit loses the mark for that part.
- **b2.** The warrant is at fault. It would have to say: when a scheduler improves completion time on one cluster's trace, it will do so on production clusters in general. Readers will not accept that, because one trace is not shown to be representative. Repair 1: narrow the claim to clusters with a workload like the traced one, and describe that workload. Repair 2: add evidence that makes the warrant acceptable, such as traces from several clusters of different kinds, and report where the gain disappears.

**Explanation: one point for each**

- The claim is the answer to the research question and must be specific enough to be contested.
- Reasons are statements that support the claim; evidence is the data the reasons rest on, reported so readers can check it.
- The warrant is the general principle that makes the reason relevant to the claim; the reason and claim must be good instances of it.
- Acknowledgment and response take up the objections and other explanations a careful reader would raise.
- Qualifying the claim to the conditions the evidence covers makes it more credible, because readers distrust a claim that goes beyond its evidence.
