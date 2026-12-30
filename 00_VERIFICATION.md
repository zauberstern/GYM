# Honor Code and Verification

A self-directed program has an obvious weakness: the student is also the registrar. This page says what each record in the repository can and cannot show, so a reader knows how much weight to give it. The research behind the design, with sources, is in [`research/credibility_design.md`](research/credibility_design.md).

## The claim this record makes

No system run by the person being assessed can prove that a study session happened, that attention was paid, or that unsupervised work was done without a model or a helper. Universities cannot prove that either. Complete certainty is not on offer from anyone; what this record offers is that every claim it does make can be checked by a stranger. This record makes three narrower claims that a hostile reader can check.

1. **Results are decided by something other than the student's word.** Where an exam exists, that is a proctored, in-person exam with an identity check, confirmed on the examining body's own website. Everywhere else it is a public artifact plus a recorded defence on material picked by a public random value.
2. **The record is complete and fixed in time by parties the student does not control.** Pass bars, outside accounts and exam bookings are published and timestamped by independent services before the outcome is known. Failures are listed next to passes.
3. **Nothing has been rewritten.** Every line of the logs carries timestamps from outside authorities, so a line cannot be backdated, and an edited history would no longer match them.

Hours, traces, notes and repositories are context. They are published, and they carry no weight on their own.

## Honor code

1. Nothing is reported as a result unless a stranger can check it through a link.
2. Every exam, contest series or review is registered in [`ledger/commitments.jsonl`](ledger/commitments.jsonl) before it is sat, and its outcome is recorded whether it is a pass or a failure.
3. Where an exam body offers both, the exam is sat at a test centre and not online.
4. Hours, notes and practice scores are reported as workload, with how they were recorded.
5. Work written with substantial help from an AI model is labelled as such in the artifact it appears in.
6. A missed week and a changed pass bar are recorded like anything else. A pass bar changes only through a new line in the commitment register.

## Evidence tiers

| Tier | What it is | Does it survive "a model or a helper did it"? |
| :---: | :--- | :--- |
| **A1** | Proctored in person with a government ID check, decided by an outside body. `CLD-502`, `FIN-502` | Yes, to the limit of that body's security |
| **A1R** | Proctored remotely by an outside body: a live proctor on webcam and screen share, an ID shown to the camera, a locked browser. `PLT-501`, `LNX-601`, `SEC-701` | Mostly. The body checks the face against the ID and watches the room through one camera, in a room the student controls. The hands-on exams cannot be answered by recall alone, but a remote proctor sees less than a test centre does, so each of these courses also needs a public project and a recorded defence |
| **A2** | Decided by an outside party but bound to an account: a contest rating. `ALG-601` | No as to who did the work. Yes as to the quality the outside party judged |
| **B** | A public artifact anyone can run, watch or read. `GER-402` and the rest | No for the artifact alone. The recorded defence shows the student handling unprepared material on camera |
| **C** | Self-reported log: hours, notes, practice scores | No. It is a diary |

The answer for tiers A1R, A2 and B is the recorded defence described below, and the audit requires one before such a course counts as passed.

## What each record shows

| Record | What it shows | What it does not show |
| :--- | :--- | :--- |
| **Outside results** in `ledger/external_proofs.json` | That an exam board or a contest platform reached a decision, or that a public artifact and its recorded defence exist, with a link to each. `make verify-external` reads contest ratings straight from the issuer | Nothing beyond the scope of that assessment |
| **Commitment register** in `ledger/commitments.jsonl` | That each pass bar, outside account and exam booking was written down, and timestamped by outside authorities, before its outcome | An exam that was never registered. Exam bodies do not publish a candidate's attempt history |
| **Session log** in `ledger/chain.jsonl` | Which sessions were logged, for which course, and when. Each line carries the hash of the one before it, a public random value from when the session started, and timestamps from two outside authorities | That anyone was studying between the start and the end. A timer can run in an empty room |
| **Work traces** in `ledger/sessions/` | For sessions recorded with `scripts/gym_watch.py`: the size and hash of the watched files every 30 seconds. Shows that the files grew gradually over the stated time | Who typed, or where the text came from |
| **Edit replays** in `ledger/sessions/*.replay.jsonl` | For sessions recorded with `make trace`: every change to the text of the watched files, in order. Anyone can [play one back](https://zauberstern.github.io/GYM/replay.html) and watch the work being written, with its false starts and deletions. When every checkpoint is signed by an outside clock the replay is "pinned": the edits happened at the pace the file says | Who typed, or where the text came from. Text can be retyped from another screen |
| **Review log** in `ledger/reviews.jsonl` | Each card review, the self-given rating and the recall the scheduler predicted | Ratings are self-reported |
| **Scores** logged with `make score` | Mock-exam and practice scores, with the source of the paper | Self-marked unless the source marks automatically |
| **Rank, XP and honours** | Nothing. They are a game computed from the records above | Anything |

### Outside clocks

The student's own clock is never the only witness to when a line was written.

- **Not before.** When a session starts, the tool fetches the newest value of the [drand](https://drand.love) public randomness beacon and stores it inside the log line. That value did not exist anywhere before its round was published, so the line cannot be older than it.
- **Not after.** When the line is written, its hash is sent to two RFC 3161 timestamp authorities (FreeTSA and DigiCert, with Sigstore as a fallback). Each returns a signed statement that the hash existed at that moment. The replies are kept in [`ledger/anchors/`](ledger/anchors/). Only the hash leaves the machine.

`make audit` fails if a line claims a time earlier than its beacon value, if a token does not match the line's hash, if a token is dated more than ten minutes after the line's claimed time, or if token times run backwards. Because every line's hash covers all the lines before it, the whole history up to a stamped line is pinned by that stamp.

A line written while offline gets no token. `make anchor` adds one only within ten minutes of the line; after that the line stays unstamped and is counted as self-reported, because a token dated long after a line is exactly what a backdated line would carry.

### How each session is labelled

| Label | Recorded by | Meaning |
| :--- | :--- | :--- |
| `traced` | `gym_watch.py`, `make trace` | File growth was sampled every 30 seconds for the whole session, and outside clocks bracket it. With `make trace` the session also carries an edit replay |
| `timed` | `gym_tracker.py live`, `gym_fsrs.py review` | The tool measured the duration, and outside clocks bracket it |
| `self_reported` | `gym_tracker.py log`, or any session written while offline | Duration was typed in, or no outside clock saw it |

A timed or traced session with no beacon or no token is counted as self-reported.

### Edit replays

A byte count every 30 seconds shows that a file grew. It does not show how. A session started with `make trace` (or `gym_watch.py --replay`) also keeps an edit replay.

- **What is recorded.** The tool reads the watched files every two seconds. When one has changed, it stores the change: at this position, remove this many characters and insert this text. Played in order, the events rebuild every state the file went through.
- **What makes it hard to forge afterwards.** Every event carries the hash of the one before it. The first event contains the beacon value from the start of the session. The last hash is stored in the session's log line, which two timestamp authorities sign. Every ten minutes a checkpoint has the running hash signed by an outside authority and stores a fresh beacon value, so each stretch of the history sits between two outside clocks.
- **Pinned or not.** The audit calls a replay pinned when its opening event and every checkpoint carry a fresh beacon value, every checkpoint has a verified token dated when the replay says, no stretch is longer than the checkpoint interval, and its log line is stamped. Only a pinned replay shows that the edits happened at the pace the file says and not in a burst at the end. A replay recorded offline or over a bad connection is kept, listed as not pinned with the reason, and shows the order of the edits only. A replay written after the fact cannot be pinned, because tokens for past times cannot be obtained.
- **How to look at one.** Open the [replay page](https://zauberstern.github.io/GYM/replay.html) and pick a session. The page recomputes every hash and rebuilds every state in the browser, then plays the session at any speed. From a clone: `python3 scripts/gym_replay.py stats SESSION`, `log SESSION`, or `export SESSION --out DIR` to rebuild the files and compare them with the published work.
- **What is marked for review.** Any single step that adds 1,000 characters or more. That is what a paste looks like. It is also what a save looks like in an editor with autosave turned off, so it is a prompt to look, not a verdict.
- **What it does not show.** Who was typing, or where the text came from. A person can retype a model's answer from a second screen, and a script can type a prepared file at human speed. A replay costs a forger the full length of the session in real time and the work of inventing plausible mistakes. That raises the price of faking. It does not prove the work was unaided, and a replay earns no units.

`make audit` fails if a replay does not rebuild the states it records, if it does not end in the hash its log line states, if a checkpoint signs anything but the event directly before it, if a named token is missing or does not match that event, or if a replay contains a beacon value newer than the time it claims. It prints how many replays are pinned and why each of the others is not.

### Reading sittings

A sitting is a line of kind `mastery` in the session log. It names the unit, the form, the mark out of 15, the parts that lost marks, the score predicted beforehand and the hash of the problem set that was sat. What it shows: that the tool ran a timer between two outside clock values, that the form was the one the beacon picked, and that the problems and the key had been registered before the sitting (`make syllabus` puts the hash of the whole problem bank on the commitment register and keeps each version). What it does not show: that the book was closed, or that the marking was strict. Both the sitting and its marking are done by the student. For that reason a sitting is tier C evidence, earns no units, and is never an outside result; its use is to tell the student which units are not yet known.

Two rules keep the game layer from paying for a claim. A sitting typed in afterwards (`make sat`) moves the unit's state and earns no XP. A sitting on a problem set that was not on the register beforehand earns none either, so writing an easy key after the fact gains nothing. The keys are public in `reading/` and in handbook volume 7; the student is on their honour not to open them before a sitting, as with any published past paper.

## Known ways to fake this, and the answer to each

| Attack | Answer |
| :--- | :--- |
| Log sessions that never happened | Not preventable by any tool. Sessions are tier C and earn no units |
| Write months of log lines in one afternoon with old dates | Each line needs a timestamp token dated within ten minutes of its claimed time. Tokens for past dates cannot be obtained |
| Prepare lines in advance and release them on schedule | Each line contains a random value that did not exist before the session started |
| Paste a finished solution into the file and let the tracer run | The edit replay shows one step of several thousand characters and marks it. A reader who plays it back sees a paste |
| Write a convincing edit replay after the fact | It can be made to verify, but not to be pinned: its checkpoints would need tokens dated during the session, each signing the whole history up to that point, and those cannot be obtained later. The audit lists it as not pinned. A replay built in real time by a script is not detectable, which is why replays are context and earn nothing |
| Edit or delete an old line, or rebuild the log from the start | The hash chain breaks, and the old tokens no longer match. New tokens would carry today's date |
| Sit an exam several times and show only the pass | Every sitting is registered before its date. A booking with no outcome 30 days after its date fails the audit, by the real calendar. A pass counts only if its booking carries an outside timestamp dated on or before the result |
| Add the booking after passing, with an old date | The booking's own date is not trusted. The audit reads the date on its outside timestamp token, and a token for a past date cannot be obtained |
| Open a defence with an old beacon value whose pick is convenient | The beacon value must be at most three minutes old when the defence is opened |
| Change the question bank after a defence so its pick can no longer be checked | Each defence stores the hash of the bank, and a copy of that version is kept in `ledger/bank_versions/`. A defence whose bank version is missing fails the audit |
| Open several contest accounts and show the best | The handle is registered before the first contest, and the check reads the full rating history, worst contest included |
| Lower a pass bar after seeing a result | The bar in `program.json` must equal the last one registered, and registrations are timestamped |
| Mark a course passed with a dead or misleading link | `make verify-external` reads ratings from the issuer. For certificates it prints the issuer's address for a reader to type in by hand |
| Have a model write the code, the essays or the contest solutions | Not detectable. Detector tools do not work and none is used here. This is why tiers A2 and B need a recorded defence on material nobody could prepare |
| Have someone else sit the exam | The exam body's identity check is the defence, which is why in-person sittings are required for tier A1 |
| Rewrite the git history | GitHub's activity log shows force pushes and `make verify-external` reports them. See "Still to do" below for the rule that forbids them |

## Recorded defence

The program is run by one person with AI tools. It does not rely on recruiting an examiner. For every course whose evidence is an account or an artifact (tiers A2 and B), the check is a recorded defence that the student runs alone and that anyone can replay.

1. **Open.** `python3 scripts/gym_commit.py defence-open --course SYS-601` fetches the newest value of the public random beacon and uses it to pick the material: one of the course's registered deliverables and one of its advanced problems, or for German, which is defended one skill at a time (`--part speaking`), one task from that skill's list in [`ledger/defence_bank.json`](ledger/defence_bank.json). The pick is written to the commitment register with the beacon value and the hash of the bank. Nobody, the student included, could know the pick a minute earlier.
2. **Record.** One take: face, hands and screen visible, the beacon value read out at the start, code completion and writing aids off. An AI model plays the examiner and asks follow-up questions; its prompt and the full exchange are part of the recording.
3. **Close, with a verdict.** `defence-close --verdict pass` or `--verdict fail`, with `--score`, hashes the recording file, and the hash is timestamped by the outside authorities. The verdict is read off the pass mark below, which was published before the defence, and the score is a count a viewer can redo. A recording registered more than 120 minutes after the pick fails the audit; a closed-book exam paper has 240 minutes.
4. **Publish.** The file is published unedited and its link is added with `defence-publish`. Anyone can download it, hash it and compare.
5. **No quiet retries.** Every opened defence stays in the register: passed, failed or abandoned. The dashboard counts the failed and abandoned ones. One that is not closed within 24 hours fails the audit until it is marked abandoned, and abandoned ones stay visible. Drawing material again until it suits is therefore visible too.

`make audit` fails if a course is marked passed without the number of passed, published defences it needs, if a recording has no verdict and score, or if the recorded pick is not the one its beacon value selects.

### Pass marks

A test nobody can fail is not a test. Each defence is marked against the line below. These lines are generated from `defence_rule.pass_criteria` in [`program.json`](program.json); changing one is a change to the program and goes into the change log.

| Course | A defence passes when |
| :--- | :--- |
| Any closed-book exam paper | 70% or higher against the published solutions. The marked script is published with the recording so anyone can re-mark it. |
| `ALG-601` | The picked problem is solved on camera and its stated check passes inside the time limit: an accepted verdict from the public judge, or the stress test against a brute-force solution. |
| `SYS-601` | At least 10 of the 14 items on the published design checklist are covered, each with its timestamp in the score sheet. |
| `DBS-701` | The requested change compiles, and its named tests and the crash-recovery suite pass on camera inside the time limit. |
| `GER-402` | Reading and listening: 60% or higher against the official answer key. Writing and speaking: two different AI models, run separately on the published rubric, both place the work at C2. |
| `MAN-401` | Listening: 60% or higher (27 of 45) against the official answer key. Speaking: two different AI models, run separately on the published rubric, both place the conversation at B1 or above. |
| `STO-601` | Theory: 70% or higher against the published solutions of the picked paper. Problems: at least 9 of the 12 picked problems right against the book's printed solutions inside 90 minutes, the reasoning spoken aloud. |
| `FIN-501` | Every audit check in the workbook reads zero when the recording ends. |
| `MUS-101` | The whole recital programme is played in one take with no restart. |
| `SIL-701` | The change asked for in the picked lab passes that lab's published test suite on camera. |
| `THY-801` | The picked proof is written closed-book and contains every key step listed in the published solution. |
| `QNT-801` | The one-command run finishes on camera and its numbers match the registered ones within the stated tolerance. |
| `RES-901` | The picked figure is regenerated live and matches the published one, and each picked claim is answered with its supporting result on screen. |

The student applies the mark, so it narrows the gap and does not close it. It is written so that a viewer with the recording can apply it too and disagree in public.

### How many defences

A course with no line here needs one general defence if it is in tier A1R, A2 or B, and none if it is in tier A1.

| Course | Passed defences needed |
| :--- | :--- |
| `ALG-601` | 1 general, 1 exam |
| `SYS-601` | 3 general, 1 exam |
| `DBS-701` | 2 general, 1 exam |
| `GER-402` | 1 reading, 1 listening, 1 writing, 1 speaking |
| `MAN-401` | 1 listening, 1 speaking |
| `SIL-701` | 1 general, 1 exam |
| `THY-801` | 1 general, 1 exam |
| `MTH-501` | 1 exam |
| `STO-601` | 1 exam, 1 problems |

### Exam papers written by someone else

Seven courses include a past exam from a public university course. The list of papers per course is in [`ledger/defence_bank.json`](ledger/defence_bank.json) under `exam`; each is a paper whose solutions the course staff published. `defence-open --course DBS-701 --part exam` lets the beacon pick one. It is sat closed-book in one take and marked against the published solutions, and the marked script is published with the recording. The questions and the marking scheme come from an outside faculty, which removes the problem of a self-written question bank for these courses. Old papers are public, so the student may have seen one before; a list of several years limits that and does not remove it. The lists were checked on 2026-12-29 and two are thin: the database papers are MIT quizzes because no public database final with solutions was found, and theory of computation has two sample finals and one set of practice quizzes. The four stochastic calculus finals are listed with solutions on Carnegie Mellon's course pages, but the site did not answer on 2026-12-30 and the files have not been opened. The German lists hold three papers: the two Goethe-Institut C2 practice sets and the telc C2 practice test.

### German without a certificate

German has no certificate goal, so its defences are made as countable as that allows. Reading and listening are sat on a published C2 model paper with its official answer key, and 60% passes, the mark the Goethe-Institut uses per module. Writing and speaking are scored by two different AI models, each run separately on the criteria in [`03_deutsch_c2/05_exams/LEVEL_CHECKS.md`](03_deutsch_c2/05_exams/LEVEL_CHECKS.md); both must place the work at C2, and the prompts and full outputs are published. AI scoring of C2 writing and speaking has not been validated against trained raters. A proctored C2 exam would be stronger evidence, and the program has chosen not to use one.

### Twelve problems from a known book

The second defence of `STO-601` draws from a printed book that is studied during the course, so it shows command of a known set of more than 200 problems and says little about unseen ones. The past final covers the unseen part. The ten sets are fixed by a counting rule in the bank, and the beacon picks one when the recording starts, so preparing means preparing them all.

### Mandarin by ear

Mandarin is defended the same way in two skills. Listening is sat on an official HSK Level 4 paper that contains its own answer key, with the printed choices shown in pinyin because the course teaches no characters. What level that paper stands for is disputed, so a pass is reported as HSK Level 4 listening and nothing more. AI models judge tones less reliably than grammar, so the speaking rubric also has them score single words cut from the recording. The details and the open points are in [`17_mandarin/05_exams/LEVEL_CHECKS.md`](17_mandarin/05_exams/LEVEL_CHECKS.md).

### Comprehensive defence

In the assessment week of quarters 4 and 8, one recorded defence of up to two hours covers work already passed: the public beacon picks three passed courses and one task from each, marked against the same pass marks. A failed part is published and reopens that course's review deck. It does not remove earned units. It is opened with `python3 scripts/gym_commit.py comprehensive-open` and closed like any other defence, within 150 minutes of the pick. It is the program's answer to limit 10 below, and it samples three courses, not all of them.

What a defence shows: that on a stated date, a person on camera handled material they could not have prepared for, within a fixed time. What it does not show is listed under Limits.

## Limits

**What this record cannot show, and no self-run record can.**

1. **That a logged session was spent studying.** The timestamps show that a timer started and stopped when the log says. They do not show who was at the desk.
2. **That work done without supervision was done without help.** Code, essays, proofs and models may have been written with an AI model, copied, or done with another person. There is no reliable test for this. An edit replay shows how the text was built up; it cannot show whose ideas it was built from.
3. **That an online rating belongs to the person.** A rating shows that an account performed at that level.
4. **That a proctored exam was sat by the named person.** A pass means the body's own identity check was passed. It is as strong as that body's process and no stronger.
5. **That there were no attempts other than the ones listed.** An exam that was never announced would not appear here.
6. **That a recording was unassisted.** It does not show what was outside the frame. A defence makes hidden help hard and awkward; it does not make it impossible.
7. **That a defence covers the course.** Up to two hours on randomly picked material samples a course. The AI examiner in the recording asks questions; it is not an independent judge, and the viewer is.
8. **That the pass mark was applied fairly.** The student marks their own defence against a published line. A viewer can re-mark it; nobody is obliged to.
9. **That an exam paper was unseen.** Past papers and their solutions are public.
10. **That the skill persists.** Every result is dated. The comprehensive defence re-tests a sample once a year.

**How to read it.** Treat hours and notes as a diary. Treat repositories as things that exist and run. Treat proctored, in-person results and recorded defences as the evidence. If a claim on this site goes beyond that, it is an error; please open an issue.

## Check it yourself

```bash
git clone https://github.com/zauberstern/GYM.git
cd GYM
make audit
```

`make audit` needs Python 3.11 or later and `openssl`, and works offline. It runs:

1. `scripts/test_gym.py`: the tools' own tests, including that a tampered line, a backdated line, an unannounced pass, a moved pass bar, a pass without a recorded defence and an altered edit replay are rejected.
2. `scripts/gym_audit.py`: verifies the session log, the commitment register, every edit replay and every timestamp token, then prints hours, scores, calibration and results.
3. `scripts/build_dashboard.py --verify`: confirms that `README.md`, the dashboard, the seal and the crests were generated from the ledger and not edited by hand.

```bash
make verify-external
```

This one needs a network connection. It re-fetches every beacon round, reads GitHub's activity log for force pushes, asks Software Heritage for its latest copy of the repository, and re-reads each outside result from its issuer. It prints one line per check: PASS, FAIL, SKIPPED or MANUAL.

## Still to do

These steps need the repository owner and are not done yet. `make verify-external` reports the first two as failing until they are.

1. Add a ruleset on `main` that blocks force pushes and deletions, with no bypass.
2. Let the weekly archive job run once, so Software Heritage and the Wayback Machine hold a copy.
3. Register the outside accounts (Codeforces handle) with `python3 scripts/gym_commit.py account` before first use.
4. Turn on signed commits.
5. Record the first defence once a course has deliverables.
6. Find the nearest Prometric test centre that offers SOA Exam P before starting `MTH-501`.
7. Open each listed exam paper once, without reading it, to confirm the file and its solutions are still posted.
8. Create the four public project repositories for the platform track when each course starts, and list them in the parent workspace's portfolio registry. They are never nested in this repository.
9. Set an AWS budget alarm before the first `make up` of the `PLT-501` platform, and a spending limit before renting machines for `ACC-801`.

## Privacy

The recording tools store counts, file sizes, hashes and timestamps. They never record keystrokes, the clipboard, the screen or any window. Only hashes are sent to the timestamp authorities.

There is one case in which text is stored. A session started with `make trace` keeps an edit replay, which contains the text of the files named for that session and nothing else. It is opt-in for each session. Files that git ignores, files whose names look like keys or credentials, links to other files, and files that are not plain text are left out, and a file larger than 512 KB is recorded by its hash only. The replay is published with the rest of the ledger, so name only files that are meant to be public.
