# Study Record

**Student:** Kartik
**Program:** Zauberstern University (independent study, unaccredited)

The live numbers (hours, scores, units earned) are generated from the ledger and shown in [`README.md`](README.md) and on the dashboard. This page holds the two things that are written by hand: results with their links, and the weekly review.

## Results

Only outside results go here. Each row needs a link that a stranger can open, and the same link in [`ledger/external_proofs.json`](ledger/external_proofs.json).

| Date | Course | Result | Decided by | Link |
| :--- | :--- | :--- | :--- | :--- |
| | | *No results yet.* | | |

## Weekly review

Fifteen minutes on Sunday evening. Planned and logged hours come from `make week`.

| Week of | Planned h | Logged h | Scores this week | What went wrong | One change for next week |
| :--- | :---: | :---: | :--- | :--- | :--- |
| | | | | | |

## Quarter reviews

Written in assessment week. Three questions: which pass bars were met, which hour budgets were wrong and by how much, and what changes in the next quarter's weekly plan.

| Quarter | Bars met | Budget corrections | Plan changes |
| :--- | :--- | :--- | :--- |
| | | | |

## Changes to requirements

Any change to a pass bar, an hour budget or the weekly cap is listed here with its reason.

| Date | Change | Reason |
| :--- | :--- | :--- |
| 2026-12-29 | Units redefined as 30 hours of workload; total changed from "108 credits" to 78.5 units (50.5 core), later 98.5 (70.5 core) with German at 900 hours | The old figure matched no standard; the new one follows the ECTS workload convention |
| 2026-12-29 | Units are earned on outside results only, not on logged hours | Hours are self-reported |
| 2026-12-29 | Weekly cap set to 45 hours; 100-hour weeks removed | Conflicted with the research cited in the plan |
| 2026-12-29 | `ALG-601` bar changed from Codeforces 1900 to 1400 after 10 rated contests; budget 100 to 180 hours | 1900 is not reachable in the budget; see the course page |
| 2026-12-29 | `GER-402` target set to C2 in all four skills with no certificate goal; budget 900 hours over eight quarters; core total is now 70.5 units | The aim is fluency, and 120 hours for A2 to C2 contradicted Goethe-Institut guidance |
| 2026-12-29 | `DBS-701` bar changed from 5 merged pull requests, a TLA+ proof and a launch to 2 merged pull requests and a tested engine; budget 200 to 300 hours | Scope did not fit the hours |
| 2026-12-29 | `DBS-701` and `RES-901` no longer need merged upstream pull requests or peer review; each is passed with a public artifact and recorded defences. Upstream contributions and a venue submission are stretch goals | A pass must not depend on another person saying yes |
| 2026-12-29 | Every course in tier A2 or B needs a recorded defence on beacon-picked material; `SYS-601` mock interviews with human interviewers replaced by three such defences | The program is run by one person with AI tools and must not depend on recruiting anyone |
| 2026-12-29 | `CLD-502` bar is the AWS pass mark; the 800-point and 90% targets are now readiness checks | The exam board sets the pass mark |
| 2026-12-29 | Star counts, follower counts and offer levels removed from all targets | Not under the student's control and not a measure of skill |
| 2026-12-29 | The four advanced electives are scheduled in quarters 5 to 8; the rule that an elective opens only after core results is replaced by "the core course takes the hours first" | A benchmark found 2,100 capped hours unused in quarters 4 to 8 while the hardest content was unscheduled |
| 2026-12-29 | Every recorded defence is closed with a verdict and a score against a published pass mark; failed and abandoned defences are counted on the dashboard | A defence with no pass mark could not be failed |
| 2026-12-29 | `ALG-601`, `SYS-601`, `DBS-701`, `SIL-701`, `THY-801` and `MTH-501` each add one past exam from a public university course, beacon-picked, closed-book on camera, 70% to pass | The questions and marking scheme are written by an outside faculty |
| 2026-12-29 | New course `MTH-501` (300 hours, quarters 4 and 5): SOA Exam P at a test centre and a linear algebra paper | Every comparator programme has a mathematics foundation; this adds a third proctored body |
| 2026-12-29 | `SYS-601`: one self-designed lab replaced by the six Gossip Glomers challenges under the Maelstrom checker; one service run in public for 90 days added; budget 150 to 210 hours. `DBS-701`: Elle check added to the bar. `QNT-801`: a top-20% finish on a public leaderboard added | Public checkers and elapsed time in place of self-designed checks |
| 2026-12-29 | `ALG-601` bar raised from 1400 after 10 contests to 1600 after 20; budget 180 to 300 hours | 1400 was the entry of the Specialist band, too low for the course ranked first |
| 2026-12-29 | `GER-402`: reading and listening are marked against keyed C2 model papers at 60%; writing and speaking are scored by two AI models run separately. The repeat a year later stays a stretch goal | As countable as the no-certificate rule allows; moving the repeat into the bar would push the result a year past quarter 8 |
| 2026-12-29 | A comprehensive defence across three passed courses is held in quarters 4 and 8 | Tests retention at a delay |
| 2026-12-30 | Reading is now tracked by unit. Each core source in `literature/` is split into units with a closed-book test: 80% to pass, and a second sitting on the other form at least 7 days later to count as retained. Reading hours are set per course inside its existing budget (`literature_rule.reading_hours`: from 9 h for `MUS-101` to 300 h for `GER-402`, never more than half a course). No pass bar, course budget or weekly cap changed; reading units are preparation and are not part of any course's pass bar | An audit (`research/literature_mastery_audit.md`) found that no listed source had a stated test of having been read, six courses had no reading guide, and two courses listed more books than their hours could hold |
| 2026-12-29 | Totals are now 13 courses, 114.5 units, 3,435 hours (core 76.5 units). The program's share of a degree, its share of proctored hours and its failures are shown on the dashboard | The benchmark in `research/curriculum_benchmark.md` |
| 2026-12-30 | New platform track of four courses: `PLT-501` (Terraform Associate, CKA and a platform with five game days), `LNX-601` (LFCS and a tuned host with a benchmark), `SEC-701` (CKS, CKNE and a zero-trust cluster with eight attacks) and `ACC-801` (a GPU kernel, a simulated fabric and a serving benchmark) | The owner's hiring and long-term goals: cloud, infrastructure as code and Kubernetes first, then Linux, security, networking and accelerators. Each exam is paired with a project that is broken on purpose, because a working demo is no longer evidence |
| 2026-12-30 | New evidence tier A1R for exams proctored remotely; such a course also needs a recorded defence | The Linux Foundation and HashiCorp exams have no test-centre sitting, and calling them A1 would overstate them |
| 2026-12-30 | The program now runs nine quarters. `PLT-501` takes 16 hours a week in quarter 1; `CLD-502` is split (SAA-C03 in week 3, SAP-C02 in quarter 2); `DBS-701` moves to quarters 2 to 4; `MTH-501` to 5 and 6; the electives to 6 to 9. No pass bar of an existing course changed | To sit SAA-C03, Terraform Associate and CKA inside the first twelve weeks without breaking the weekly cap |
| 2026-12-30 | Totals are now 17 courses, 143.5 units, 4,305 hours (core 76.5, platform 29). Laureate needs 17 results; the seal has four bolts for the platform courses; new honour Bedrock | The platform track |
| 2026-12-30 | New course `MAN-401`, Mandarin: 480 hours in quarters 7 to 9, speaking and listening only, passed with two recorded defences. `GER-402` keeps its hours, its bar and its place; only its title changed, to German | The owner wants to become conversationally fluent in Mandarin beside German. Quarters 7 to 9 were the only ones with free hours under the cap |
| 2026-12-30 | Totals are now 18 courses, 159.5 units, 4,785 hours. Laureate needs 18 results; the seal and the star have a crescent for Mandarin | The Mandarin course |
| 2026-12-30 | New course `STO-601`, Stochastic Calculus & Quant Problem Solving: 240 hours in a new quarter 10, passed with a past final and 12 problems from the Green Book, both beacon-picked. No other course changed | The owner asked for it at the centre of the star, beside the mathematics foundation. Quarters 1 to 9 had 75 free hours between them |
| 2026-12-30 | Totals are now 19 courses, 167.5 units, 5,025 hours. Laureate needs 19 results; the star and the seal have a ring round the centre | The stochastic calculus course |
