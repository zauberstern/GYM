# Program Requirements

Every number on this page comes from [`program.json`](program.json). `make audit` fails if the two disagree.

## Units

One unit is 30 hours of total workload. That is the upper end of the 25 to 30 hours per credit set out in the ECTS Users' Guide (European Commission, 2015), under which a full-time academic year is 60 credits. Units here are a measure of planned workload on that scale. They are not ECTS credits, because only an accredited institution can award those.

On this scale the core program is 76.5 units. Without German it is 46.5 units, about three quarters of a full-time academic year; German adds 30 units spread over two years. The platform track adds 29, the mathematics foundation 18, the advanced electives 28 and spoken Mandarin 16, for 167.5 units and 5,025 hours in all. That is 93% of a three-year bachelor's degree of 180 credits; see [How this compares](00_PROGRAM.md#how-this-compares).

Units are **earned** only when the course's outside assessment is passed and linked in [`ledger/external_proofs.json`](ledger/external_proofs.json). Logged hours show workload and never earn units.

## Core program (76.5 units, 2,295 hours)

| Code | Course | Units | Hours | Result decided by | Tier | Pass bar |
| :--- | :--- | :---: | :---: | :--- | :---: | :--- |
| `ALG-601` | [Algorithms & Problem Solving](07_algorithmic_thinker/README.md) | 10 | 300 | Codeforces rated contests; recorded exam | A2 | Public handle, at least 20 rated contests, rating 1600 or higher (Expert); one past algorithms exam from a public course, beacon-picked, closed-book on camera, 70% or higher |
| `SYS-601` | [Distributed Systems & System Design](05_system_design_and_eng/README.md) | 7 | 210 | Public repository; Maelstrom checker; recorded defences | B | 2 failure labs with postmortems; all six Gossip Glomers challenges passing under the Maelstrom checker in CI; one service run in public for 90 days with a status page and a published report; 3 recorded 45-minute design defences on beacon-picked prompts; one past distributed systems exam from a public course, beacon-picked, closed-book on camera, 70% or higher |
| `CLD-502` | [Cloud Architecture](02_aws_solutions_architect/README.md) | 6 | 180 | AWS Certification | A1 | SAA-C03 and SAP-C02 passed, each with a public Credly badge |
| `GER-402` | [German](03_deutsch_c2/README.md) | 30 | 900 | Keyed model papers; recorded defences | B | Four recorded defences at C2 on beacon-picked material. Reading and listening: a published C2 model paper, 60% or higher against its official key. Writing and speaking: scored on the published rubric by two different AI models run separately, both placing the work at C2 |
| `DBS-701` | [Database Systems](06_dbms_and_oss_creator/README.md) | 10 | 300 | Public repository; Elle checker; recorded defences | B | Public engine repository whose CI runs crash-recovery and simulation tests and an Elle history check with zero anomalies; 2 recorded 60-minute defences on a beacon-picked subsystem, explained and changed live; one past database systems exam from a public course, beacon-picked, closed-book on camera, 70% or higher |
| `FIN-501` | [Financial Modeling](excel-portfolio/README.md) | 2 | 60 | Unedited recordings | B | 4 unedited recordings of a timed build from a blank sheet, every audit check at zero |
| `MUS-101` | [Piano](04_piano_beginner/README.md) | 1.5 | 45 | Unedited recording | B | One unedited single-take recording of the recital programme |
| `FIN-502` | [Finance & Investment](01_cfa_level_1/README.md) | 10 | 300 | CFA Institute | A1 | CFA Level I exam passed |

## Platform track (29 units, 870 hours)

Linux, infrastructure as code, Kubernetes, cluster security and networking, and accelerators. `PLT-501` runs in quarter 1 beside `CLD-502`, so that SAA-C03, Terraform Associate and CKA are all sat inside the first twelve weeks. The other three follow in quarters 4 to 9. Each course pairs its exams with a public project that is broken on purpose and measured. The track is described in [`00_PLATFORM_TRACK.md`](00_PLATFORM_TRACK.md).

| Code | Course | Units | Hours | Result decided by | Tier | Pass bar |
| :--- | :--- | :---: | :---: | :--- | :---: | :--- |
| `PLT-501` | [Platform Engineering](13_platform_engineering/README.md) | 8 | 240 | HashiCorp; Linux Foundation; public repository; recorded defence | A1R | Terraform Associate (004) and CKA passed; a self-managed three-zone Kubernetes platform on AWS built only from Terraform, with a custom operator, an invariant verifier and five published game days with zero invariant violations; one recorded defence in which a beacon-picked game day is rerun live |
| `LNX-601` | [Linux Systems & the Hardware Boundary](14_linux_systems/README.md) | 6 | 180 | Linux Foundation; public repository; recorded defence | A1R | LFCS passed; a tuned host built from one command, an ingestion service on io_uring with an XDP filter, and a benchmark report of throughput and p50, p99 and p99.99 latency before and after tuning; one recorded defence in which a beacon-picked fault is repaired live |
| `SEC-701` | [Cluster Security & Networking](15_cluster_security_and_networking/README.md) | 9 | 270 | Linux Foundation; public repository; recorded defence | A1R | CKS and CKNE passed; a zero-trust, multi-tenant cluster that also builds offline, with a log of eight scripted attacks, each blocked by a named control and recorded; one recorded defence in which a beacon-picked attack is run live |
| `ACC-801` | [Parallel Computing & Accelerators](16_accelerated_computing/README.md) | 6 | 180 | Public repository; recorded defence | B | One custom GPU kernel tested against a reference and placed on a roofline chart; a simulated leaf-spine fabric with six scripted faults; a two-node serving benchmark with published telemetry; a postmortem of one induced bottleneck; one recorded defence on a beacon-picked fault and figure |

## Mathematics foundation (18 units, 540 hours)

`MTH-501` is scheduled in quarters 5 and 6. It comes before `THY-801` and `QNT-801`, which assume it. `STO-601` builds on it and has quarter 10 to itself.

| Code | Course | Units | Hours | Result decided by | Tier | Pass bar |
| :--- | :--- | :---: | :---: | :--- | :---: | :--- |
| `MTH-501` | [Probability, Linear Algebra & Discrete Mathematics](12_mathematics_foundation/README.md) | 10 | 300 | Society of Actuaries; recorded exam | A1 | SOA Exam P passed at a test centre; one past linear algebra exam from a public course, beacon-picked, closed-book on camera, 70% or higher |
| `STO-601` | [Stochastic Calculus & Quant Problem Solving](18_stochastic_calculus/README.md) | 8 | 240 | Past university final; recorded sitting | B | Two recorded defences on beacon-picked material. Theory: a past final in stochastic calculus, closed-book, 70% or higher against its solutions. Problems: 12 from Zhou's Green Book in 90 minutes, aloud, at least 9 right |

## Advanced electives (28 units, 840 hours)

Scheduled in quarters 6 to 9. If a core course an elective builds on has no result when the elective is due to open, the core course takes those hours first.

| Code | Course | Units | Hours | Result decided by | Tier | Pass bar |
| :--- | :--- | :---: | :---: | :--- | :---: | :--- |
| `SIL-701` | [Operating Systems & Compilers](08_os_compilers_and_silicon/README.md) | 8 | 240 | Published course autograders; recorded exam | B | Public repositories whose CI passes the rCore, minidecaf and CS144 lab suites; one past operating systems exam from a public course, beacon-picked, closed-book on camera, 70% or higher |
| `THY-801` | [Theory of Computation & Cryptography](09_theory_crypto_and_quantum/README.md) | 6 | 180 | Public proof portfolio; recorded exam | B | 12 typeset problem sets published with solutions; a property-tested Rust implementation of a Schnorr proof and a Ring-LWE scheme; one past theory of computation exam from a public course, beacon-picked, closed-book on camera, 70% or higher |
| `QNT-801` | [Probability, Machine Learning & Quantitative Methods](10_stochastic_ml_rl_and_quant/README.md) | 6 | 180 | Replication repository; public leaderboard | B | A published result reproduced from fixed seeds with one command, with an ablation table and a leakage check; one closed competition on a public leaderboard finished in the top 20% from an account registered beforehand |
| `RES-901` | [Independent Research Project](11_independent_research/README.md) | 8 | 240 | Public preprint and artifact; recorded defence | B | A public preprint, an artifact that reproduces every figure from one command, and a recorded 90-minute defence with a beacon-picked figure reproduced live |

## Spoken Mandarin (16 units, 480 hours)

Scheduled in quarters 7 to 9, in the hours those quarters had free. German is a separate course and keeps all of its hours. Speaking and listening only: no characters are read or written.

| Code | Course | Units | Hours | Result decided by | Tier | Pass bar |
| :--- | :--- | :---: | :---: | :--- | :---: | :--- |
| `MAN-401` | [Mandarin](17_mandarin/README.md) | 16 | 480 | Keyed HSK paper; recorded defences | B | Two recorded defences on beacon-picked material. Listening: the listening section of an official HSK Level 4 paper, 60% or higher against its key. Speaking: a 20-minute unscripted conversation, placed at B1 or above on the published rubric by two different AI models run separately |

## Where the hour budgets come from

| Course | Budget | Basis |
| :--- | :---: | :--- |
| `CLD-502` | 180 h | AWS sets pass marks of 720 (SAA-C03) and 750 (SAP-C02) out of 1,000 and recommends hands-on experience before each. The budget covers two syllabi, 19 labs and four timed practice exams |
| `GER-402` | 900 h | Goethe-Institut guidance: 600 to 800 teaching units of 45 minutes to reach B2 from zero and more than 1,000 for C2, with self-study on top. The US Foreign Service Institute lists German at 36 weeks, about 828 class hours, to professional working proficiency. From A2, 900 hours is the lower end for C2 |
| `MAN-401` | 480 h | The hours left under the weekly cap in quarters 7 to 9. The US Foreign Service Institute plans about 2,200 class hours to professional level, reading included, so this budget aims at B1 in conversation and leaves fluency to the years after |
| `FIN-502` | 300 h | CFA Institute recommends about 300 hours of study per level |
| `DBS-701` | 300 h | CMU 15-445 runs about 180 hours for four projects on a prepared codebase; a from-scratch engine needs more and still has to be scoped tightly |
| `ALG-601` | 300 h | No reliable hours-to-rating data exists, so the budget is a judgement: 180 hours in quarters 1 and 2 for the first ten contests, and 120 more in quarter 4 for the second ten. If the rating is below 1600 after 20 contests the course stays open; the bar does not drop |
| `SYS-601` | 210 h | 12 design documents at about 5 hours, 2 labs at about 20 hours, six Gossip Glomers challenges, 24 timed drills, 3 recorded design defences, and 60 hours in quarter 4 to run one service for 90 days |
| `MTH-501` | 300 h | The actuarial rule of thumb is about 100 hours of study per exam hour, so about 300 hours for the three-hour Exam P. Linear algebra and discrete mathematics share the same budget, which is tight |
| `STO-601` | 240 h | An estimate, with no outside figure behind it: 90 hours for Shreve and the Green Book, 60 for eight written problem sets, 70 for problems at the whiteboard and 20 for papers and defences |
| `MUS-101` | 45 h | 180 sessions of 15 minutes |
| `PLT-501` | 240 h | About 25 hours for Terraform Associate and 65 for CKA, in line with common preparation times for candidates who already work in a terminal, and 150 for the platform: four layers, an operator, a verifier and five game days with postmortems |
| `LNX-601` | 180 h | About 60 hours for LFCS and 120 for the host, the service and the benchmark |
| `SEC-701` | 270 h | About 70 hours for each of CKNE and CKS and 130 for the cluster and its eight attacks |
| `ACC-801` | 180 h | A judgement: 40 hours of reading, 50 for the kernel and its profile, 40 for the fabric lab and 50 for the serving sprint and its write-up. The course stays open if the sprint has to be repeated |
| `FIN-501` | 60 h | 20 practice builds and 4 recorded builds at 2 to 3 hours each |

## Reading

The sources each course names are listed in [`literature/`](literature/README.md) and sorted into core, reference and set aside. Core sources are split into units, and each unit has a closed-book test: two problems and one explanation, 15 points, 12 to pass. A unit is retained when it is passed a second time on the other form at least 7 days later. The hours for reading are part of the course hours in the tables above. Reading units prepare for the pass bars; they are not part of any bar and earn no units.

| Course | Core sources | Units | Reading hours | Share of course hours |
| :--- | ---: | ---: | ---: | ---: |
| `ALG-601` | 4 | 13 | 70 | 23% |
| `SYS-601` | 5 | 13 | 70 | 33% |
| `CLD-502` | 4 | 13 | 60 | 33% |
| `GER-402` | 9 | 26 | 300 | 33% |
| `DBS-701` | 7 | 14 | 80 | 27% |
| `FIN-501` | 3 | 5 | 15 | 25% |
| `MUS-101` | 4 | 5 | 9 | 20% |
| `FIN-502` | 1 | 21 | 150 | 50% |
| `MTH-501` | 4 | 22 | 150 | 50% |
| `STO-601` | 2 | 9 | 90 | 38% |
| `PLT-501` | 5 | 9 | 50 | 21% |
| `LNX-601` | 3 | 8 | 40 | 22% |
| `SEC-701` | 4 | 10 | 56 | 21% |
| `ACC-801` | 5 | 8 | 40 | 22% |
| `SIL-701` | 5 | 13 | 60 | 25% |
| `THY-801` | 3 | 13 | 70 | 39% |
| `QNT-801` | 5 | 12 | 60 | 33% |
| `RES-901` | 6 | 8 | 50 | 21% |
| `MAN-401` | 4 | 12 | 184 | 38% |

## Rules

1. **The pass bar is the one in `program.json`.** Files inside a course folder describe drills, mock exams and stretch targets. Where they ask for more than the pass bar, the extra is stretch work.
2. **Readiness before booking.** Each course names a mock-exam score to reach before paying for or sitting the outside assessment. It protects exam fees and gives an honest go or no-go.
3. **A changed bar is registered.** A pass bar changes only through a new, timestamped line in [`ledger/commitments.jsonl`](ledger/commitments.jsonl), with the reason. `make audit` fails if `program.json` and the register disagree.
4. **No result without a link.** A course is marked passed only with at least one URL in `ledger/external_proofs.json` that a stranger can open.
5. **Announce first.** Every exam, contest series or review is registered with `make booking` before its date, and closed with `make outcome` whether it was passed or failed. A pass that was never announced does not count.
6. **Defend it on camera, against a pass mark.** A course in tier A1R, A2 or B counts as passed only with its recorded defences: material picked by a public random beacon, one take, timestamped, published, and marked against a pass mark written down beforehand. A failed defence is published and counted. The pass marks and the number of defences per course are in [`00_VERIFICATION.md`](00_VERIFICATION.md#recorded-defence).
7. **Sit somebody else's exam.** Six courses include a past exam from a public university course. The beacon picks the paper from a registered list, it is sat closed-book in one recorded take inside four hours, and it is marked against the published solutions. 70% passes. The marked script is published so anyone can re-mark it.
8. **Somebody else's checker.** Where a public checker exists it decides: the Maelstrom checker for `SYS-601`, Elle for `DBS-701`, a public leaderboard for `QNT-801`, the published lab suites for `SIL-701`.
9. **Comprehensive defence.** In the assessment week of quarters 4 and 8, one recorded defence covers work already passed: the beacon picks three passed courses and one task from each. A failed part is published and reopens that course's review deck. It does not remove earned units.
10. **Solo.** Nothing in this program needs another person to be recruited. Results come from exam bodies, public platforms, public checkers and recordings anyone can watch.
11. **Test centre, not online.** Where the body offers both, sit the exam at a test centre. Tier A1 means in person with an identity check.
12. **Remote proctoring is its own tier.** The Linux Foundation and HashiCorp exams are offered only with a remote proctor: a person watching by webcam and screen share after an ID is shown to the camera. That is tier A1R. It binds the result to a person less firmly than a test centre does, so every A1R course also needs a public project and a recorded defence.
13. **Break it and measure it.** Each platform course's project is run under scripted failures or attacks, and the raw output of every run is published. A project that has only been shown working does not count.

Run the audit at any time:

```bash
make audit
```
