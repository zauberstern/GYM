# MTH-501: Probability, Linear Algebra & Discrete Mathematics

| Group | Units | Planned hours | Result decided by | Evidence tier |
| :--- | :---: | :---: | :--- | :--- |
| Mathematics foundation | `10` | `300h` | Society of Actuaries (Exam P, test centre) and a recorded closed-book exam | A1 (proctored in person) |

---

## I. Scope

1. **Why this course exists.** A benchmark against university programmes found that every one of them puts a year or more of mathematics under its computing courses, and this program had none. `QNT-801` and `THY-801` assume probability, linear algebra and proof technique; this course supplies them first.
2. **Probability to the standard of an actuarial exam.** Exam P of the Society of Actuaries covers general probability, univariate and multivariate random variables. It is sat at a test centre under an identity check, and more than half of candidates fail it.
3. **Linear algebra and discrete mathematics to the standard of a university final.** Exam P does not cover these, so they are tested by a past university exam sat closed-book on camera.

---

## II. Course materials

| Stage | Material | Purpose |
| :--- | :--- | :--- |
| **1. Readings** | The Society of Actuaries Exam P syllabus and its sample questions; Blitzstein and Hwang, *Introduction to Probability*; Strang, *Introduction to Linear Algebra*; Lehman, Leighton and Meyer, *Mathematics for Computer Science* | One primary text per strand |
| **2. Lecture notes** | One page per topic, written from memory, kept in this folder as they are written | Derivations before formulas |
| **3. Sections** | Timed sets of 10 Exam P questions in 60 minutes; every miss becomes a review card | Speed and accuracy under the exam's time pressure |
| **4. Problem sets** | 12 problem sets: 5 probability, 4 linear algebra, 3 discrete mathematics, typeset with full solutions | Written proof and calculation |
| **5. Exams** | Three timed Exam P practice papers; one practice linear algebra paper | Readiness before booking |

---

## III. Topic progression

| Weeks | Strand | Topics |
| :-: | :--- | :--- |
| **1-4** | Probability | Sets and counting, conditional probability, Bayes, independence |
| **5-9** | Probability | Discrete and continuous distributions, moments, transformations, moment generating functions |
| **10-12** | Probability | Joint distributions, covariance, conditional expectation, order statistics, the central limit theorem |
| **13-18** | Linear algebra | Elimination, the four subspaces, orthogonality and least squares, determinants, eigenvalues, the singular value decomposition |
| **19-22** | Discrete mathematics | Proof by induction and contradiction, graphs, recurrences, number theory for cryptography |
| **23-24** | Assessment | Exam P at a test centre; the linear algebra paper on camera |

**Before booking.** Exam P is a computer-based exam delivered at Prometric test centres. Whether a centre in Germany offers it could not be confirmed from the Society of Actuaries pages on 2026-12-29, so the first task of the course is to find the nearest centre that does; a sitting abroad still counts as tier A1.

**Why 300 hours.** The actuarial rule of thumb is about 100 hours of study per exam hour, which gives about 300 hours for the three-hour Exam P alone. Linear algebra and discrete mathematics share the same budget here, so it is tight, and the course stays open if either part is not passed.

---

## IV. Completion and outside assessment

- **Pass bar:** SOA Exam P passed at a test centre, plus one past exam from a public linear algebra course, picked by the public beacon from the registered list, sat closed-book in one recorded take and marked at 70% or higher against the published solutions.
- **Stretch:** One past discrete mathematics exam sat under the same rule.
- **Readiness check before the outside assessment:** Three timed Exam P practice papers at 75% or higher before booking.
- **Recorded defences needed:** 1 closed-book exam paper. It is registered before it starts and published whether it passes or fails.
- **Pass mark for the exam paper:** 70% or higher against the published solutions. The marked script is published with the recording so anyone can re-mark it. The papers the beacon picks from are listed in [`ledger/defence_bank.json`](../ledger/defence_bank.json).
- **Reading units and tests:** [`reading/MTH-501/`](../reading/MTH-501/README.md). Each core source is split into units with a closed-book test; `make reading` shows which are open.
- **Where the result is recorded:** [`ledger/external_proofs.json`](../ledger/external_proofs.json), with a link anyone can open. Units count as earned only once that link exists. See [`00_REQUIREMENTS.md`](../00_REQUIREMENTS.md).
