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

Each quarter is 12 weeks: 11 weeks of study and one assessment week. Hours are per week. The program runs for eight quarters, about two years.

| Course | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 | Total |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `CLD-502` AWS | 15 |  |  |  |  |  |  |  | 180 |
| `ALG-601` Algorithms | 8 | 7 |  | 10 |  |  |  |  | 300 |
| `SYS-601` System design | 8 | 4.5 |  | 5 |  |  |  |  | 210 |
| `GER-402` German | 8 | 9 | 8 | 10 | 10 | 10 | 10 | 10 | 900 |
| `DBS-701` Databases | 4 | 14 | 7 |  |  |  |  |  | 300 |
| `MUS-101` Piano | 1.25 | 1.25 | 1.25 |  |  |  |  |  | 45 |
| `FIN-501` Excel modeling |  | 5 |  |  |  |  |  |  | 60 |
| `FIN-502` CFA Level I |  |  | 25 |  |  |  |  |  | 300 |
| `MTH-501` Mathematics |  |  |  | 12.5 | 12.5 |  |  |  | 300 |
| `SIL-701` Systems and compilers |  |  |  |  | 12 | 8 |  |  | 240 |
| `THY-801` Theory |  |  |  |  |  | 15 |  |  | 180 |
| `QNT-801` Quantitative methods |  |  |  |  |  |  | 15 |  | 180 |
| `RES-901` Research |  |  |  |  |  |  | 6 | 14 | 240 |
| **Study hours per week** | **44.25** | **40.75** | **41.25** | **37.5** | **34.5** | **33** | **31** | **24** | **3,435** |

The first three quarters are the heavy ones. Quarters 4 to 8 used to hold German alone at 10 hours a week; they now carry the mathematics foundation, the four electives, the second half of `ALG-601` and the 90-day service for `SYS-601`. Every quarter stays under the cap, and quarter 8 is kept lighter for the German defences and the second comprehensive defence.

If a core course an elective builds on has no result when the elective is due to open, the core course takes those hours first and the elective moves back.

Job applications and interviews run alongside (see `40_CAREER_WARROOM/` in the parent workspace). In a week with interviews, interview preparation replaces `ALG-601` and `SYS-601` hours one for one; the cap does not move.

### Quarter milestones

| Quarter | Outside results due | Internal checkpoints |
| :--- | :--- | :--- |
| **1** | AWS SAA-C03 (week 6), AWS SAP-C02 (week 12), first 5 rated Codeforces contests | 6 design documents, 1 failure lab, German level check at B1, engine write-ahead log passing its first crash test |
| **2** | 10 rated Codeforces contests, Gossip Glomers passing in CI, 3 recorded design defences, 4 recorded Excel builds | Engine write-ahead log and LSM-tree passing crash tests, first German level check at B2 |
| **3** | Elle check passing in CI, two database engine defences and the databases exam paper, piano recording, CFA Level I (next exam window after week 12) | Engine CI with simulation tests, two CFA mocks at 70%, two German level checks at B2 at 75% |
| **4** | Codeforces rating bar (20 contests), algorithms exam paper, the 90-day service report, distributed systems exam paper, first comprehensive defence | Three Exam P practice papers at 75%, service live by week 1 |
| **5** | SOA Exam P at a test centre, linear algebra exam paper | rCore labs passing in CI |
| **6** | Operating systems exam paper and lab suites, theory exam paper and proof portfolio | German level checks at C1, 100 hours of logged speaking |
| **7** | Replication repository and leaderboard result | Research proposal, artifact skeleton reproducing its first figure |
| **8** | Research preprint and defence, four German defences at C2, second comprehensive defence | Two practice C2 papers at 60% before the German defences |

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
| Piano | 15 min | `MUS-101` daily session |
| Close | 15 min | Log the sessions, update error logs, write tomorrow's first task |

Two different courses in the deep-work blocks each day is deliberate: mixing topics makes practice feel harder and improves later test performance (Rohrer, Dedrick & Stershic, 2015). The planner in `scripts/gym_telemetry.py` reports how evenly the week's hours were spread.

## Assessment week (week 12 of each quarter)

No new material. The week holds: one full timed mock per active course, every open error-log item re-tested, the quarter review written in [`00_STUDY_RECORD.md`](00_STUDY_RECORD.md), and the next quarter's weekly hours adjusted to what the logged hours and scores actually were.

## When the plan slips

A missed week is recorded as a missed week. Hours are not made up by exceeding the cap; the quarter's milestones move instead and the move is noted in the review log. If logged hours run below 60% of plan for three weeks in a row, the weekly review must name the cause and cut scope, starting with the lowest-priority course.
