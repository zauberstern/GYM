# The Source Register

One JSON file per course. It lists every book, paper, public course, standard and score the course names, gives each a tier, and for each core source holds the units, the problem sets and the answer keys. Everything else is built from these files: the reading guides and problem sheets in [`../reading/`](../reading/README.md), the review cards, the reading plan and handbook volumes 6 and 7. A problem is typed in once, here.

Check a file with `python3 scripts/gym_literature.py check CODE`. `make audit` runs the same check for every course.

## Tiers

| Tier | Meaning |
| :--- | :--- |
| `core` | Worked through unit by unit. Every unit has a problem set, an answer key and a mastery test. Its hours are part of the course budget |
| `reference` | Consulted when a unit or a lab needs it. No mastery is claimed for it and it has no units |
| `out` | On disk or on an old list, and not part of this course. Listed so that nothing is left unsorted |

A course cannot have many core sources: the hours of all units must add up to the course's `reading_hours` in `program.json` (`literature_rule`), which is never more than half the course budget.

## Shape of a file

```json
{
  "course": "DBS-701",
  "note": "One or two sentences on what the reading is for in this course.",
  "sources": [
    {
      "id": "petrov",
      "title": "Database Internals",
      "authors": "Alex Petrov",
      "kind": "book",
      "tier": "core",
      "why": "One sentence on why it is on the list.",
      "guide": "06_dbms_and_oss_creator/01_readings/digests/01_....md",
      "edition": "O'Reilly, 2019, first edition",
      "access": "Local file, not tracked",
      "checked": "toc_local",
      "quarter": "Q2",
      "feeds": ["exam", "general"],
      "units": [ { "id": "u01", "...": "see below" } ]
    },
    { "id": "ddia", "title": "...", "authors": "...", "kind": "book", "tier": "reference", "why": "..." }
  ]
}
```

| Field | Rule |
| :--- | :--- |
| `id` | Lower-case letters, digits and underscores, unique in the file |
| `kind` | `book`, `paper`, `course`, `standard` (a syllabus or exam guide), `score` (sheet music) or `audio` |
| `guide` | Path from the repository root to an existing reading guide, if there is one. Every guide in a course's digest folder must be claimed by exactly one source |
| `edition` | Core only. The edition the unit pointers refer to |
| `access` | Core only. `Local file, not tracked`, `Free online: <address>` or `To buy or borrow` |
| `checked` | Core only. How the chapter pointers were checked: `toc_local` (against the local file's table of contents), `toc_web` (against the publisher's or author's page) or `memory` (not checked; confirm on first use) |
| `quarter` | Core only. The quarter in which the source is worked through; it must be a quarter the course is scheduled in |
| `feeds` | Core only. Which part of the course's assessment the source prepares: `outside` (an outside exam or platform), `exam` (the closed-book university paper), `general` (a recorded defence), the four German skills, `artifact` (the public repository or recording) or `readiness` (the readiness check) |

## A unit

A unit is one sitting's worth of a source: usually one to three chapters. Each has the same seven parts.

```json
{
  "id": "u03",
  "title": "Write-ahead logging and recovery",
  "pointer": "Chapter 5, sections on recovery and the log",
  "book_exercises": "",
  "hours": 6,
  "pre": [
    {"q": "Why must a log record reach disk before the page it describes?", "a": "Otherwise a crash can leave a changed page on disk with no record of how to undo or redo the change."},
    {"q": "What does a checkpoint buy during recovery?", "a": "A bound on how far back the log must be read."}
  ],
  "worked": {
    "q": "A log holds records with LSN 10 to 50. The dirty page table at the last checkpoint lists page P with recLSN 30. Where does the redo pass start, and why?",
    "steps": ["Redo must repeat every change that may not have reached disk.", "The earliest such change is the smallest recLSN in the dirty page table.", "That is 30."],
    "answer": "At LSN 30."
  },
  "faded": {
    "q": "Same log. A second dirty page Q has recLSN 20 and the transaction table shows T1 active with lastLSN 45. Where does redo start and which records does undo visit first?",
    "given": ["Redo starts at the smallest recLSN over all dirty pages."],
    "todo": ["Take the minimum of 30 and 20.", "Undo starts from the lastLSN of each loser transaction and follows prevLSN backwards."],
    "answer": "Redo from LSN 20; undo starts at LSN 45."
  },
  "form_a": [
    {"q": "...", "a": "...", "points": 5},
    {"q": "...", "a": "...", "points": 5}
  ],
  "form_b": [
    {"q": "...", "a": "...", "points": 5},
    {"q": "...", "a": "...", "points": 5}
  ],
  "explain": {
    "prompt": "Explain to a colleague why ARIES repeats history before it undoes anything.",
    "key_points": ["five short statements", "one mark each", "...", "...", "..."]
  }
}
```

| Part | What it is for | Rule |
| :--- | :--- | :--- |
| `pointer` | Where the unit sits in the named edition | Chapters or sections, never page ranges copied from a file |
| `book_exercises` | The edition's own exercises worth doing, by chapter or number | Optional. Point to them; never copy them |
| `hours` | Reading, the examples, both sittings and the corrections | Inside the course budget |
| `pre` | Two questions to attempt before reading | They become review cards once the unit is read |
| `worked` | One problem with every step shown | At least two steps |
| `faded` | The same kind of problem with some steps left out | At least one step given and one left to do |
| `form_a`, `form_b` | Two parallel forms of the test, two problems each, five points each | Same skills, different numbers or cases. The beacon picks the form for the first sitting; the other form is the re-test |
| `explain` | A closed-book explanation in the student's own words | Exactly five key points, one mark each |

A sitting is one form plus the explanation: 15 points. 12 passes.

## Writing rules

1. **Original problems only.** Never copy or paraphrase an exercise or a solution from a book. Write a new problem that tests what the unit teaches. Pointing to the edition's own exercises in `book_exercises` is fine.
2. **Checkable answers.** A number, a named choice, a short derivation with its result, or a list of steps a marker can tick. For a performance task (piano, a spoken answer, a build) the answer states what counts as done: tempo, take count, check cells, time limit.
3. **Parallel forms.** Form B must not be answerable by remembering form A.
4. **Plain text.** No line breaks. Mathematics between dollar signs in TeX, without environments or `\text`. Code between backticks, with no dollar sign inside it. Outside mathematics use ASCII and the letters of German and French; write `USD`, not a dollar sign. No em dashes or en dashes.
5. **Real names.** Cite the real title, author and edition. If a chapter number is from memory, set `checked` to `memory`.
6. **Short.** A question is one to four sentences. An answer is as long as a marker needs.
