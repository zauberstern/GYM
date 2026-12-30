# 50_MASTERY_AND_LIFESTYLE: Zauberstern University

Kartik's self-directed study program. Nineteen courses, a session log, a card scheduler and a generated public record. It is not an accredited institution and awards no degree; say so whenever the program is described to anyone.

This folder is its own git repository (`zauberstern/GYM`, public, GitHub Pages from `docs/`). Nothing private belongs in it.

## Read first

- [`00_START_HERE.md`](00_START_HERE.md): the first week, and the rule against changing the system during the first 14 days
- [`program.json`](program.json): the single source for course names, hours, units, pass bars and weekly hours. Change numbers here and nowhere else
- [`00_REQUIREMENTS.md`](00_REQUIREMENTS.md), [`00_SCHEDULE.md`](00_SCHEDULE.md), [`00_METHODS.md`](00_METHODS.md), [`00_VERIFICATION.md`](00_VERIFICATION.md), [`00_STUDY_RECORD.md`](00_STUDY_RECORD.md), [`00_PROGRAM.md`](00_PROGRAM.md)
- [`handbook/`](handbook/): seven PDFs ([program guide](handbook/01_program_guide.pdf), [study record](handbook/02_study_record.pdf), [assessment guide](handbook/03_assessment_guide.pdf), [methods and verification](handbook/04_methods_and_verification.pdf), [advanced courses](handbook/05_advanced_courses.pdf), [problem sets](handbook/06_problem_sets.pdf), [answer keys](handbook/07_answer_keys.pdf))
- [`literature/`](literature/README.md): the source register, one JSON file per course. Every book, paper and course the program names is listed there as core, reference or set aside; each core source is split into units with original problems and keys. [`reading/`](reading/README.md) is generated from it

## Courses, in priority order

| Priority | Code | Course | Folder |
| :-: | :--- | :--- | :--- |
| 1 | `ALG-601` | Algorithms & Problem Solving | [`07_algorithmic_thinker/`](07_algorithmic_thinker/README.md) |
| 1 | `SYS-601` | Distributed Systems & System Design | [`05_system_design_and_eng/`](05_system_design_and_eng/README.md) |
| 1 | `PLT-501` | Platform Engineering (quarter 1 with `CLD-502`: SAA-C03, Terraform Associate and CKA inside twelve weeks) | [`13_platform_engineering/`](13_platform_engineering/README.md) |
| 2 | `CLD-502` | Cloud Architecture | [`02_aws_solutions_architect/`](02_aws_solutions_architect/README.md) |
| 3 | `GER-402` | German | [`03_deutsch_c2/`](03_deutsch_c2/README.md) |
| 4 | `DBS-701` | Database Systems | [`06_dbms_and_oss_creator/`](06_dbms_and_oss_creator/README.md) |
| 5 | `FIN-501` | Financial Modeling | [`excel-portfolio/`](excel-portfolio/README.md) |
| 5 | `MUS-101` | Piano | [`04_piano_beginner/`](04_piano_beginner/README.md) |
| 6 | `FIN-502` | Finance & Investment | [`01_cfa_level_1/`](01_cfa_level_1/README.md) |
| 4 | `LNX-601` | Linux Systems & the Hardware Boundary (quarters 4 and 5) | [`14_linux_systems/`](14_linux_systems/README.md) |
| 5 | `SEC-701` | Cluster Security & Networking (quarters 5 and 6) | [`15_cluster_security_and_networking/`](15_cluster_security_and_networking/README.md) |
| 6 | `MTH-501` | Probability, Linear Algebra & Discrete Mathematics (quarters 5 and 6) | [`12_mathematics_foundation/`](12_mathematics_foundation/README.md) |
| 7 | `SIL-701`, `THY-801`, `QNT-801` | Advanced electives, quarters 6 to 8 | [`08_…`](08_os_compilers_and_silicon/README.md), [`09_…`](09_theory_crypto_and_quantum/README.md), [`10_…`](10_stochastic_ml_rl_and_quant/README.md) |
| 7 | `ACC-801` | Parallel Computing & Accelerators (quarters 8 and 9) | [`16_accelerated_computing/`](16_accelerated_computing/README.md) |
| 7 | `MAN-401` | Mandarin, speaking and listening only (quarters 7 to 9; separate from German, no characters) | [`17_mandarin/`](17_mandarin/README.md) |
| 7 | `STO-601` | Stochastic Calculus & Quant Problem Solving (quarter 10; Shreve and Zhou's Green Book) | [`18_stochastic_calculus/`](18_stochastic_calculus/README.md) |
| 8 | `RES-901` | Independent Research Project, quarters 8 and 9 | [`11_independent_research/`](11_independent_research/README.md) |

## Rules an agent must keep

1. **Units come only from outside results.** A course is marked `passed` in [`ledger/external_proofs.json`](ledger/external_proofs.json) only with a public https link and a date. Never mark one on the strength of logged hours, a mock score or an AI-run mock interview.
2. **Never write to the session log by hand.** Use `make log`, `make live`, `make score`, `make review` or `scripts/gym_watch.py`. Never log a session the student did not do.
3. **Generated files are not edited.** `README.md`, `docs/index.html`, `docs/record.html`, `assets/status/`, `assets/identity/`, `handbook/courses.tex`, `handbook/reading_sets.tex`, `handbook/reading_keys.tex` and everything under `reading/` are built by scripts. To change a reading unit or a problem, edit `literature/CODE.json` and run `make reading-build`. Run `make dashboard` (and `make pdfs` after changing `program.json` or the handbook).
4. **A changed pass bar is registered first.** Run `python3 scripts/gym_commit.py target`, then edit `program.json` and the matching row in `00_REQUIREMENTS.md`, and add a line to the change log in `00_STUDY_RECORD.md`. Every exam is registered with `make booking` before it is sat and closed with `make outcome`, pass or fail.
5. **Solo by design.** One person and AI tools. Never propose a pass bar that needs another person to say yes (examiners, interviewers, readers, maintainers, reviewers). Tier A1R, A2 and B courses are passed with recorded defences, each closed with a verdict against the pass mark in `program.json` (`defence_rule.pass_criteria`): `python3 scripts/gym_commit.py defence-open --course CODE`, then `defence-close --verdict pass|fail --score "..."`. A failed defence is registered and published like a passed one. Never lower a pass mark or a bar to fit a result. German has no certificate goal; the target is C2 in all four skills. Mandarin is spoken only: never add characters, reading or writing to it, and never take its hours from German.
5b. **Platform projects live in their own repositories.** `PLT-501`, `LNX-601`, `SEC-701` and `ACC-801` each have a `PROJECT.md` here that states what is built and measured. The code is never nested in this repository; register each repository in the parent workspace's `20_VENTURES_AND_GITHUB/portfolio_registry.yaml`. A project counts only with the raw output of its failure or attack runs published.
5a. **Workload limits are part of the plan.** 45 hours a week, 4 hours of deep work a day. Do not propose schedules that exceed them.
6. **Ceremony, plainly.** The arms, seal, crests, ranks, XP and honours are wanted features (see `00_IDENTITY.md`). They are computed from the ledger; never award or adjust them by hand, and never present them as evidence. No invented Latin or Greek and no faculty personas. Cite real courses and books by their real names.
6a. **Reading is mastered, not logged.** A unit counts only after a closed-book sitting at 80% (`make sit UNIT=...`), and as retained only after a second sitting on the other form at least 7 days later. Never record a sitting the student did not sit, never show the answer key before a sitting, and never reproduce a textbook's exercises or solutions in `literature/`: write original problems and point to exercise numbers in the named edition. After changing any problem or key, run `make syllabus` so the new set is on the commitment register before it is sat. Reading hours sit inside each course's existing budget (`literature_rule.reading_hours` in `program.json`).
7. **House checks.** No em dashes in tracked text files, no private names, no third-party PDFs or books. `make audit` enforces these.

## Commands

```bash
make audit       # tests, log verification, record audit, generated pages up to date
make week        # this week's logged hours against the plan
make review      # spaced review of due cards
make reading     # every core source: units passed, retained and due
make sit UNIT=DBS-701/petrov/u01   # a timed closed-book sitting; the beacon picks the form
make mixed COURSE=DBS-701          # six problems drawn across the units already passed
make reading-build                 # rebuild reading/ and the problem-set volumes from literature/
make log COURSE=CLD-502 MINUTES=50 ARTIFACT="VPC lab 3"
make score COURSE=CLD-502 SCORE=47 MAX=65 SOURCE="Practice exam 1"
make dashboard   # rebuild README.md, the two site pages and status images
make pdfs        # rebuild the handbook PDFs (needs tectonic; fonts are bundled)
make verify-external   # re-check timestamps, archives and results with outside servers
make booking COURSE=CLD-502 WHAT="AWS SAA-C03, test centre" DUE=2027-03-14
```
