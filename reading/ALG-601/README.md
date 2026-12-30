# ALG-601: Reading and Problem Sets

Generated from [`literature/ALG-601.json`](../../literature/ALG-601.json). Course page: [`07_algorithmic_thinker/README.md`](../../07_algorithmic_thinker/README.md). How a unit is worked: [`reading/README.md`](../README.md).

The reading gives the proofs and the hand-traced algorithms behind the contest rating, and rehearses the written style of the MIT finals. Practice on the judge is counted outside these 70 hours.

4 core source(s), 13 units, 70 of the course's 300 hours. A sitting is 15 points; 12 passes.

## Sources

| Source | Authors | Kind | Tier | Why it is listed | Reading guide |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [Competitive Programming 4: Book 1](cp4_book1.md) | Steven Halim, Felix Halim, Suhendry Effendy | book | Core | The contest core: sizing, the hand-written data structures, the four paradigms and the graph algorithms that Codeforces problems up to rating 1600 are built from. | [guide](../../07_algorithmic_thinker/01_readings/digests/01_competitive_programming_4_book_1_steven_halim_felix_halim_suhendry_e.md) |
| [Competitive Programming 4: Book 2](cp4_book2.md) | Steven Halim, Felix Halim, Suhendry Effendy | book | Core | Mathematics, strings and network flow at the level of a Division 2 problem D; geometry (Chapter 7) and the rare topics (Chapter 9) are left for look-up. | [guide](../../07_algorithmic_thinker/01_readings/digests/02_competitive_programming_4_book_2_steven_halim_felix_halim_suhendry_e.md) |
| [6.006 Introduction to Algorithms (lecture notes, recitations, quizzes)](mit_6006.md) | Erik Demaine, Jason Ku, Justin Solomon | course | Core | Two of the three registered exam papers are 6.006 finals; the notes set the style of answer those papers are marked against. |  |
| [6.046J Design and Analysis of Algorithms (lecture notes and recitations)](mit_6046j.md) | Erik Demaine, Srini Devadas, Nancy Lynch | course | Core | The third registered exam paper is the 6.046J final; these lectures cover what it adds to 6.006 and to the contest reading. |  |
| Algorithm Design | Jon Kleinberg, Éva Tardos | book | Reference | Looked up for full proofs of greedy exchange arguments, flow reductions and NP-hardness when a unit's proof is too brief. |  |
| Competitive Programmer's Handbook | Antti Laaksonen | book | Reference | A free, short second explanation of any contest topic; it repeats the two core books, so it gets no units. |  |
| CSES Problem Set | Antti Laaksonen, University of Helsinki | course | Reference | The problem bank for practice after each unit; it is practice, and its hours sit outside the reading budget. |  |
| Codeforces EDU: ITMO Academy pilot course | ITMO University | course | Reference | Step-by-step problem ladders for binary search, two pointers, union-find and segment trees, used as drills beside units 1 and 2 of Book 1. |  |
| Algorithms for Competitive Programming (cp-algorithms.com, translated from e-maxx.ru) | cp-algorithms contributors | book | Reference | Look-up for an implementation detail of a single algorithm; most of its content is past the 1600 bar. |  |
| Advanced Algorithms and Data Structures | Marcello La Rocca | book | Reference | Consulted for the Bloom filter and sketch projects in the assignments folder; the local copy belongs to SYS-601 and nothing in the pass bar depends on it. |  |
| HackerRank practice problems and timed assessments | HackerRank | course | Reference | One source of unseen problems for the timed 90-minute readiness sets; there is nothing to read. |  |
| Elements of Programming Interviews in Python | Adnan Aziz, Tsung-Hsien Lee, Amit Prakash | book | Not used | Interview calibration only; neither the rating, the exam paper nor the defence is prepared by it, and the local copy belongs to SYS-601. |  |
| AtCoder Regular and Grand Contests | AtCoder Inc. | course | Not used | Named only for the advanced phase that starts after the 1600 bar is met, so it is not part of this course's pass bar. |  |

## Core sources, unit by unit

### Competitive Programming 4: Book 1

Steven Halim, Felix Halim, Suhendry Effendy. Fourth edition, Book 1 (Chapters 1 to 4), published by the authors through Lulu, 2020. Local file, not tracked. Unit pointers: checked against the local copy's table of contents. Prepares: the outside exam or platform, the recorded defence, the readiness check.

[Assignment sheets](cp4_book1.md) · [test forms](cp4_book1.tests.md) · [answer key](cp4_book1.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `ALG-601/cp4_book1/u01` | [Sizing a solution, and the three structures written by hand: union-find, Fenwick tree, segment tree](cp4_book1.md#u01) | Chapter 1, Sections 1.3 and 1.4; Chapter 2, Sections 2.2 to 2.4 | 6 | Q1, week 3 |
| `ALG-601/cp4_book1/u02` | [Complete search, divide and conquer, and binary search on the answer](cp4_book1.md#u02) | Chapter 3, Sections 3.2 and 3.3 | 6 | Q1, week 5 |
| `ALG-601/cp4_book1/u03` | [Greedy choices with exchange arguments, and dynamic programming](cp4_book1.md#u03) | Chapter 3, Sections 3.4 and 3.5 | 7 | Q1, week 7 |
| `ALG-601/cp4_book1/u04` | [Depth-first search, strongly connected components and minimum spanning trees](cp4_book1.md#u04) | Chapter 4, Sections 4.2 and 4.3 | 6 | Q1, week 9 |
| `ALG-601/cp4_book1/u05` | [Shortest paths and graphs with special structure](cp4_book1.md#u05) | Chapter 4, Sections 4.4 to 4.6 | 6 | Q1, week 11 |

### Competitive Programming 4: Book 2

Steven Halim, Felix Halim, Suhendry Effendy. Fourth edition, Book 2 (Chapters 5 to 9), published by the authors through Lulu, 2020. Local file, not tracked. Unit pointers: checked against the local copy's table of contents. Prepares: the outside exam or platform, the recorded defence.

[Assignment sheets](cp4_book2.md) · [test forms](cp4_book2.tests.md) · [answer key](cp4_book2.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `ALG-601/cp4_book2/u01` | [Number theory and counting: modular inverses, divisor functions, binomial coefficients](cp4_book2.md#u01) | Chapter 5, Sections 5.3 and 5.4, with Section 5.8 on matrix power | 6 | Q2, week 4 |
| `ALG-601/cp4_book2/u02` | [String matching: the prefix function, hashing and suffix arrays](cp4_book2.md#u02) | Chapter 6, Sections 6.4 to 6.6 | 6 | Q2, week 8 |
| `ALG-601/cp4_book2/u03` | [Network flow, minimum cuts and bipartite matching](cp4_book2.md#u03) | Chapter 8, Sections 8.4 and 8.5 | 6 | Q2, week 11 |

### 6.006 Introduction to Algorithms (lecture notes, recitations, quizzes)

Erik Demaine, Jason Ku, Justin Solomon. MIT OpenCourseWare, Spring 2020. Free online: https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/. Unit pointers: checked against the publisher's or author's page. Prepares: the closed-book exam paper.

[Assignment sheets](mit_6006.md) · [test forms](mit_6006.tests.md) · [answer key](mit_6006.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `ALG-601/mit_6006/u01` | [Sorting bounds, hashing, and heaps as priority queues](mit_6006.md#u01) | Lectures 1 to 8: introduction, data structures, sorting, hashing, linear sorting, binary trees (two parts, with AVL), binary heaps | 6 | Q4, week 4 |
| `ALG-601/mit_6006/u02` | [Graph search and the four shortest-path settings](mit_6006.md#u02) | Lectures 9 to 14: breadth-first search, depth-first search, weighted shortest paths, Bellman-Ford, Dijkstra, Johnson | 5 | Q4, week 6 |
| `ALG-601/mit_6006/u03` | [Dynamic programming by subproblem design, and what hardness means](mit_6006.md#u03) | Lectures 15 to 19: dynamic programming in four parts (recursive algorithms, subproblems, all-pairs paths and parenthesisation, pseudopolynomial time), then complexity | 5 | Q4, week 9 |

### 6.046J Design and Analysis of Algorithms (lecture notes and recitations)

Erik Demaine, Srini Devadas, Nancy Lynch. MIT OpenCourseWare, Spring 2015. Free online: https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/. Unit pointers: checked against the publisher's or author's page. Prepares: the closed-book exam paper.

[Assignment sheets](mit_6046j.md) · [test forms](mit_6046j.tests.md) · [answer key](mit_6046j.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `ALG-601/mit_6046j/u01` | [Amortised analysis and randomised data structures](mit_6046j.md#u01) | Lectures 5 to 8: amortised analysis; randomisation with matrix-product checking and quicksort; skip lists; universal and perfect hashing | 3 | Q4, week 10 |
| `ALG-601/mit_6046j/u02` | [Reductions and approximation algorithms](mit_6046j.md#u02) | Lectures 16 and 17: P, NP, NP-completeness and reductions; approximation algorithms | 2 | Q4, week 11 |
