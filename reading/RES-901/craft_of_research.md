# The Craft of Research: Assignment Sheets

`RES-901` · Wayne C. Booth, Gregory G. Colomb, Joseph M. Williams, Joseph Bizup and William T. FitzGerald · University of Chicago Press, 2016, fourth edition · [course reading page](README.md) · [test forms](craft_of_research.tests.md) · [answer key](craft_of_research.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: From a topic to a question to a problem

`RES-901/craft_of_research/u01` · read: Part II, chapters 3 and 4: from topics to questions, from questions to a problem · 5 hours

**Before reading, attempt these two questions.**

1. What is the difference between a topic and a research problem?
2. What question does a reader ask of any research question, and what must the answer contain?

**Worked example.** Topic: write-ahead logging on fast solid-state drives. Turn it into the three-step statement (topic, question, significance) and then into a problem with a condition and a cost.

1. Name the topic narrowly: I am studying the cost of group commit in write-ahead logging on drives whose write latency is below 20 microseconds.
2. Add an indirect question: because I want to find out whether batching commits still raises throughput when a single log write is that fast.
3. Add the significance: in order to help readers decide whether the group commit delay, which adds latency to every transaction, can be removed on such drives.
4. Condition: it is not known whether group commit still pays on these drives. Cost: engines keep a delay that may add latency for no gain, and designers cannot tell.

Answer: A statement with all three steps, in which the second step is a question with more than one possible answer and the third names a consequence for readers; the problem states the condition (what is not known) and its cost.

**Now you, with some steps given.** Topic: caching in content delivery networks. A student writes: I am studying cache eviction policies because I want to list the policies used in practice. Repair the statement and say whether the resulting problem is practical or conceptual.

1. The second step must be a question whose answer is not already known and could come out more than one way; a list is a report, not a question.
2. A conceptual problem has a condition of not knowing; a practical problem has a condition in the world that costs someone time, money or harm.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why a proposal that only names a topic and a plan of work is not yet a research proposal, and what turns it into one.

Sit it: `make sit UNIT=RES-901/craft_of_research/u01`

<a id="u02"></a>

## u02: Claims, reasons, evidence, responses and warrants

`RES-901/craft_of_research/u02` · read: Part III, chapters 7 to 11: making good arguments, claims, reasons and evidence, acknowledgments and responses, warrants · 7 hours

**Before reading, attempt these two questions.**

1. What is the difference between a reason and evidence?
2. What does a warrant do in an argument, and when must it be stated?

**Worked example.** Result: on a 16-core machine, a new lock-free queue reaches 9.1 million operations per second at 16 threads; the mutex-based queue reaches 3.0 million; both do 1.1 million at 1 thread. Lay out the argument for the claim that the new queue scales better: claim, reason, evidence, warrant, and one acknowledgment with a response.

1. Claim, with its limits: on this 16-core machine and this workload, the lock-free queue scales better with thread count than the mutex queue.
2. Reason: its throughput grows by a factor of $9.1/1.1 = 8.3$ from 1 to 16 threads, while the mutex queue grows by $3.0/1.1 = 2.7$.
3. Evidence: the measured throughputs at each thread count, with the number of runs and their spread, in a named figure.
4. Warrant: when one design's throughput grows by a larger factor than another's as threads are added on the same hardware and workload, it scales better there.
5. Acknowledgment and response: the test uses equal numbers of producers and consumers; with one consumer the result may differ, so the claim is limited to the balanced case or a second experiment is added.

Answer: Five labelled parts, with the claim limited to the machine and workload measured, the factors 8.3 and 2.7 as the reason, and the measurements themselves as evidence.

**Now you, with some steps given.** A draft says: Our compression scheme is better because it is modern and uses machine learning. Table 2 shows a ratio of 4.2 against 3.5 for the baseline on the 12 files tested, at 0.6 times the baseline's speed. Rebuild the argument so each part does its job, and say which part of the draft fails.

1. The stated reason (modern, uses machine learning) is not supported by the evidence and no warrant links it to being better.
2. The evidence in the table supports a narrower claim about compression ratio.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how the five parts of a research argument fit together and why a claim in a paper needs to be qualified.

Sit it: `make sit UNIT=RES-901/craft_of_research/u02`
