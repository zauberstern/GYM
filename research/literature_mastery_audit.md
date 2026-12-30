# Literature mastery audit

Date: 2026-12-30. Scope: every book, paper and public course the thirteen courses name, and whether the program can tell that any of it has been learned.

The question put to this audit was whether each piece of literature is being mastered rigorously, with exercises and problem sets built into the assignments and tied into the record and the game layer. The short answer for the program as it stood on 2026-12-29 is no. The session log is empty, so nothing has been read under the system yet; the finding is about the design, which had no way to say that a source had been read, let alone learned.

## 1. What was there before

Counted in the repository at commit `4554470`.

| Course | Reading guides in the repo | Questions in those guides | Review cards | Sources the course names | A stated test of having read a source |
| :--- | ---: | :--- | ---: | :--- | :--- |
| `ALG-601` | 2 | 1 to 2 recall questions each | 7 | 13 | none |
| `SYS-601` | 49 | 1 to 2 each | 57 | 56 | none |
| `CLD-502` | 17 | 1 to 2 each | 13 | 20 | none |
| `GER-402` | 62 | 1 to 2 each | 46 | 65 | none |
| `DBS-701` | 4 | 1 to 2 each | 13 | 27 | none |
| `FIN-501` | 9 | 1 to 2 each | 3 | 20 | none |
| `MUS-101` | 0 | none | 0 | 9 | none |
| `FIN-502` | 0 | none | 0 | 4 | none |
| `MTH-501` | 0 | none | 0 | 5 | none |
| `SIL-701` | 3 | 1 to 2 each | 5 | 21 | none |
| `THY-801` | 0 | none | 0 | 18 | none |
| `QNT-801` | 0 | none | 0 | 35 | none |
| `RES-901` | 0 | none | 0 | 7 | none |

## 2. Where the design was weak

1. **Nothing defined "read".** A source was a line in a README or a guide file. No unit boundaries, no hours, no test. The only trace reading could leave was minutes in the session log, and the program's own methods page says minutes are not the measure.
2. **The guides were outlines written from tables of contents.** They are honest about that ("pre-reading outlines"), and they are useful for orientation, but one or two recall questions per book is not an exercise set. There was no problem that needed the book to have been understood.
3. **Six courses had no reading guide at all**: `MUS-101`, `FIN-502`, `MTH-501`, `THY-801`, `QNT-801`, `RES-901`. Those six also had no review cards. Three of them are the hardest reading in the program.
4. **Two shelves did not fit their hours.** `SYS-601` listed 49 books against 210 course hours, of which most must go to labs and design documents. `GER-402` listed 62 items. Neither said which items mattered. Nearly half of the `SYS-601` shelf (PHP, front-end frameworks, data-engineering titles) does not serve its pass bar.
5. **The guide generator depended on local files.** `scripts/build_reading_guides.py` reads PDFs that are deliberately kept out of git, so nobody else could rebuild the guides and a course with no local file got nothing.
6. **Reading was invisible to the record.** No line in the session log, the dashboard, the audit or the handbook said which sources were done. `make week` could not say what to read.
7. **Cards came only from hand-written notes.** Nothing turned a missed question into a card, and a book could be finished without adding one.
8. **The game layer paid for time.** XP came from hours, card reviews, mocks and notes. A reader could earn rank by logging reading time without ever being tested on it.
9. **No delayed check.** A recorded defence tests a course once at the end. Nothing checked a chapter a week after it was read, which is when most forgetting shows.
10. **No link between reading and the pass bars.** The required defence parts (a past exam, a general examination, an artifact) did not say which sources prepare for which part.

What the old design did well, and what is kept: the guides themselves (each is now attached to its source in the register), the card scheduler, the hash-chained log with outside clocks, the beacon, and the rule that only outside results earn units.

## 3. What the research supports, and how far

Twenty-four papers were checked by DOI against Crossref and OpenAlex on 2026-12-30; all exist as cited and are listed in [`00_METHODS.md`](../00_METHODS.md). That check confirms the papers, not the summaries below, which are written from memory of them and were not re-read for this audit. Treat the direction of each finding as reliable and any implied size as unverified.

| Claim used here | Sources | Caveat |
| :--- | :--- | :--- |
| A required mastery level per unit raises end-of-course scores | Kulik, Kulik & Bangert-Drowns (1990) | Slavin (1987) found little effect on standardised tests; gains are larger on tests written by the course itself |
| Testing beats re-reading for later retention | Rowland (2014); Adesope, Trevisan & Sundararajan (2017); Karpicke & Blunt (2011) | Mostly laboratory or classroom studies with short texts |
| Transfer from a practice test to new questions is weaker than to the same questions | Pan & Rickard (2018); Barnett & Ceci (2002) | This is the reason for two forms per unit |
| Worked examples help novices; fading the steps helps the move to solving alone | Sweller & Cooper (1985); Renkl & Atkinson (2003); Atkinson, Renkl & Merrill (2003) | The benefit shrinks or reverses with expertise (Kalyuga et al., 2003) |
| Explaining a step to yourself improves learning from examples | Chi et al. (1989) | Small early study; the meta-analysis already cited in the methods page (Bisra et al., 2018) is the stronger source |
| Attempting questions before reading improves recall of the answers | Richland, Kornell & Kao (2009) | Shown for the questions asked, less clearly for the rest of the text |
| The best gap before a re-test grows with the retention interval | Cepeda et al. (2008) | A 7-day gap is a reasonable floor for retention over months, not an optimum |
| Mixed practice beats blocked practice on later tests | Brunmair & Richter (2019); Kornell & Bjork (2008) | The meta-analysis found the effect varies by material and can be absent for expository text |
| Feedback after a test is needed to fix errors | Butler & Roediger (2008) | |
| Overconfident self-marking ends study too early | Dunlosky & Rawson (2012) | |
| Recite-then-review beats rereading and note-taking for the time spent | McDaniel, Howard & Einstein (2009) | |
| Repeated relearning across sessions gives durable retention | Rawson, Dunlosky & Sciartelli (2013) | |
| Open-book and closed-book practice gave similar delayed results | Agarwal et al. (2008) | So the closed book is here mainly to make the mark honest |
| Game elements have small positive average effects | Sailer & Homner (2020) | High variance between studies |
| Tangible rewards for doing a task can reduce interest in it | Deci, Koestner & Ryan (1999) | The reason XP is paid for verified results and not for time or pages |
| Reading a paper in three passes | Keshav (2007) | Practitioner advice, not an experiment |

## 4. The twenty changes, ranked

Ranked by expected gain for the effort. Effort is the work to build, already spent; "running cost" is what it asks of the student. Every change is built for all thirteen courses unless its row says otherwise.

### 1. A source register with triage

- **What:** `literature/CODE.json` lists every source a course names and sorts it into `core`, `reference` or `out`, each with a reason. New files: `literature/*.json`, `literature/README.md`, `scripts/gym_literature.py`.
- **Gain:** The largest single one. It turns shelves into a reading list that fits.
- **Effort:** High (every source judged by hand). Running cost: none.
- **For:** One place to change a decision. Of 300 listed sources, 60 are core, 152 are reference and 88 are set aside.
- **Against:** Triage is judgement. A source marked `out` may be the one a later project needs; it stays listed so the choice can be reversed.
- **Evidence:** None from research; this is arithmetic on hours.

### 2. Units with hour budgets that fit the course

- **What:** Each core source is split into units of 2 to 15 hours with a pointer to chapters or sections. `program.json` gains `literature_rule.reading_hours` per course and a ceiling of half the course's hours. The audit fails if a course's units do not sum to its figure or do not fit its quarters.
- **Gain:** High. Reading can now be planned and finished.
- **Effort:** Medium. Running cost: none.
- **For:** No course budget, weekly cap or pass bar changes.
- **Against:** Unit hours are estimates and will be wrong for some units; they should be corrected from the first quarter's logs.
- **Evidence:** None needed.

### 3. A stated mastery test for every unit

- **What:** A unit is passed by a closed-book sitting of two problems and one explanation, 15 points, 12 to pass (`literature_rule.pass_pct` 80). States: new, attempted, passed, retained, reopened.
- **Gain:** High. This is the missing definition of "read".
- **Effort:** Medium. Running cost: about 30 to 45 minutes per unit, inside the unit's hours.
- **For:** A fixed criterion, announced before the outcome.
- **Against:** Self-marked. It cannot count as evidence for anyone else and the documents say so.
- **Evidence:** Kulik et al. (1990); Slavin (1987) as the dissent.

### 4. Original problem sets with keys, in two parallel forms

- **What:** Every unit carries form A and form B (two 5-point problems each) and an answer key. All problems are written for this program; none is copied from a book. Units also point to exercise numbers in the named edition for extra practice.
- **Gain:** High. This is the "ample exercises" the question asked about.
- **Effort:** Very high (the bulk of the work). Running cost: none beyond change 3.
- **For:** Two forms make an honest second test possible.
- **Against:** The problems were written by AI models and only spot-checked by a second pass. Numeric answers were computed by program where possible; proof and prose answers were checked by reasoning only. Expect a small number of wrong keys, and fix them through `make syllabus` so the change is on record.
- **Evidence:** Pan & Rickard (2018) on why the second test needs new items.

### 5. Sittings on the hash-chained log

- **What:** `make sit UNIT=...` times the sitting, fetches the beacon, shows one form, takes the marks and writes a line of kind `mastery` with the unit, form, score, missed parts and the hash of the problem set. `make sat` types in a paper sitting as self-reported. New file: `scripts/gym_reading.py`; `gym_tracker.py` and `gym_anchor.py` accept the new kind.
- **Gain:** High. Reading progress becomes part of the same record as everything else.
- **Effort:** Medium. Running cost: one command per sitting.
- **For:** No second ledger; the existing chain, clocks and audit cover it.
- **Against:** A new line kind in a chain that others may already parse.
- **Evidence:** None needed.

### 6. A second sitting a week later on the other form

- **What:** A unit is "retained" only when passed again at least 7 days later on the form not used for the pass. Failing the second sitting sends the unit back to attempted.
- **Gain:** High. It is the only check in the program that sits between the day of reading and the final defence.
- **Effort:** Low. Running cost: one more sitting per unit.
- **For:** Catches the units that were understood on the day and gone a week later.
- **Against:** Seven days is a floor chosen for a quarter-long course, not a tested optimum.
- **Evidence:** Cepeda et al. (2008); Rawson et al. (2013).

### 7. Cards from every unit

- **What:** The two questions asked before reading are added to the card deck when the unit is first sat.
- **Gain:** Medium to high. Six courses had no cards; every course now gets at least two per unit.
- **Effort:** Low. Running cost: review time, already budgeted as daily review.
- **For:** Uses the scheduler that already exists.
- **Against:** Two cards per unit is thin for fact-heavy courses (`FIN-502`, `CLD-502`); the student's own notes still have to supply the rest.
- **Evidence:** Roediger & Karpicke (2006), already in the methods page.

### 8. Missed problems become cards

- **What:** Any problem or explanation that lost marks in a sitting is added to the deck with its key.
- **Gain:** Medium. Review time goes where the errors were.
- **Effort:** Low. Running cost: none.
- **For:** Only the form that was sat is exposed, so the other form stays unseen for the re-test.
- **Against:** A whole problem is a long card. Some will need splitting by hand.
- **Evidence:** Butler & Roediger (2008).

### 9. Worked, then faded, then alone

- **What:** Each unit has one fully worked problem and one with the last steps left for the reader, before the test forms.
- **Gain:** Medium, highest in the mathematics-heavy courses.
- **Effort:** High (part of the authoring). Running cost: inside the unit's hours.
- **For:** A ladder from reading to solving.
- **Against:** Wasted on material the student already knows; the methods page says when to skip them.
- **Evidence:** Sweller & Cooper (1985); Renkl & Atkinson (2003); Atkinson et al. (2003); Kalyuga et al. (2003).

### 10. Two questions before the reading

- **What:** Each assignment sheet opens with two questions to attempt before the book is opened.
- **Gain:** Medium. Cheap.
- **Effort:** Low. Running cost: five minutes per unit.
- **For:** Gives the reading a purpose.
- **Against:** The benefit is clearest for the questions asked, not the whole chapter.
- **Evidence:** Richland et al. (2009); Kornell, Hays & Bjork (2009), already cited.

### 11. An explanation marked on five stated points

- **What:** Each sitting ends with an explanation in the student's own words, marked one point for each of five key points in the key.
- **Gain:** Medium. It is the part of a sitting that problems with numeric answers do not reach.
- **Effort:** Medium. Running cost: inside the sitting.
- **For:** Feeds the recorded defences, where explaining is what is asked.
- **Against:** The loosest part to self-mark.
- **Evidence:** Chi et al. (1989); Bisra et al. (2018).

### 12. Mixed sets across passed units

- **What:** `make mixed COURSE=...` draws six problems across all passed units of a course, in an order fixed by the beacon, alternating units.
- **Gain:** Medium. Tests choosing the method, not just applying it.
- **Effort:** Low. Running cost: one set every week or two per active course.
- **For:** Reuses the existing bank.
- **Against:** It draws from both forms, so a mixed set can expose a problem later met in a second sitting. Sit the second sitting before the unit enters many mixed sets.
- **Evidence:** Brunmair & Richter (2019); Rohrer & Taylor (2007), already cited.

### 13. A prediction before each sitting

- **What:** `make sit` asks for an expected score before it shows the problems. The report compares predicted with actual marks.
- **Gain:** Low to medium. Shows whether the student's sense of knowing a chapter can be trusted.
- **Effort:** Low. Running cost: seconds.
- **For:** Costs nothing.
- **Against:** Needs 20 or more sittings to say anything.
- **Evidence:** Dunlosky & Rawson (2012); Koriat & Bjork (2005), already cited.

### 14. Printable problem sets and keys

- **What:** Handbook volumes 6 (`handbook/06_problem_sets.pdf`) and 7 (`handbook/07_answer_keys.pdf`), generated from the register by `scripts/build_reading.py`.
- **Gain:** Medium. A closed-book sitting is easier on paper, away from the screen that holds the key.
- **Effort:** Medium. Running cost: none.
- **For:** The keys are a separate volume.
- **Against:** Both volumes are long.
- **Evidence:** None needed.

### 15. Assignment sheets for all thirteen courses, generated from the register

- **What:** `reading/CODE/` holds one page per source with its units, plus separate test and key pages; `reading/README.md` indexes them. Built from JSON alone, so no local PDF is needed and nothing is typed twice. The old guides stay where they are and are linked from their source.
- **Gain:** Medium. Closes the six-course gap.
- **Effort:** Medium. Running cost: none.
- **For:** Anyone can rebuild them.
- **Against:** Generated Markdown is plain.
- **Evidence:** None needed.

### 16. XP and honours for verified reading only

- **What:** `program.json` `standing.xp` gains `per_unit_passed` (15), `per_unit_retained` (25) and `per_mixed_set` (10), and six honours: Closed Book, Came Back, Mixed Bag, Well Judged, Cover to Cover, Full Shelf. A sitting pays only if the tool timed it, outside clocks bracket it, and its problem set was on the commitment register beforehand. A unit pays once.
- **Gain:** Medium. The game layer now points at passing tests.
- **Effort:** Low. Running cost: none.
- **For:** Cannot be farmed by logging time, re-sitting, typing in results, or editing a key afterwards.
- **Against:** It still rewards a self-marked result. The rates are small beside an outside result for that reason.
- **Evidence:** Sailer & Homner (2020); Deci et al. (1999).

### 17. Reading on the dashboard and in the reports

- **What:** A reading section in `README.md` and `docs/index.html`; a reading line in `make report` and `make audit`; `make reading` for the full table.
- **Gain:** Low to medium.
- **Effort:** Low. Running cost: none.
- **For:** Progress is visible where the rest of the record is.
- **Against:** One more panel on a long page.
- **Evidence:** None needed.

### 18. Audit rules and tests

- **What:** `make audit` fails on a core source without units, a unit without both forms and a key, forms that share a problem, hours that do not fit, a required defence part that no source feeds, a guide claimed twice, a sitting of an unknown unit or over the maximum, a stale generated file, or a stray character class in the bank. Nineteen new tests in `scripts/test_gym.py`.
- **Gain:** Medium. Keeps the other nineteen from rotting.
- **Effort:** Medium. Running cost: none.
- **For:** The rules are executable.
- **Against:** The tests check structure, not whether an answer is right.
- **Evidence:** None needed.

### 19. A reading plan tied to the schedule

- **What:** `reading/PLAN.md` places every unit in a quarter and a teaching week; `make week` lists unread planned units and due second sittings.
- **Gain:** Medium.
- **Effort:** Low. Running cost: none.
- **For:** Answers "what do I read this week".
- **Against:** Weeks are spread evenly by hours, which ignores exam dates inside a quarter.
- **Evidence:** Gollwitzer & Sheeran (2006), already cited.

### 20. Ties to the defences and the commitment register

- **What:** Each core source says which defence part it feeds, and the audit requires every required part to be fed. `make syllabus` puts the hash of the whole problem bank on the commitment register and keeps each version. A failed defence reopens that course's retained units. `make viva COURSE=...` draws three explanations to give aloud as defence practice.
- **Gain:** Medium. Links reading to the bars it serves.
- **Effort:** Medium. Running cost: one command after any change to a problem.
- **For:** A key cannot be rewritten after a sitting without it showing.
- **Against:** The first `make syllabus` must be run by the owner on the main branch after merging, because it appends to the commitment register; until then sittings earn no XP.
- **Evidence:** None needed.

## 5. After the change

| Course | Sources listed | Core | Reference | Set aside | Units | Reading hours | Share of course hours | Problems written | Pointers checked against a contents page |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `ALG-601` | 13 | 4 | 7 | 2 | 13 | 70 | 23% | 78 | 4 of 4 core sources |
| `SYS-601` | 56 | 5 | 23 | 28 | 13 | 70 | 33% | 78 | 4 of 5 core sources |
| `CLD-502` | 20 | 4 | 11 | 5 | 13 | 60 | 33% | 78 | 4 of 4 core sources |
| `GER-402` | 65 | 9 | 26 | 30 | 26 | 300 | 33% | 156 | 8 of 9 core sources |
| `DBS-701` | 27 | 7 | 16 | 4 | 14 | 80 | 27% | 84 | 1 of 7 core sources |
| `FIN-501` | 20 | 3 | 13 | 4 | 5 | 15 | 25% | 30 | 3 of 3 core sources |
| `MUS-101` | 9 | 4 | 4 | 1 | 5 | 9 | 20% | 30 | 0 of 4 core sources |
| `FIN-502` | 4 | 1 | 3 | 0 | 21 | 150 | 50% | 126 | 0 of 1 core sources |
| `MTH-501` | 5 | 4 | 1 | 0 | 22 | 150 | 50% | 132 | 0 of 4 core sources |
| `SIL-701` | 21 | 5 | 10 | 6 | 13 | 60 | 25% | 78 | 1 of 5 core sources |
| `THY-801` | 18 | 3 | 10 | 5 | 13 | 70 | 39% | 78 | 1 of 3 core sources |
| `QNT-801` | 35 | 5 | 27 | 3 | 12 | 60 | 33% | 72 | 0 of 5 core sources |
| `RES-901` | 7 | 6 | 1 | 0 | 8 | 50 | 21% | 48 | 1 of 6 core sources |
| **All** | 300 | 60 | 152 | 88 | 178 | 1144 | 33% | 1068 | 27 of 60 core sources |

"Problems written" counts the worked problem, the faded problem and the four test problems of each unit; every unit also has two questions to try before reading and an explanation marked on five points. All 178 units of all 13 courses carry the full set, so each of the twenty changes applies to every course. The differences between courses are in how much of the course the reading takes and in how the pointers were checked.

Every guide file that existed before is claimed by exactly one source in the register and linked from it; none was deleted.

One step is left for the owner after this branch is merged: run `make syllabus` once on the main branch. It appends the hash of the problem bank to the commitment register. It was not run on the branch, because a line appended here would collide with any line the main branch appends in the meantime.

## 6. What is still weak

- **Self-marking.** Every sitting is marked by the person who sat it. Nothing here raises a course's evidence tier.
- **The keys are public.** They have to be, for the record to be checkable. The second form is protected only by the honour code.
- **The bank is machine-written.** Numeric keys were computed; the rest were reasoned. A wrong key will surface as a disputed mark, and the fix leaves a trace.
- **Many pointers were written from memory.** Each source records how its unit pointers were checked: against a local table of contents, against a web page, or from memory. The last group should be checked against the book in hand at first use.
- **Coverage is partial by design.** Units cover the core sources only, and often only the chapters the pass bar needs.
- **Unit hours are untested.** Nobody has yet sat a unit.
- **The German was not reviewed by a native speaker.** Content answers for the two literary texts in `GER-402` (Schopenhauer, Remarque) were written from memory of the texts and should be checked against the books at first use.

Specific items the authors of the bank could not check, by course:

| Course | Not verified |
| :--- | :--- |
| `ALG-601` | Individual exercise numbers in Competitive Programming 4; the MIT 6.006 quiz names; `6.046J` gets only 5 hours against a broad final |
| `SYS-601` | Raft section numbers. The local copy of Designing Data-Intensive Applications is the second edition, and the units point to its chapter numbers |
| `CLD-502` | Exam durations stated in questions; AWS behaviour in answers was reasoned from stable rules, not checked against current documentation; all prices are invented inside the questions |
| `GER-402` | Grammatik aktiv B2/C1 has no local copy; Pimsleur lesson content; the chapter grouping of Kontext B1+ |
| `DBS-701` | Section numbers of the five papers; the CMU 15-445 term and homework pointers |
| `FIN-501` | Chapter content of Jackson and Staunton beyond its contents page |
| `MUS-101` | Every pointer (no local copy of any score); Mikrokosmos number ranges; the ABRSM page could not be opened |
| `FIN-502` | Learning-module names, which change by curriculum year; the titles of the Standards in newer revisions of the Code |
| `MTH-501` | Every chapter pointer; the Exam P format |
| `SIL-701` | Chapter pointers for the xv6 book, rCore, Cooper and Torczon and the CS144 checkpoints |
| `THY-801` | Sipser and Arora-Barak pointers; whether the lattice chapter of Boneh and Shoup is written in the current draft (a fallback is named) |
| `QNT-801` | Every chapter pointer, least certain for Hull and Hazan; author lists of four recent papers |
| `RES-901` | The ACM badging page could not be opened; four of the seven SIGPLAN checklist category names |
