# STO-601: Stochastic Calculus & Quant Problem Solving

| Group | Units | Planned hours | Result decided by | Evidence tier |
| :--- | :---: | :---: | :--- | :--- |
| Mathematics foundation | `8` | `240h` | A past university final and a recorded whiteboard sitting | B (public recordings marked against published solutions) |

---

## I. Scope

1. **The theory.** Brownian motion, the Itô integral, change of measure, stochastic differential equations and the pricing of claims that depend on a whole path. The standard is a university final in stochastic calculus for finance.
2. **The problems.** Xinfeng Zhou's *A Practical Guide to Quantitative Finance Interviews*, called the Green Book: brain teasers, calculus and linear algebra, probability, stochastic processes, finance, and numerical methods. The standard is a problem solved aloud, at a whiteboard, with someone waiting.
3. **What it leaves to others.** `MTH-501` comes first and supplies the probability. `QNT-801` meets Itô's lemma briefly through Hull and spends its time on data and machine learning; this course goes back and builds the subject properly.

---

## II. Course materials

| Stage | Material | Purpose |
| :--- | :--- | :--- |
| **1. Readings** | Shreve, *Stochastic Calculus for Finance II*, chapters 3 to 7; Zhou, the Green Book, chapters 2 to 7 | 9 units, 90 hours |
| **2. Lecture notes** | One page per topic, written from memory, kept in `02_lectures/` as they are written | Derivations before formulas |
| **3. Sections** | [Whiteboard drills](03_recitations/WHITEBOARD_DRILLS.md) | 70 hours of problems, aloud and timed |
| **4. Problem sets** | 8 sets, typeset with full solutions: 5 on Shreve, 3 on simulation and hedging | 60 hours of written work |
| **5. Exams** | [Exam papers](05_exams/EXAM_PAPERS.md) | 20 hours for the readiness papers and the two defences |

**Books to bring.** Both are needed when quarter 10 starts.

| Book | Edition |
| :--- | :--- |
| Steven E. Shreve, *Stochastic Calculus for Finance II: Continuous-Time Models* | Springer, 2004 |
| Xinfeng Zhou, *A Practical Guide to Quantitative Finance Interviews* | 2020 paperback, ISBN 9781735028804 |

The chapter pointers in the reading units were written without the books in hand and are to be confirmed when they arrive.

---

## III. Topic progression

| Weeks | Theory | Problems |
| :-: | :--- | :--- |
| **1-2** | Brownian motion, quadratic variation, martingales | Brain teasers |
| **3-4** | The Itô integral and Itô's formula | Calculus and linear algebra |
| **5-6** | Girsanov's theorem and risk-neutral pricing | Probability |
| **7-8** | Stochastic differential equations, Feynman-Kac | Random walks, Markov chains, optimal stopping |
| **9-10** | Barriers, maxima and path-dependent claims | Options, hedging, simulation |
| **11** | The readiness paper | Two practice sets of 12 |
| **12** | The past final, on camera | The Green Book sitting, on camera |

**Why quarter 10.** Quarters 1 to 9 had 75 free hours between them, and this course needs 240. It takes 20 hours a week and leaves the rest of the cap for anything that slipped.

---

## IV. Completion and outside assessment

- **Pass bar:** Two recorded defences, each on material picked by the public beacon when the recording starts. Theory: a past university final in stochastic calculus, sat closed-book in one take inside its own time limit and marked at 70% or higher against the published solutions. Problems: 12 problems from Zhou's Green Book, two from each of its six problem chapters, solved aloud at a whiteboard in 90 minutes with no notes and no AI help, at least 9 of them right against the book's printed solutions.
- **Stretch:** A second picked set from the Green Book at 11 of 12, and a second past final at 80%.
- **Readiness check before the outside assessment:** The Regina 2009 midterm at 75%, timed and closed-book, and two practice sets of 12 Green Book problems at 9 or better.
- **Recorded defences needed:** 2, one of each kind. Each is registered before it starts and published whether it passes or fails. The papers and the ten problem sets the beacon picks from are listed in [`ledger/defence_bank.json`](../ledger/defence_bank.json).
- **Pass mark for the defences:** Theory: 70% or higher against the published solutions of the picked paper. Problems: at least 9 of the 12 picked problems right against the book's printed solutions inside 90 minutes, the reasoning spoken aloud.
- **Reading units and tests:** [`reading/STO-601/`](../reading/STO-601/README.md). Each core source is split into units with a closed-book test; `make reading` shows which are open.
- **Where the result is recorded:** [`ledger/external_proofs.json`](../ledger/external_proofs.json), with a link anyone can open. Units count as earned only once that link exists. See [`00_REQUIREMENTS.md`](../00_REQUIREMENTS.md).
- **Harder problems:** [`00_ADVANCED_PROBLEMS.md`](../00_ADVANCED_PROBLEMS.md#sto-601).
