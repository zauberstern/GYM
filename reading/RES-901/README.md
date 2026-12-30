# RES-901: Reading and Problem Sets

Generated from [`literature/RES-901.json`](../../literature/RES-901.json). Course page: [`11_independent_research/README.md`](../../11_independent_research/README.md). How a unit is worked: [`reading/README.md`](../README.md).

The course's 25 or more primary papers depend on a topic that is not yet chosen, so this register covers research method, which does not: how to read papers, how to build an argument, how to design and analyse experiments, and how to package an artifact. It prepares the proposal, the artifact and the recorded defence.

6 core source(s), 8 units, 50 of the course's 240 hours. A sitting is 15 points; 12 passes.

## Sources

| Source | Authors | Kind | Tier | Why it is listed | Reading guide |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [How to Read a Paper](keshav.md) | S. Keshav | paper | Core | Gives the reading method for sorting candidate papers into the gap matrix without reading each one in full. |  |
| [The Craft of Research](craft_of_research.md) | Wayne C. Booth, Gregory G. Colomb, Joseph M. Williams, Joseph Bizup and William T. FitzGerald | book | Core | Teaches how to turn a topic into a problem and how to build a claim with reasons, evidence and warrants, which the proposal and the defence both need. |  |
| [SIGPLAN Empirical Evaluation Checklist](sigplan_checklist.md) | Emery D. Berger, Stephen M. Blackburn, Matthias Hauswirth and Michael W. Hicks | standard | Core | It is the published checklist against which the proposal and the paper are self-reviewed. |  |
| [Systems Benchmarking Crimes](heiser_crimes.md) | Gernot Heiser | paper | Core | Lists the evaluation faults that reviewers look for, so they can be kept out of the preprint and answered in the defence. |  |
| [Artifact Review and Badging](acm_badging.md) | Association for Computing Machinery | standard | Core | Defines what a functional, reusable and available artifact is and what reproduced means, which sets the bar for the one-command artifact. |  |
| [The Art of Computer Systems Performance Analysis: Techniques for Experimental Design, Measurement, Simulation, and Modeling](jain.md) | Raj Jain | book | Core | Gives the statistics for the paper's figures: confidence intervals, comparing two systems, sample size and factorial designs. |  |
| Primary papers of the chosen topic, to be listed in the gap matrix when the topic is registered | Various authors; the course names 25 or more papers from SOSP, OSDI, VLDB, SIGMOD, STOC and NeurIPS | paper | Reference | They are the subject matter of the project, read with the three-pass method and mapped in the gap matrix; no unit can be written before the topic is chosen. |  |

## Core sources, unit by unit

### How to Read a Paper

S. Keshav. ACM SIGCOMM Computer Communication Review, volume 37, number 3, July 2007. Free online: the author's page at the University of Waterloo, and the ACM Digital Library. Unit pointers: from memory, to be confirmed on first use. Prepares: the readiness check.

[Assignment sheets](keshav.md) · [test forms](keshav.tests.md) · [answer key](keshav.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `RES-901/keshav/u01` | [The three-pass method and the literature survey](keshav.md#u01) | Whole paper: the three passes, and the section on doing a literature survey | 3 | Q7, week 2 |

### The Craft of Research

Wayne C. Booth, Gregory G. Colomb, Joseph M. Williams, Joseph Bizup and William T. FitzGerald. University of Chicago Press, 2016, fourth edition. To buy or borrow. Unit pointers: from memory, to be confirmed on first use. Prepares: the readiness check, the recorded defence.

[Assignment sheets](craft_of_research.md) · [test forms](craft_of_research.tests.md) · [answer key](craft_of_research.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `RES-901/craft_of_research/u01` | [From a topic to a question to a problem](craft_of_research.md#u01) | Part II, chapters 3 and 4: from topics to questions, from questions to a problem | 5 | Q7, week 5 |
| `RES-901/craft_of_research/u02` | [Claims, reasons, evidence, responses and warrants](craft_of_research.md#u02) | Part III, chapters 7 to 11: making good arguments, claims, reasons and evidence, acknowledgments and responses, warrants | 7 | Q7, week 9 |

### SIGPLAN Empirical Evaluation Checklist

Emery D. Berger, Stephen M. Blackburn, Matthias Hauswirth and Michael W. Hicks. ACM SIGPLAN, checklist dated 26 October 2018. Free online: https://www.sigplan.org/Resources/EmpiricalEvaluation/. Unit pointers: from memory, to be confirmed on first use. Prepares: the readiness check, the public artifact.

[Assignment sheets](sigplan_checklist.md) · [test forms](sigplan_checklist.tests.md) · [answer key](sigplan_checklist.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `RES-901/sigplan_checklist/u01` | [Reviewing a proposal and a paper against the checklist](sigplan_checklist.md#u01) | The whole checklist: its seven categories, from clearly stated claims to presentation of results, with the examples under each, and the page of frequently asked questions | 5 | Q7, week 11 |

### Systems Benchmarking Crimes

Gernot Heiser. Author's web page, current version. Free online: https://gernot-heiser.org/benchmarking-crimes.html. Unit pointers: checked against the publisher's or author's page. Prepares: the public artifact, the recorded defence.

[Assignment sheets](heiser_crimes.md) · [test forms](heiser_crimes.tests.md) · [answer key](heiser_crimes.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `RES-901/heiser_crimes/u01` | [Benchmarking faults, overhead arithmetic and means of ratios](heiser_crimes.md#u01) | The full list: selective benchmarking, improper handling of results, wrong benchmarks, improper comparison, missing information; then the section on benchmarking best practice | 5 | Q8, week 2 |

### Artifact Review and Badging

Association for Computing Machinery. ACM policy, version 1.1, 2020. Free online: https://www.acm.org/publications/policies/artifact-review-and-badging-current. Unit pointers: from memory, to be confirmed on first use. Prepares: the public artifact.

[Assignment sheets](acm_badging.md) · [test forms](acm_badging.tests.md) · [answer key](acm_badging.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `RES-901/acm_badging/u01` | [Artifact badges and the terms repeatable, reproducible, replicable](acm_badging.md#u01) | The whole policy, version 1.1: terminology, then the badges Artifacts Evaluated (Functional, Reusable), Artifacts Available, Results Reproduced and Results Replicated | 3 | Q8, week 3 |

### The Art of Computer Systems Performance Analysis: Techniques for Experimental Design, Measurement, Simulation, and Modeling

Raj Jain. Wiley, 1991, first edition. To buy or borrow. Unit pointers: from memory, to be confirmed on first use. Prepares: the public artifact, the recorded defence.

[Assignment sheets](jain.md) · [test forms](jain.tests.md) · [answer key](jain.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `RES-901/jain/u01` | [Confidence intervals, paired comparisons and sample size](jain.md#u01) | Chapter 12 (summarizing measured data) and chapter 13 (comparing systems using sample data), including the section on determining sample size | 11 | Q8, week 7 |
| `RES-901/jain/u02` | [Factorial designs with two levels: effects, variation and replication](jain.md#u02) | Chapter 16 (introduction to experimental design), chapter 17 (two-level full factorial designs) and chapter 18 (two-level factorial designs with replications) | 11 | Q8, week 11 |
