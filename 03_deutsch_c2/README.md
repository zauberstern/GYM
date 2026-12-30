# GER-402: German to Full Fluency (A2 to C2)

| Group | Units | Planned hours | Result decided by | Evidence tier |
| :--- | :---: | :---: | :--- | :--- |
| Core | `30` | `900h` | Keyed C2 model papers and recorded defences on beacon-picked material | B (public artifact with a recorded defence) |

The target is full command of German at C2 and beyond in all four skills: reading, listening, writing and speaking. There is no certificate goal. A certificate would follow from the skill; the course aims at the skill.

---

## I. Scope, Linguistic Nuance & Acquisition Methodology

1. **Four-Strand SLA Architecture:** Balanced evenly across Paul Nation's four strands (`25%` narrow comprehensible input at `98%` lexical coverage, `25%` forced spoken/written output under Swain's Output Hypothesis, `25%` FSRS sentence-mined form drills, and `25%` syllable-matched prosody shadowing).
2. **Register Precision Over Textbook Fluency:** Fluency without register control sounds either stiff in casual settings or bluntly impolite in DACH boardrooms. Mastery requires switching seamlessly between colloquial *Modalpartikeln* (`doch`, `halt`, `eben`, `ja`), diplomatic *Konjunktiv II* escalations, journalistic *Konjunktiv I* neutrality, and elevated *Bildungsdeutsch* (*Nominalstil*, *Funktionsverbgefüge*, *Linksattribute*).
3. **All four skills, equally.** Each week has input and output in every skill. A week with no recorded speaking does not count as a kept German week.
4. **No Duplicate Material:** All 62 local texts are triaged strictly by CEFR ceiling so zero weeks are wasted repeating overlapping A1/A2 primers.

---

## II. Course materials

| Stage | Directory / Artifact | Purpose |
| :--- | :--- | :--- |
| **1. Readings** | [`01_readings/digests/00_INDEX.md`](01_readings/digests/00_INDEX.md) | 62 reading guides across `A1_A2`, `B1`, `B2_C1_beruf`, `grammar_vocab`, `audio_courses`, and `literature_history` (Winkler, Wehler, Schopenhauer) |
| **2. Lectures** | [`02_lectures/FACHDEUTSCH_GRAMMAR_AND_REDEMITTEL.md`](02_lectures/FACHDEUTSCH_GRAMMAR_AND_REDEMITTEL.md) | Topological Field Model, *Satzklammer*, prosody shadowing protocol, and FSRS sentence cards |
| **3. Recitations** | [`03_recitations/REDEMITTEL_AND_GRAMMAR_DRILLS.md`](03_recitations/REDEMITTEL_AND_GRAMMAR_DRILLS.md) | Timed oral and written syntax transformations |
| **4. Assignments** | [`04_assignments/WORKPLACE_SIMULATIONS.md`](04_assignments/WORKPLACE_SIMULATIONS.md) | Formal business emails, incident reports, CTO pitches, and *Feuilleton* essays |
| **5. Level checks** | [`05_exams/LEVEL_CHECKS.md`](05_exams/LEVEL_CHECKS.md) · [`05_exams/A2_TO_C2_LADDER.md`](05_exams/A2_TO_C2_LADDER.md) | Timed four-skill checks at B1, B2, C1 and C2, and the final recorded defences |

---

## III. CEFR progression

| Stage | Target | Hours | Anchor Texts | Core Structural & Pragmatic Outcomes |
| :--- | :---: | :---: | :--- | :--- |
| **Stage 1** | `A2 -> B1+` | 150 | *Begegnungen A2+*, *Kontext B1+*, *Grammatik aktiv*, *Pimsleur* | Zero case/gender hesitation, subordinate clauses, *Präteritum* vs. *Perfekt*, clean *Sie* register |
| **Stage 2** | `B2` | 150 | *Erkundungen B2*, *Sicher! B2.1*, *Schreibtraining Beruf B2* | *Konjunktiv II*, *Passiversatzformen*, *Nomen-Verb-Verbindungen*, formal escalations |
| **Stage 3** | `C1` | 250 | *Erkundungen C1*, *Kontext C1*, *Duden* | *Nominalstil*, *Partizipialattribute*, *Modalpartikeln*, structured academic argumentation |
| **Stage 4** | `C2` | 350 | Schopenhauer *Aphorismen* (Frankfurt, 1851), Winkler I/II, Wehler, Remarque, daily press and radio | *Konjunktiv I* indirect speech, rhetorical understatement, spontaneous high-register commentary, humour and dialect in listening |

**Why 900 hours.** The Goethe-Institut's guidance is roughly 600 to 800 teaching units of 45 minutes to reach B2 from zero, 800 to 1,000 for C1 and more than 1,000 for C2, with self-study on top of class time. The US Foreign Service Institute budgets about 900 class hours for German to professional working proficiency, which is below C2. Starting from A2, 900 hours is the lower end of a realistic budget. The course runs for eight quarters at 8 to 10 hours a week; it is not finished in the first year.

---

## IV. Completion and assessment

- **Pass bar:** Four recorded defences at C2 level, each on material picked by the public beacon when the recording starts. Reading and listening are each sat on a published C2 model paper and scored 60% or higher against its official answer key. Writing and speaking are each scored on the published rubric by two different AI models run separately, and both must place the work at C2. Every recording, prompt and model output is published unedited.
- **Stretch:** The same four defences repeated a year later on new material with no loss of level.
- **Readiness check before the defences:** Level checks passed at B2 and at C1 (timed, all four skills, 75% or higher) and 100 hours of logged speaking.
- **Recorded defences needed:** 1 in reading, 1 in listening, 1 in writing, 1 in speaking. Each is registered before it starts and published whether it passes or fails.
- **Pass mark for a defence:** Reading and listening: 60% or higher against the official answer key. Writing and speaking: two different AI models, run separately on the published rubric, both place the work at C2. The rubric and the scoring procedure are in [`05_exams/LEVEL_CHECKS.md`](05_exams/LEVEL_CHECKS.md).
- **How a defence runs:** `python3 scripts/gym_commit.py defence-open --course GER-402 --part speaking` (then `reading`, `listening`, `writing`, each in its own session), record one take with an AI model asking follow-up questions, then `defence-close`. See [`00_VERIFICATION.md`](../00_VERIFICATION.md#recorded-defence).
- **Reading units and tests:** [`reading/GER-402/`](../reading/GER-402/README.md). Each core source is split into units with a closed-book test; `make reading` shows which are open.
- **Where the result is recorded:** [`ledger/external_proofs.json`](../ledger/external_proofs.json), with a link anyone can open. Units count as earned only once that link exists. See [`00_REQUIREMENTS.md`](../00_REQUIREMENTS.md).
- **Harder problems:** [`00_ADVANCED_PROBLEMS.md`](../00_ADVANCED_PROBLEMS.md#ger-402).
