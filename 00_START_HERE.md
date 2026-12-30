# Start Here

The session log is empty. Until it has entries, the plan is only a plan, and the most useful thing to do with this repository is to study and log it.

## Rule for the first two weeks

No new folders, no re-planning and no changes to the handbook until 14 days of sessions are logged. Corrections to facts are fine. If the plan seems wrong, write the objection in the weekly review and act on it in week 3.

## Day 1

Four sessions, about six hours in total. Log each one as you finish it.

- [ ] **`CLD-502`, 2 h.** Open [`02_aws_solutions_architect/plan/MASTER_CHECKLIST.md`](02_aws_solutions_architect/plan/MASTER_CHECKLIST.md), do Day 1, and build lab `L01` from [`labs/LAB_CHECKLIST.md`](02_aws_solutions_architect/labs/LAB_CHECKLIST.md).
- [ ] **`ALG-601`, 90 min.** One timed diagnostic set, no hints for the first 20 minutes of each problem. Write each miss into [`07_algorithmic_thinker/03_recitations/INVARIANT_AND_ERROR_LOG.md`](07_algorithmic_thinker/03_recitations/INVARIANT_AND_ERROR_LOG.md). Register a Codeforces handle if there is none.
- [ ] **`GER-402`, 1 h.** One closed-book formal email of 150 words: task W1 in [`03_deutsch_c2/04_assignments/WORKPLACE_SIMULATIONS.md`](03_deutsch_c2/04_assignments/WORKPLACE_SIMULATIONS.md). Correct it afterwards and add the errors as cards.
- [ ] **`PLT-501`, 1 h.** Create the platform repository outside this workspace, set an AWS budget alarm, and write the `bootstrap` module: the state bucket with its native lock file. Read [`13_platform_engineering/PROJECT.md`](13_platform_engineering/PROJECT.md) first, and register the repository as a deliverable with `python3 scripts/gym_commit.py deliverable`.
- [ ] **`MUS-101`, 15 min.** First session from [`04_piano_beginner/03_recitations/DAILY_5_5_5_DRILLS.md`](04_piano_beginner/03_recitations/DAILY_5_5_5_DRILLS.md).

## Logging

```bash
# a session with file tracing and an edit replay (preferred for anything you type; turn on autosave in your editor)
make trace COURSE=DBS-701 ARTIFACT="WAL record format" WATCH=path/to/file.rs

# the same without the replay: only sizes and hashes are stored
python3 scripts/gym_watch.py --course DBS-701 --artifact "WAL record format" --watch path/to/file.rs

# a session you time yourself
make log COURSE=CLD-502 MINUTES=120 ARTIFACT="Lab L01"

# a mock exam or practice score
make score COURSE=CLD-502 SCORE=46 MAX=65 SOURCE="Tutorials Dojo SAA set 1"

# today's due cards
make review

# a reading unit: read it from reading/, then sit its closed-book test (the tool times it and logs it)
make sit UNIT=CLD-502/saa_guide/u01

# which units are open, passed, or due for their second sitting
make reading

# the week so far against the plan
make week
```

## First week targets

| Course | By Sunday |
| :--- | :--- |
| `CLD-502` | Days 1 to 6 of the checklist, labs `L01` to `L03`, 60 practice questions with every miss in the error log |
| `ALG-601` | 12 problems, one rated or virtual Codeforces contest |
| `SYS-601` | Design document 1 and four timed whiteboard drills |
| `GER-402` | Three written tasks, 60 cards reviewed, one 20-minute speaking recording |
| `PLT-501` | The `bootstrap` and `network` modules applying cleanly in an empty account, and `make down` removing everything billable |
| `MUS-101` | Six sessions |
| All | The first row of the weekly review in [`00_STUDY_RECORD.md`](00_STUDY_RECORD.md) |
