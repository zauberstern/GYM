# Program Overview

**Zauberstern University** is the name of a personal, self-directed study program run from Frankfurt am Main. It is not an accredited institution and it awards no degree. The name, the course codes, the arms and the ranks exist to give a long plan a structure that is easy to navigate, easy to audit and worth turning up to.

The program has one aim: become demonstrably good at a small set of hard, slow-changing skills, and collect proof of each one that a stranger can check without taking the student's word.

## What the program covers

| Area | Courses | Why it is here |
| :--- | :--- | :--- |
| Algorithms and problem solving | `ALG-601` | Tested directly in hiring; improves every other course. The bar is a Codeforces Expert rating over 20 contests |
| Distributed systems and system design | `SYS-601` | Reasoning about failure, capacity and trade-offs, checked by a public checker and by running one service for 90 days |
| Cloud architecture | `CLD-502` | Two proctored AWS certifications with a fixed syllabus |
| German | `GER-402` | Full fluency at C2 in reading, listening, writing and speaking; no certificate goal |
| Mandarin | `MAN-401` | Conversation in the most widely spoken language there is, by ear and by mouth only. Its own course in quarters 7 to 9 |
| Database systems | `DBS-701` | One deep build, defended on camera one subsystem at a time |
| Finance | `FIN-501`, `FIN-502` | Modeling by hand under time, and CFA Level I |
| Piano | `MUS-101` | Fifteen minutes a day of something that is not a screen |
| Platform engineering | `PLT-501`, `LNX-601`, `SEC-701`, `ACC-801` | Linux, Terraform, Kubernetes, cluster security and networking, and accelerators: the layers under every other system, each tested by a hands-on exam and by a project that is broken on purpose. See [`00_PLATFORM_TRACK.md`](00_PLATFORM_TRACK.md) |
| Mathematics foundation | `MTH-501` | Probability, linear algebra and discrete mathematics, with a proctored actuarial exam. The electives assume it |
| Stochastic calculus | `STO-601` | The mathematics of prices that move at random, and the Green Book problems asked in quant interviews. It builds on the foundation and closes the program in quarter 10 |
| Advanced electives | `SIL-701`, `THY-801`, `QNT-801`, `RES-901` | Operating systems, theory, quantitative methods and a research project, scheduled in quarters 6 to 9 |

Full requirements, hours and pass bars: [`00_REQUIREMENTS.md`](00_REQUIREMENTS.md). The single source for every number is [`program.json`](program.json).

## How a course works

Every course folder has the same five parts.

1. **Readings** (`01_readings/`). Books, papers and public course material. Reading guides list what to look for; they are outlines, not notes. The sources that must be mastered are split into units in [`reading/`](reading/README.md), each with questions to try first, a worked and a faded problem, and a closed-book test that has to be passed twice, a week or more apart.
2. **Lecture notes** (`02_lectures/`). One page per topic, written from memory after reading, with a diagram and a table of failure modes.
3. **Sections** (`03_recitations/`). Timed, closed-book drills. Every miss goes into the course error log and becomes a review card.
4. **Problem sets and projects** (`04_assignments/`). Things that run: labs, engines, models, recordings.
5. **Exams** (`05_exams/`). Timed mock exams with a readiness score that must be met before booking the real assessment.

## How results are counted

Three kinds of evidence are kept apart everywhere in this repository.

| Tier | What it is | How it is shown |
| :---: | :--- | :--- |
| **A1** | A proctored exam sat in person with an identity check | As a result, with a link |
| **A1R** | An exam proctored remotely by webcam and screen share after an ID check, with a public project and a recorded defence | As a result, with a link, marked remotely proctored |
| **A2** | A decision by an outside platform that is bound to an account: a rated contest | As a result, with a link, marked account-bound, with a recorded defence |
| **B** | A public artifact that anyone can run, watch or read, with a recorded defence marked against a published pass mark | As a result, with a link |
| **C** | Hours, notes and practice scores logged by the student | As workload only |

A course's units count as earned only when its tier A1, A1R, A2 or B evidence exists and is linked in [`ledger/external_proofs.json`](ledger/external_proofs.json). Logged hours never earn units. Every exam is registered in [`ledger/commitments.jsonl`](ledger/commitments.jsonl) before it is sat, and every log line is timestamped by outside authorities. The reasoning and the limits are set out in [`00_VERIFICATION.md`](00_VERIFICATION.md).

## How this compares

The program is small next to a degree, and most of it is not proctored. These figures are generated from `program.json`, and `make audit` fails if this section drifts from them.

- All nineteen courses come to 5,025 hours of planned work. That is 93% of a three-year bachelor's degree of 180 credits (5,400 hours on the same scale).
- An outside body decides the result in person, under an identity check, for 16% of planned hours: AWS, CFA Institute and the Society of Actuaries. A further 14% is decided by HashiCorp and the Linux Foundation under remote proctoring, and 6% rests on a contest rating bound to an account. The remaining 65% rests (figures are rounded) on public artifacts, public checkers, exam papers written by university faculties and recorded defences, all of which the student sits alone.
- Every exam sitting and every recorded defence is registered before its outcome is known. Failures stay on the record and are counted on the [record](https://zauberstern.github.io/GYM/record.html).
- A comparison with university and professional programmes in Russia, China, the United States and Singapore, written on 2026-12-29, scored the earlier design 5 out of 10 and found that the claim to be the hardest programme anywhere does not hold. Ten changes followed from it: the electives were scheduled, every defence got a pass mark, published university exams and public checkers were added, the mathematics foundation was added, and the algorithms bar was raised. The comparison estimates a ceiling of about 6 out of 10 for any program one person runs alone. It is in [`research/curriculum_benchmark.md`](research/curriculum_benchmark.md).

## Rank and honours

The university has a rank ladder, XP and honours, computed from the ledger. They are a game layer and are never evidence. Rank needs linked outside results as well as XP, so logging alone stops at the second rank. The arms, the seal, the crests and the rules are in [`00_IDENTITY.md`](00_IDENTITY.md).

## Weekly rhythm

| When | What |
| :--- | :--- |
| Monday morning | Write the week's plan: which sessions, which deliverable per active course |
| Monday to Saturday | Study sessions following [`00_SCHEDULE.md`](00_SCHEDULE.md), at most 45 hours a week |
| Friday afternoon | Timed mock: one algorithms set, one system design drill, one German level-check section |
| Sunday | Rest. Fifteen minutes in the evening to fill in the weekly review in [`00_STUDY_RECORD.md`](00_STUDY_RECORD.md) |
| Week 12 of each quarter | Assessment week: no new material, full mock exams, error-log clean-up, quarter review. In quarters 4 and 8 it also holds the comprehensive defence |

## Practice partners

Mock interviews, oral drills and first-pass grading of German writing are done with an AI model (called Jarvis in these files) playing an interviewer, a reviewer, a German-speaking manager or a Mandarin conversation partner. The program is run by one person with AI tools and needs no one else to be recruited. That is practice. It is logged as tier C and is never counted as an outside assessment.

## Documents

- [`00_START_HERE.md`](00_START_HERE.md): the first week
- [`00_REQUIREMENTS.md`](00_REQUIREMENTS.md): units, hours and pass bars
- [`00_SCHEDULE.md`](00_SCHEDULE.md): quarters and the weekly timetable
- [`00_METHODS.md`](00_METHODS.md): study methods and the research behind them
- [`00_VERIFICATION.md`](00_VERIFICATION.md): what the logs prove and what they do not
- [`00_IDENTITY.md`](00_IDENTITY.md): arms, seal, crests, ranks and honours
- [`00_STUDY_RECORD.md`](00_STUDY_RECORD.md): results to date and the weekly review
- [`00_ADVANCED_PROBLEMS.md`](00_ADVANCED_PROBLEMS.md): harder problems per course
- [`handbook/`](handbook/): the same material as typeset PDFs
