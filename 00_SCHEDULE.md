# Schedule

The plan is built around a weekly cap, not around a finish date. Quarter 1 starts on the day of the first logged session.

## Limits

| Limit | Value | Basis |
| :--- | :---: | :--- |
| Study hours per week | 45 at most | Output per hour falls steeply above about 50 hours a week; in Pencavel's data 70 hours produced little more than 56 (Pencavel, 2014) |
| Demanding new work per day | 4 hours at most | Expert performers in Ericsson's studies sustained about 4 hours of deliberate practice a day, in sessions of around an hour (Ericsson, Krampe & Tesch-Römer, 1993) |
| Sleep | 7 hours or more | Consensus recommendation for adults (Watson et al., 2015) |
| Rest | One full day a week | Keeps the plan repeatable for years |

The earlier version of this plan called for 100-hour weeks. That figure contradicted the research the plan itself cited and has been removed.

## Quarters

Each quarter is 12 weeks: 11 weeks of study and one assessment week. Hours are per week. The program runs for ten quarters, a little over two years and three months.

| Course | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 | Q9 | Q10 | Total |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `CLD-502` AWS | 5 | 10 |  |  |  |  |  |  |  |  | 180 |
| `PLT-501` Terraform and Kubernetes | 16 | 4 |  |  |  |  |  |  |  |  | 240 |
| `ALG-601` Algorithms | 7 | 7 |  | 11 |  |  |  |  |  |  | 300 |
| `SYS-601` System design | 7 | 4.5 |  | 6 |  |  |  |  |  |  | 210 |
| `GER-402` German | 8 | 9 | 8 | 10 | 10 | 10 | 10 | 10 |  |  | 900 |
| `DBS-701` Databases |  | 4 | 10 | 11 |  |  |  |  |  |  | 300 |
| `MUS-101` Piano | 1.25 | 1.25 | 1.25 |  |  |  |  |  |  |  | 45 |
| `FIN-501` Excel modeling |  | 5 |  |  |  |  |  |  |  |  | 60 |
| `FIN-502` Finance & Investment |  |  | 25 |  |  |  |  |  |  |  | 300 |
| `LNX-601` Linux systems |  |  |  | 6.5 | 8.5 |  |  |  |  |  | 180 |
| `MTH-501` Mathematics |  |  |  |  | 12.5 | 12.5 |  |  |  |  | 300 |
| `SEC-701` Cluster security and networking |  |  |  |  | 12.5 | 10 |  |  |  |  | 270 |
| `SIL-701` Systems and compilers |  |  |  |  |  | 12 | 8 |  |  |  | 240 |
| `THY-801` Theory |  |  |  |  |  |  | 15 |  |  |  | 180 |
| `QNT-801` Quantitative methods |  |  |  |  |  |  |  | 15 |  |  | 180 |
| `ACC-801` Accelerators |  |  |  |  |  |  |  | 10 | 5 |  | 180 |
| `RES-901` Research |  |  |  |  |  |  |  | 4 | 16 |  | 240 |
| `MAN-401` Mandarin |  |  |  |  |  |  | 11.5 | 5.5 | 23 |  | 480 |
| `STO-601` Stochastic calculus |  |  |  |  |  |  |  |  |  | 20 | 240 |
| **Study hours per week** | **44.25** | **44.75** | **44.25** | **44.5** | **43.5** | **44.5** | **44.5** | **44.5** | **44** | **20** | **5,025** |

Quarters 1 to 9 run close to the cap. In quarters 1 to 6 that is the cost of adding the platform track without dropping anything: `PLT-501` takes 16 hours a week in quarter 1, `DBS-701` moves back a quarter to make room, and `CLD-502` is split so that SAA-C03 falls in week 3 and SAP-C02 at the end of quarter 2. In quarters 7 to 9 `MAN-401` takes the hours that were free. It is the first to give way if the research paper or the rented-hardware sprint of `ACC-801` needs more in quarter 9; Mandarin goes on after the program and its defences can wait. Quarter 10 holds `STO-601` alone at 20 hours a week, because no earlier quarter had room; the slack is there for anything that slipped.

**The first twelve weeks.** The quarter table gives averages; inside quarter 1 the hours are front-loaded by exam. Weeks 1 to 3: `CLD-502` takes about 12 hours a week and SAA-C03 is sat in week 3. Weeks 4 and 5: `PLT-501` takes the freed hours and Terraform Associate is sat in week 5. Weeks 6 to 11: the cluster, the operator and CKA, which is sat in week 11 after both simulator sessions. A fail moves the next exam back; it does not move the cap.

If a core course an elective builds on has no result when the elective is due to open, the core course takes those hours first and the elective moves back.

Job applications and interviews run alongside (see `40_CAREER_WARROOM/` in the parent workspace). In a week with interviews, interview preparation replaces `ALG-601` and `SYS-601` hours one for one; the cap does not move.

### Quarter milestones

| Quarter | Outside results due | Internal checkpoints |
| :--- | :--- | :--- |
| **1** | AWS SAA-C03 (week 3), Terraform Associate (week 5), CKA (week 11), first 5 rated Codeforces contests | The platform built and game days 1 to 3 run, 6 design documents, 1 failure lab, German level check at B1 |
| **2** | AWS SAP-C02 (week 12), 10 rated Codeforces contests, Gossip Glomers passing in CI, 3 recorded design defences, 4 recorded Excel builds, the platform's five game days published and its recorded defence | Engine write-ahead log passing its first crash test, first German level check at B2 |
| **3** | CFA Level I (next exam window after week 12), piano recording | Engine LSM-tree and simulation tests in CI, two CFA mocks at 70%, two German level checks at B2 at 75% |
| **4** | Codeforces rating bar (20 contests), algorithms exam paper, the 90-day service report, distributed systems exam paper, Elle check passing in CI, two database engine defences and the databases exam paper, LFCS, first comprehensive defence | Service live before the quarter starts, the tuned host building from one command |
| **5** | CKNE, the host benchmark report and its recorded defence | Three Exam P practice papers at 75%, default-deny policy in every namespace of the cluster |
| **6** | SOA Exam P at a test centre, linear algebra exam paper, CKS, the attack log and its recorded defence | rCore labs passing in CI, German level checks at C1, 100 hours of logged speaking |
| **7** | Operating systems exam paper and lab suites, theory exam paper and proof portfolio | Two practice C2 papers at 60%, Mandarin tone test at 90% |
| **8** | Replication repository and leaderboard result, four German defences at C2, second comprehensive defence | Research proposal, the GPU kernel passing its reference test, the fabric lab with its six faults |
| **9** | Research preprint and defence, the serving benchmark with its postmortem and the accelerator defence, two Mandarin defences | Artifact reproducing every figure from one command |
| **10** | Stochastic calculus exam paper, the Green Book sitting | A timed midterm at 75%, two practice sets of 12 problems at 9 or better |

## Reading inside the quarters

Every core source is placed in a quarter and its units in a teaching week: [`reading/PLAN.md`](reading/PLAN.md). The hours are part of each course's weekly hours above, not on top of them, and no unit is planned for assessment week. `make week` lists the units planned for the current week that are still unread and the second sittings that have come due.

A unit takes its stated hours, which include the two questions before reading, the worked and faded problems and the sitting itself. A sitting is deep work; a second sitting is usually 30 to 40 minutes.

## A normal day

Six days a week. Times are a default and can shift; the block lengths are what matter.

| Block | Length | What goes here |
| :--- | :---: | :--- |
| Review | 20 min | Due cards (`make review`), before anything else |
| Deep work 1 | 2 h | The hardest new material of the day: unseen problems, new AWS domains, engine design |
| Deep work 2 | 2 h | Second demanding block, different course from the first |
| Practice | 2 to 3 h | Labs, German output, upsolving, coding against tests |
| Piano | 15 min | `MUS-101` daily session, quarters 1 to 3 |
| Ear and voice | 15 min | `MAN-401` tone and shadowing drill, quarters 7 to 9 |
| Close | 15 min | Log the sessions, update error logs, write tomorrow's first task |

Two different courses in the deep-work blocks each day is deliberate: mixing topics makes practice feel harder and improves later test performance (Rohrer, Dedrick & Stershic, 2015). The planner in `scripts/gym_telemetry.py` reports how evenly the week's hours were spread.

## Assessment week (week 12 of each quarter)

No new material. The week holds: one full timed mock per active course, every open error-log item re-tested, the quarter review written in [`00_STUDY_RECORD.md`](00_STUDY_RECORD.md), and the next quarter's weekly hours adjusted to what the logged hours and scores actually were.

## When the plan slips

A missed week is recorded as a missed week. Hours are not made up by exceeding the cap; the quarter's milestones move instead and the move is noted in the review log. If logged hours run below 60% of plan for three weeks in a row, the weekly review must name the cause and cut scope, starting with the lowest-priority course.
