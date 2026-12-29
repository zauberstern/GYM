# Curriculum Benchmark: Zauberstern University against the hardest training systems

Researched and written on 2026-12-29. This file reads the program as it is defined in `program.json` on that date and compares it with named programmes in Russia, China, the United States, Singapore and three professions. Nothing else in the repository was changed.

How to read the evidence labels used below:

- **verified**: the figure was read on the linked official page or PDF during this research.
- **snippet**: the figure was quoted from the official page by a search tool, and the page itself was not opened (several official sites refuse automated readers).
- **secondary**: the figure comes from a press or third-party page.
- **derived**: arithmetic done here from verified inputs. The inputs are shown.
- **unverified**: no source was found. The figure is from general knowledge and should not be repeated as fact.

All scores in this file are judgements made by the author of this file from the evidence shown. They are not measurements, and a different careful reader could move any of them by a point.

---

## 1. The answer

**The claim.** "The hardest, most practical and most credible curriculum of any profession, at a level no system in Russia, China, America or Singapore can claim to supersede."

**The number: 5 out of 10, for the program as designed.** The claim does not hold.

**As the program stands today the number is 2 out of 10**, because `ledger/external_proofs.json` lists all twelve courses as pending and `ledger/chain.jsonl` holds one line. A curriculum that nobody has yet passed any part of has no demonstrated difficulty. That is a matter of timing and not a design fault, and the rest of this file scores the design.

Why 5 and not higher, in four sentences:

1. **Volume.** All twelve courses come to 2,955 planned hours. A bachelor's degree at MIT, CMU, Stanford or NUS is about 5,200 to 5,400 hours, the MIPT bachelor is about 6,500 clock hours, the six-year Moscow State mathematics programme is about 9,700, and a seven-year neurosurgery residency is capped at 80 hours a week for seven years.
2. **Depth.** The pass bar for algorithms is a Codeforces rating of 1400. The Tsinghua Yao Class admits students through the national olympiad channel, whose members are the top 50 gold medallists in the country. The hardest content in this program (operating systems, theory, quantitative methods, research) is in four electives that are not on the schedule.
3. **Assessment.** An outside body decides the result in 2 of 12 courses (AWS and CFA Institute), which is 480 of 2,955 hours. In the other ten the student sets the task bank, runs the recording and, where there is a score, marks it.
4. **Peers and feedback.** There are none by design. Every comparator on the list surrounds the student with stronger people and with experts who correct work.

Why 5 and not lower:

1. **Practical output.** A storage engine with crash and simulation tests, failure labs that run from one command, two proctored cloud certifications and timed model builds are closer to working practice than much of a theory-heavy degree.
2. **Honest record keeping.** Pass bars registered before the outcome, failures published next to passes, outside timestamps, and a public audit command. No comparator in this file publishes an individual student's failed attempts. In this one respect the program is ahead of all of them.
3. **Sustainability.** A 45-hour cap with a rest day is built on the research the plan cites. Residency is not.
4. **The slack in the plan.** Quarters 4 to 8 use 10 of the 45 capped hours a week. The largest single weakness (volume and depth) can be reduced without breaking any rule the owner has set. Section 6 shows how.

**The honest ceiling.** With the ten changes in section 6 the design reaches about 6 out of 10. It cannot go much past 6.5 while two constraints hold: no other person may be needed, and German has no outside exam. Those two rules cap the assessment and peer scores, and the superlative claim depends on both. A solo program can be hard, practical and checkable. It cannot be the most credible in the world, because credibility is granted by other people.

A claim the program can make truthfully once results exist: "A self-run program of about 3,000 to 3,500 hours whose results are either proctored in person or defended on camera on randomly picked material, with every failure published." That is a rare and respectable thing. It is a different thing from a Yao Class degree.

---

## 2. What was assessed

The program as defined in `program.json`:

| Group | Courses | Hours | Units |
| :--- | :--- | :---: | :---: |
| Core, scheduled | `ALG-601`, `SYS-601`, `CLD-502`, `GER-402`, `DBS-701`, `FIN-501`, `MUS-101`, `FIN-502` | 2,115 | 70.5 |
| Advanced, not scheduled | `SIL-701`, `THY-801`, `QNT-801`, `RES-901` | 840 | 28 |
| **All twelve** | | **2,955** | **98.5** |

Derived facts used in the scoring:

- **Hours by field (all twelve courses).** Computing 1,650 (810 core, 840 elective). German 900. Finance 360. Piano 45.
- **Hours by evidence tier.** A1 (proctored in person): 480 hours, 16% (`CLD-502`, `FIN-502`). A2 (account-bound rating plus defence): 180 hours, 6% (`ALG-601`). B (artifact plus recorded defence): 2,295 hours, 78%.
- **Weekly load.** 44.25, 40.75 and 41.25 hours in quarters 1 to 3, then 10 hours a week of German in quarters 4 to 8 (`00_SCHEDULE.md`).
- **Unused cap.** Quarters 4 to 8 leave 35 hours a week free for 60 weeks, which is 2,100 hours under the owner's own cap.
- **Missing from the syllabus.** No course in calculus, linear algebra, probability or discrete mathematics. Every university comparator below requires them.

---

## 3. Comparators and sources

### 3.1 Workload on one scale

Hours are total student workload (class plus self-study) where the institution defines its units that way.

| System | Official unit rule | Requirement | Workload in clock hours | Label |
| :--- | :--- | :--- | :---: | :--- |
| **Zauberstern, all twelve courses** | 1 unit = 30 hours | 98.5 units | 2,955 | from `program.json` |
| **Zauberstern, scheduled core** | same | 70.5 units | 2,115 | from `program.json` |
| European bachelor (ECTS) | 1 credit = 25 to 30 hours, 60 a year [G1] | 180 credits | 4,500 to 5,400 | verified, derived |
| MIT SB, Course 6-3 | 1 unit = about 14 hours a term [U1] | average 48 units a term for 8 terms [U4] | about 5,400 | verified, derived |
| CMU BS Computer Science | 1 unit = 1 work-hour a week for a semester [U9] | 360 units [U8] | about 5,400 (15-week semester assumed) | verified, derived |
| Stanford BS Computer Science | 1 unit = about 3 hours a week [U13] | 180 quarter units [U12] | about 5,400 (10-week quarter assumed) | verified, derived |
| Caltech BS | units = weekly hours in class, lab and preparation [U17] | 486 units over 12 terms [U15] | about 4,900 (10-week term assumed) | verified, derived |
| NUS BComp Computer Science | 1 unit = 2.5 hours a week [S2] | 160 units [S1] | about 5,200 (13-week semester assumed) | verified, derived |
| Tsinghua Yao Class | 16 class hours per credit, 2 hours outside per class hour [C10] | 151 credits [C1] | about 5,400 to 7,200 (depends on a 45 or 60 minute class hour) | verified, derived |
| MIPT bachelor (applied mathematics and physics) | 240 credit units, at least 6,072 contact hours [R1] | 4 years | about 6,500 (36 academic hours per unit, 45 minutes each) | verified, derived |
| Moscow State, Mechanics and Mathematics, specialist | 1 unit = 36 academic hours [R2] | 360 units, 6 years [R2] | about 9,700 | verified, derived |
| Yandex School of Data Analysis | "30 hours a week" [R3] | 2 years, 4 semesters | about 1,900 (32 teaching weeks a year assumed) | verified, derived |
| CFA charter | about 300 hours recommended per level [P8] | 3 exams plus 4,000 hours of qualifying work [P9] | about 900 study plus 4,000 work | snippet |
| US neurosurgery residency | at most 80 hours a week averaged over 4 weeks [P1] | 84 months [P2] | up to about 27,000 (48 working weeks a year assumed, at the cap) | verified, derived |

Reading: on hours alone the full twelve-course program is a little over half of one bachelor's degree, about 30% of the six-year Moscow programme, and about a tenth of a surgical residency at its cap. The computing part (1,650 hours) is about two thirds of the major-only portion of MIT 6-3 (177 to 183 units, about 2,500 hours [U3]), and only if all four unscheduled electives are done.

### 3.2 Russia

| Item | Finding | Label |
| :--- | :--- | :--- |
| MIPT bachelor, 03.03.01 | 4 years, 240 credit units, at least 6,072 contact hours, 41 weeks of exam periods across the programme. Taught partly at base organisations by working research scientists. Two state exams (physics, mathematics) plus a thesis defence [R1] | verified (archived copy of the official programme document) |
| MIPT weekly contact | About 52 academic hours per teaching week (6,072 divided by 117.67 teaching weeks) | derived |
| MIPT intake | 1,092 enrolled, mean state exam score 97.6, about 54% admitted without exams as olympiad winners [R9] | secondary, year uncertain |
| Moscow State, Mechanics and Mathematics | 6-year specialist degree, 360 units, a state exam on core analysis plus a thesis, at least 32 units of research practice [R2] | verified |
| Oral exams by drawn ticket at both | Commonly reported | unverified |
| Yandex School of Data Analysis | 2 years, evening classes, "30 hours a week", free, 2,390 graduates in 19 years, no fixed number of places [R3] [R4] | verified |
| School of Data Analysis competition | About 17 applicants per place [R10] | secondary |
| All-Russian Olympiad | About 7 million participants a year across stages; 674 winners and 3,343 prizewinners at the 2025 final [R5] | verified on a state-affiliated page |
| Olympiad to university | Winners and prizewinners of the final stage are admitted without entrance exams for four years (Federal Law 273, article 71) [R6] | verified on a legal-text mirror |
| ICPC World Finals | ITMO has 7 titles [R7]. St Petersburg State has 5 [R11] | verified for ITMO, secondary for the other |
| Old federal load norm | At most 54 academic hours a week including self-study, 60 units a year (2010 standard, since replaced; the current standard has no weekly cap) [R8] | verified |

What makes this system hard: selection through a seven-million-entrant olympiad funnel, about 50 contact hours a week, repeated oral examination by faculty, and research at working institutes inside the degree.

### 3.3 China

| Item | Finding | Label |
| :--- | :--- | :--- |
| Yao Class credits | 151 credits: 47 general, 69 major, 35 practice [C1] | verified |
| Yao Class mathematics and physics | Calculus (two courses), linear algebra, abstract algebra, probability or numerical analysis, two physics courses, 29 credits [C1] | verified |
| Yao Class core | Computer systems, algorithm design, theory of computation, quantum computer science, then choices among architecture, databases, operating and distributed systems, game theory, cryptography, machine learning [C1] | verified |
| Yao Class research | 5-credit project block, 9-credit research practice, 15-credit thesis; the final year is spent in research at an outside university or institute [C1] [C2] | verified |
| Yao Class teaching language | All core courses taught in English [C3] | verified |
| Yao Class selection | Olympiad admissions plus a second-round selection inside Tsinghua [C3] | verified |
| Yao Class size | About 31 to 37 a year (587 graduates over 16 cohorts) [C3] | derived |
| Yao Class output | 485 papers by undergraduates to the end of 2023; about 87% of the first 407 graduates went on to graduate study [C2] [C3] | verified |
| Peking Turing Class | 141 credits, mathematics-department analysis and algebra, two required research practice courses, research rotation [C4] | verified |
| Turing Class size | About 30 chosen each year from first-year students [C5] | secondary |
| Gaokao entrants | 12.9 million in 2026 [C6]; 13.35 million in 2025 [C7] | verified, snippet |
| Tsinghua intake | About 4,000 new undergraduates in 2025 [C8] | verified |
| Informatics olympiad | Top 50 gold medallists form the national training team, 4 go to the IOI; training-team members qualify for guaranteed admission [C9] [C11] | verified |
| China at the IOI | 109 gold medals in 38 participations [C12] | verified |
| Yao Class weekly load | First-year spring recommends 29 credits, which the credit rule turns into about 29 class hours plus 58 hours outside a week | derived |

What makes this system hard: a class of about 35 drawn from roughly 13 million school leavers, a peer group made of national medallists, a year of supervised research, and a published record of what its graduates went on to do.

### 3.4 United States

| Item | Finding | Label |
| :--- | :--- | :--- |
| MIT load | 17 General Institute Requirements [U2]; 180 to 198 units beyond them for Course 6-3 [U3]; 48 units a term is normal progress [U4] | verified |
| MIT admission | 1,334 admitted of 29,281 applicants for fall 2025, 4.6% [U5] | verified, derived |
| MIT 6.5840 Distributed Systems | 12 units; labs: MapReduce, key/value server, Raft, replicated key/value, sharded key/value; midterm and final are 40% of the grade [U6] [U7] | verified |
| MIT 6.1810 Operating Systems | Nine xv6 labs; "You must submit all labs in order to pass"; two exams [U18] | verified |
| CMU BS Computer Science | 360 units; 15-213, 15-210, 15-251, 15-451, 15-445 at 12 units each [U8] [U10] | verified |
| CMU 15-213 | 9 labs, closed-book midterm and final [U11] | verified |
| CMU 15-445 | Four projects, homework, midterm and final [U19] | snippet |
| Stanford | 180 units; CS PhD students must pass a qualifying exam by the end of year three and may sit it only twice [U12] [U14] | verified |
| Caltech | 486 units; every student takes three terms of mathematics and three of physics; admission 3.8% for fall 2025 [U15] [U16] [U20] | verified, derived |
| Caltech honor system | Take-home exams are standard and proctoring is discouraged [U21] | verified |
| Putnam competition | Median score 2 of 120 among 3,988 entrants in 2024 [U22] | snippet |

One finding cuts in the program's favour. Caltech examines by unproctored take-home papers under an honor code, so an unproctored assessment is not by itself disqualifying. The difference is that a faculty member sets and marks the Caltech paper, and the student did not write the question bank.

### 3.5 Singapore

| Item | Finding | Label |
| :--- | :--- | :--- |
| NUS Computer Science | 160 units; normal load 20 units, which is 50 hours a week by the university's own rule [S1] [S2] [S3] | verified, derived |
| NUS industry requirement | 6 to 12 units of compulsory industry experience; a 6-month internship is 12 units [S1] | verified |
| NUS Turing Programme | By invitation only [S3] | verified |
| NTU Computer Science | 135 academic units; A-level grade profile AAB/C at the 10th percentile and AAA/A at the 90th; 487 places [S4] [S5] | verified |
| NTU internship | Compulsory, 20 weeks [S6] | snippet |
| Public Service Commission scholarships | 74 awarded in 2026; psychometric and game-based assessments, a psychologist interview, then a panel interview; a bond of 4 to 6 years [S7] [S8] [S9] | verified |
| President's Scholarship | 2 recipients in 2026 [S10] | verified |
| A-level cohort | 10,977 candidates in 2025 [S11] | verified |

What makes this system hard is less the syllabus than the combination: a 50-hour nominal week, a compulsory half-year in industry, and for the scholarship track a multi-stage selection followed by years of bonded service where performance is judged at work.

### 3.6 Professions

| Item | Finding | Label |
| :--- | :--- | :--- |
| Residency hours | At most 80 hours a week averaged over four weeks, 24-hour shifts plus 4 hours for handover, one day off in seven [P1] | verified |
| Neurosurgery | 84 months of residency [P2]; oral board exam in three 45-minute sessions [P3] | snippet |
| USMLE first-time pass rates, US MD schools | Step 1 93%, Step 2 CK 98%, Step 3 96% [P4] | verified |
| Resident burnout | Burnout symptoms in 45.2% of 3,574 second-year residents [P5]; 35.7% pooled across 26 studies [P6] | verified in abstracts |
| Actuarial associate (SOA) | 6 exams, 3 validations, modules and a professionalism course [P10] | verified |
| Actuarial pass rates | Exam P 46.7% (July 2026), Exam FM 45.7% (August 2026) [P11] [P12]; fellowship exams 42.6% to 60.1% in 2026 [P13]; Casualty Actuarial Society upper exams 30.8% to 45.3% in autumn 2025 [P14] | snippet |
| Actuarial study time | "100 hours per exam hour" is a rule of thumb on the profession's careers site, not a requirement [P15] | snippet |
| Years to actuarial fellowship | Often said to be 7 to 10 | unverified |
| CFA pass rates | August 2026: Level I 43%, Level II 45%, Level III 47% [P7]. Ten-year averages 41%, 45%, 52% [P8] | snippet, verified |
| CFA charter | 4,000 hours of qualifying work over at least 36 months [P9] | snippet |
| AWS SAA-C03 | Pass 720 of 1,000, 65 questions, 130 minutes, one year of experience recommended [P16] | verified |
| AWS SAP-C02 | Pass 750, 75 questions, 180 minutes, two or more years recommended [P17] | verified |
| AWS pass rates | Not published | verified absent |
| Trading firm training | One firm's job posting describes a "year-long firmwide educational curriculum" [P18]. No firm publishes an acceptance rate | verified, otherwise no data |
| Piano grades | ABRSM Grade 1 is regulated at Level 1 with 60 hours of total qualification time; Grade 8 is Level 3 with 320 [P19] [P20] | snippet |
| German | The US Foreign Service Institute lists about 36 weeks of class for German; the class-hour figure is 828 on the current page and 900 on archived pages [P21]. Goethe-Institut guidance for C2 is at least 1,000 teaching units of 45 minutes [P22]. The Goethe C2 exam has four modules and a pass mark of 60% in each [G3] | snippet, verified for the exam rules |

Two points for the comparison. First, the program already contains pieces of two of these pipelines: CFA Level I is the first of three exams and carries no work requirement, and the two AWS exams are real professional certifications. Second, the professions set the standard for assessment strength: an outside body writes the paper, proctors it, publishes the pass rate, and fails more than half the room at actuarial and CFA exams.

### 3.7 Other systems checked

| Item | Finding | Label |
| :--- | :--- | :--- |
| India, JEE Advanced 2026 | 187,389 registered, 56,880 qualified [O1]; about 18,951 institute seats | verified; seats secondary |
| France, Ecole Polytechnique 2025 | 5,434 registered for 431 places for French candidates [O2] | verified |
| France, preparatory class hours | About 28 to 30 class hours a week plus weekly oral tests | unverified |

---

## 4. Scores by dimension

Scale: 10 is the strongest example found anywhere in this research on that dimension. Scores for the program are for the design in `program.json`.

### 4.1 Depth and difficulty of content: 6

- **For.** `DBS-701` asks for a from-scratch engine with crash recovery and deterministic simulation tests, which goes past the four projects on a prepared codebase in CMU 15-445. `GER-402` targets C2 in four skills, the top of the European scale. The four electives use graduate-level texts and published course test suites (rCore, minidecaf, CS144). AWS SAP-C02 assumes two or more years of experience.
- **Against.** The algorithms bar is 1400, the entry of the "Specialist" band. Its percentile among active rated users is probably in the low 70s, and that estimate is unverified. The Yao Class and MIPT intakes are olympiad medallists, who sit far above it. There is no mathematics foundation. CFA Level I is the first and easiest of three levels. Piano is a beginner course by its own title, well below ABRSM Grade 8. The deepest courses are unscheduled, so today they count for nothing.
- **Comparators.** Yao Class and Moscow State mathematics 9.5. Neurosurgery 9. MIT 8.5. Actuarial fellowship 8.5. NUS 7.5. CFA charter 6.5.

### 4.2 Breadth: 7

- **For.** Computing, finance, a language to C2 and an instrument is a wider spread of fields than most single degrees. It matches the general-education idea behind MIT's 17 institute requirements.
- **Against.** Inside computing the spread is narrow: no mathematics, no hardware, no security course, no human-facing subject. Breadth across fields was bought by cutting foundations.
- **Comparators.** MIT 8. NUS 7.5. Yao Class 7. Moscow State mathematics 6.5. Professions 4 to 5.

### 4.3 Volume of work: 4.5

- **For.** Quarters 1 to 3 run at 41 to 44 hours a week, which is in the range of MIT's nominal 48 and NUS's 50.
- **Against.** That intensity lasts 36 weeks. The total is 2,115 hours scheduled and 2,955 with electives, against 5,200 to 5,400 for a bachelor's degree and far more for the Russian programmes and residency (table 3.1).
- **Comparators.** Neurosurgery 10. Moscow State mathematics 9.5. Yao Class 8.5. MIT and NUS 7.5. Actuarial fellowship 7. CFA charter 6.5.

### 4.4 Strength of assessment: 4

- **For.** Two courses are decided by proctored outside exams, one of which (CFA Level I) fails 57% of candidates. Codeforces decides the algorithms rating. Pass bars are registered and timestamped before outcomes, every attempt is listed, and the beacon stops the student choosing the defence material on the day. This precommitment is stricter than anything the universities above publish about a single student.
- **Against.** For ten courses no outside party judges the work. The recorded defence has no stated pass mark: `defence_rule` in `program.json` says how a defence is run and nothing about what failing one looks like. The student writes `ledger/defence_bank.json`, so the random pick is from a self-written list. German C2 is scored by the student against descriptors, with an AI model asking questions that the verification page itself says is not an independent judge. No pass rate exists, because no cohort exists.
- **Comparators.** Neurosurgery boards, actuarial and CFA exams 9 to 9.5. MIPT and Moscow State 8.5. Yao Class 8. MIT, NUS 7.5.

### 4.5 Practicality: 7

- **For.** Every computing course ends in something that runs. Failure labs with postmortems, crash-tested storage code, Terraform labs and timed spreadsheet builds are working skills. The AWS exams are the same ones employers ask for.
- **Against.** Nothing in the program is used by anyone. NUS and NTU require a 20-week to 6-month placement. Residency is practice on real patients under supervision. A trading firm's year of training is done on a live desk. No bar here involves a real user, a real outage or a real deadline set by someone else.
- **Comparators.** Neurosurgery 10. NUS 8.5. MIT 8. Actuarial fellowship 7.5. Yao Class and CFA charter 7. Moscow State mathematics 6.5.

### 4.6 Credibility to an outsider: 4

- **For.** The AWS badges and the CFA result are recognised anywhere without explanation. The audit, the timestamps and the published failures are good answers to a sceptic who is willing to spend twenty minutes.
- **Against.** Most outsiders spend twenty seconds. The name carries no accreditation, no alumni and no history, and the program says so itself. Ten of twelve results are recordings a reader must watch to trust. Today there are no results at all.
- **Comparators.** MIT and neurosurgery 10. Yao Class and actuarial fellowship 9.5. CFA charter 9. NUS and MIPT 8.5.

### 4.7 Feedback and peer environment: 3

- **For.** Codeforces ranks the student against tens of thousands of people every contest. Autograders and exam bodies give feedback that cannot be argued with. AI tools give fast first-pass critique.
- **Against.** No peers, no teacher, no one who is better at the subject and reads the work. The plan's own method table cites deliberate practice with expert feedback as the mechanism of skill, and the program has no expert. A Yao Class student sits among about 35 national medallists for four years.
- **Comparators.** Yao Class 10. MIT 9.5. MIPT and neurosurgery 9. NUS 8. Actuarial fellowship 5. CFA charter 4.

### 4.8 Sustainability: 7.5

- **For.** The 45-hour cap, 4 hours of deep work, 7 hours of sleep and one rest day are each tied to a cited study, and missed weeks move milestones in place of raising hours. This is the one dimension where the program is the best on the list.
- **Against.** Finishing alone is the open risk. Completion of self-paced online courses is low (the commonly quoted figure is a few percent; the study is cited at [P23], and the percentage itself is unverified here). The program has no one who notices a missed week except its own audit.
- **Comparators.** CFA charter 7. NUS 6.5. MIT and actuarial fellowship 6. Yao Class and the Russian programmes 5. Neurosurgery 2.5, on the burnout data at [P5].

### 4.9 Summary table

| Dimension | Zauberstern (design) | Yao Class | MIPT and Moscow State | MIT 6-3 | NUS CS | Neurosurgery | Actuarial fellowship | CFA charter |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Depth and difficulty | 6 | 9.5 | 9.5 | 8.5 | 7.5 | 9 | 8.5 | 6.5 |
| Breadth | 7 | 7 | 6.5 | 8 | 7.5 | 5 | 4 | 5 |
| Volume | 4.5 | 8.5 | 9.5 | 7.5 | 7.5 | 10 | 7 | 6.5 |
| Assessment | 4 | 8 | 8.5 | 7.5 | 7.5 | 9.5 | 9.5 | 9 |
| Practicality | 7 | 7 | 6.5 | 8 | 8.5 | 10 | 7.5 | 7 |
| Credibility | 4 | 9.5 | 8.5 | 10 | 8.5 | 10 | 9.5 | 9 |
| Feedback and peers | 3 | 10 | 9 | 9.5 | 8 | 9 | 5 | 4 |
| Sustainability | 7.5 | 5 | 5 | 6 | 6.5 | 2.5 | 6 | 7 |
| **Mean** | **5.4** | **8.1** | **7.9** | **8.1** | **7.7** | **8.1** | **7.1** | **6.8** |

The owner's claim has three parts. Hardest (mean of depth, volume, assessment): 4.8. Most practical: 7. Most credible: 4. The mean of the three is 5.3, which rounds to the headline 5.

### 4.10 What the number does not measure

1. **The student.** It scores a document. It says nothing about ability, and a strong student can go further on a modest plan than a weak one on a great plan.
2. **Outcomes.** Whether the program leads to the job, the fluency or the income it is meant to.
3. **Fit.** The comparators are built for 18-year-olds who study full time for four to seven years at someone else's expense, or for licensed professions. This program is built for one working-age adult in about two years. Losing on volume to a six-year degree is partly a consequence of that choice and not a mistake.
4. **Efficiency.** Skill gained per hour. Nothing here shows that 5,400 institutional hours teach twice what 2,955 focused ones do.
5. **Access.** The Yao Class takes about 35 people a year from one country. A program anyone can start scores zero on selectivity and that is a virtue of a different kind.
6. **Precision.** The scores are one reader's judgement. Read 5 as "between 4.5 and 6".

---

## 5. Strengths and weaknesses of the present design

**Strengths**

- Results, workload and ceremony are kept apart, and rank cannot rise without outside results.
- Every pass bar is registered before the attempt and every failure stays visible.
- Proctored, in-person sittings are required where an exam body offers them.
- Computing courses end in running artifacts with public CI.
- The workload limits are evidence-based and enforced by the scoring rules (no XP above the cap).
- The plan states its own limits in `00_VERIFICATION.md` more candidly than most institutions do.

**Weaknesses**

- Half the volume of one degree, and the deepest 840 hours are not scheduled.
- No mathematics foundation.
- Ten courses with no outside judge and a defence with no pass mark.
- Self-written defence bank; self-scored German.
- An algorithms bar below what the strongest comparators require at entry.
- Nothing operated for real users.
- No peers and no expert feedback.
- Zero results to date.

---

## 6. The ten changes with the highest return

Ranked by gain per hour of effort. "Setup" is the time to change files and tools. "Study" is new study time the change commits the student to. Every change keeps the 45-hour and 4-hour caps, needs no other person, leaves German without a certificate, and leaves the ceremony alone. Each pass-bar change goes through `python3 scripts/gym_commit.py target` first, as rule 4 in `CONTEXT.md` requires.

Budget check: quarters 4 to 8 have 2,100 unused hours under the cap. Changes 1, 4, 6 and 9 together commit 1,320 of them and leave about 780 in reserve.

### 1. Put the four advanced electives on the schedule

- **What changes.** In `program.json`, fill `quarters` for `SIL-701`, `THY-801`, `QNT-801` and `RES-901` across Q4 to Q8 (for example 20 hours a week of electives beside 10 of German, with `RES-901` last). Update the quarter table and milestones in `00_SCHEDULE.md` and the sentence "These are not scheduled" in `00_REQUIREMENTS.md`.
- **Gain.** Volume 4.5 to 5.5. Depth 6 to 7. The program's hardest content starts to count. Scheduled hours rise from 2,115 to 2,955.
- **Effort.** Setup 3 hours. Study 840 hours, already budgeted in `program.json`.
- **Pros.** Uses time the cap already allows. No new material to design. Turns a 9-month plan with a long German tail into a two-year program.
- **Cons.** Removes the rule that an elective opens only after core results, so a slip in the core now collides with elective time. Weeks rise from 10 to about 30 hours in Q4 to Q8, which is a real change to daily life.
- **Evidence.** Table 3.1. Yao Class core list [C1]. Quarters 4 to 8 at 10 hours a week in `00_SCHEDULE.md`.

### 2. Give every recorded defence a pass mark that can be failed

- **What changes.** Add `defence_rule.pass_criteria` to `program.json` and a matching section in `00_VERIFICATION.md`: for each course, an objective outcome that a viewer can check (for `DBS-701`: the requested change compiles and the named tests pass inside the time limit; for `SYS-601`: a published checklist with a minimum count; for `FIN-501` the existing zero-check rule). Record `result: pass` or `fail` in the commitment register and show the defence failure count on the dashboard. Have `scripts/gym_audit.py` reject a pass with no recorded score.
- **Gain.** Assessment 4 to 4.5. Credibility up by half a point once the first failure is published.
- **Effort.** Setup 10 hours. Study none.
- **Pros.** Cheapest fix to the largest hole. A test nobody can fail is not a test, and every profession in section 3.6 publishes its failure rate.
- **Cons.** Checklists reward covering items over judgement. The student still writes the criteria, so this narrows the gap and does not close it. Published failures are uncomfortable.
- **Evidence.** Pass rates at [P7], [P11] to [P14]. Stanford's two-attempt limit [U14]. The absence of any pass mark in `defence_rule`.

### 3. Sit published university exams, closed-book, on camera

- **What changes.** For `ALG-601`, `SYS-601`, `DBS-701`, `SIL-701` and `THY-801`, add to `pass_bar` in `program.json`: "one past final exam from a named public course, picked by the beacon from a registered list of papers with published solutions, sat closed-book in one recorded take, marked against the published solutions, 70% or higher". Add the paper lists to `ledger/defence_bank.json` and the rule to `00_REQUIREMENTS.md`. `THY-801` already names such an exam as readiness; this moves it into the bar.
- **Gain.** Assessment 4.5 to 5. Depth gains a direct yardstick: the same paper MIT or CMU students sat.
- **Effort.** Setup 8 hours. Study about 3 hours per course for the sitting; preparation is the course itself.
- **Pros.** The questions and the marking scheme are written by an outside faculty, which removes the self-written-bank problem for these courses. Any viewer can re-mark the paper. Needs nobody's consent.
- **Cons.** Old papers and solutions are public, so prior exposure is possible; the beacon pick from a list of several years limits this and does not remove it. Marking long answers against a key still involves judgement. 70% is an arbitrary line until the first sittings show where it should be.
- **Evidence.** MIT 6.5840 and 6.1810 exam weights [U7] [U18]. CMU 15-213 closed-book exams [U11]. Whether each course still publishes past papers with solutions was not checked here: unverified, confirm per course before registering.

### 4. Add a mathematics foundation course with a proctored actuarial exam

- **What changes.** New course in `program.json`, for example `MTH-501` "Probability, Linear Algebra and Discrete Mathematics", 300 hours, `tier: A1`, `examiner: Society of Actuaries (test centre)`, `pass_bar: SOA Exam P passed, plus one recorded closed-book linear algebra paper from a public course`. New folder, new row in `00_REQUIREMENTS.md` and `00_SCHEDULE.md` (Q4 to Q5), and it becomes a prerequisite of `QNT-801` and `THY-801`.
- **Gain.** Depth 7 to 7.5. Assessment up half a point: a third proctored body, and the share of hours under tier A1 rises from 16% to about 24%. Closes the clearest gap against every university on the list.
- **Effort.** Setup 6 hours. Study 300 hours. Exam fee applies.
- **Pros.** Exam P is open to anyone who registers, is sat at a test centre and fails more than half of candidates. It gives `QNT-801` the probability it assumes.
- **Cons.** 300 hours is the profession's rule of thumb and not a requirement, so the budget is a guess. Exam P covers probability only; linear algebra and discrete mathematics still rest on a recorded paper. It is an actuarial credential the student may never use as such.
- **Evidence.** Yao Class 29 mathematics and physics credits [C1]. Caltech core [U16]. Exam P pass rate 46.7% [P11]. Study-time rule of thumb [P15]. Test-centre delivery of Exam P was not re-checked here: unverified.

### 5. Replace self-designed checks with public checkers where they exist

- **What changes.** `SYS-601` `pass_bar` in `program.json`: add "all six Gossip Glomers challenges passing under the Maelstrom checker in public CI". `DBS-701`: add "an Elle history check with zero anomalies at the claimed isolation level in CI", moving it up from the advanced problems. `QNT-801`: add "one closed competition on a public leaderboard platform finished in the top 20%, account registered first" as a tier A2 element. Update `00_REQUIREMENTS.md` and the course READMEs.
- **Gain.** Assessment up about half a point. Practicality 7 to 7.5. Feedback 3 to 3.5, since a checker and a leaderboard are the nearest thing to a peer group the rules allow.
- **Effort.** Setup 6 hours. Study about 60 hours, absorbed inside the existing course budgets by dropping one self-designed lab in each.
- **Pros.** Someone else wrote the test, and it is known to catch real bugs. Results are binary and reproducible by a stranger.
- **Cons.** Public challenges have public solutions, so these stay tier B or A2 and still need the defence. Leaderboard results are account-bound. Checker versions change.
- **Evidence.** MIT 6.5840 grades on lab test suites [U7], and its course policy asks students not to publish solutions (unverified here), which is why a public challenge set is proposed in its place. The Gossip Glomers and Elle references are at [X1] and [X2] and were not re-read during this research: unverified.

### 6. Raise the algorithms bar to 1600 and budget for it

- **What changes.** `ALG-601` in `program.json`: `pass_bar` to "at least 20 rated contests and a rating of 1600 or higher (Expert)", `stretch` to 1900 (Candidate Master), `hours` from 180 to 300, with the extra 120 hours placed in Q4 `quarters`. Update `00_REQUIREMENTS.md`, the basis row for the hour budget, and the course README (which still shows tier "A" where `program.json` says A2).
- **Gain.** Depth up about half a point on the course the plan ranks first.
- **Effort.** Setup 2 hours. Study 120 hours.
- **Pros.** Moves the bar from roughly the low 70s percentile to roughly the mid 80s of active rated users. Twenty contests make the rating far harder to reach by luck.
- **Cons.** The percentiles are estimates from a community post and are unverified. No reliable data links hours to rating, so 300 hours may not be enough and the course could stay open for a long time. A rating remains account-bound.
- **Evidence.** Rating bands and distribution [R12] [R13]. Olympiad selection for the Yao Class [C3] [C9]. ITMO's seven world titles [R7].

### 7. Make the German defences as objective as the no-certificate rule allows

- **What changes.** `GER-402` `pass_bar` in `program.json`: reading and listening are sat on a published C2 model paper with its official answer key, picked by the beacon, scored 60% or higher (the pass mark the Goethe-Institut uses per module). Writing and speaking are scored on a published rubric by two different AI models run blind to each other, prompts and full outputs published, with both required to place the work at C2, and a second run a year later moved from `stretch` into the bar. Record the scoring method in `00_VERIFICATION.md` and the paper list in `ledger/defence_bank.json`.
- **Gain.** Assessment up a little for the course that is 30% of all hours.
- **Effort.** Setup 10 hours. Study none beyond the plan.
- **Pros.** Half of the German result becomes a keyed score anyone can recount. Keeps the owner's decision on certificates.
- **Cons.** This is the weakest fix on the list, and it should be read that way. Few C2 model papers are public, so the beacon picks from a short list the student may have seen. AI scoring of writing and speaking is not validated against trained raters, and no source was found showing that it is. The only strong evidence of C2 is a proctored exam, which the owner has ruled out; that choice costs about half a point of assessment and one point of credibility on this course, and no design inside the rules recovers it.
- **Evidence.** Goethe C2 module structure and 60% pass mark [G3]. CEFR descriptors [G4]. Limit 7 in `00_VERIFICATION.md`.

### 8. Add a yearly comprehensive defence across everything already passed

- **What changes.** New `comprehensive_rule` in `program.json`: at the end of Q4 and Q8, one recorded two-hour session in which the beacon picks three passed courses and one task from each bank, under the pass criteria from change 2. Register it with `make booking`, add it to the milestones in `00_SCHEDULE.md` and to the tiers in `00_VERIFICATION.md`. A failed part reopens that course's review deck; it does not remove earned units.
- **Gain.** Assessment up a little. Credibility up a little, because limit 8 in `00_VERIFICATION.md` ("that the skill persists") gets an answer.
- **Effort.** Setup 6 hours. Study about 6 hours a year.
- **Pros.** Tests retention at a delay, which is what the plan's own cited research says matters. Copies the state exams at MIPT and Moscow State and the qualifying exam at Stanford.
- **Cons.** Samples three courses of up to thirteen. Adds an event that can go badly in public.
- **Evidence.** State exams [R1] [R2]. Qualifying exam [U14]. Spacing and delayed testing references in `00_METHODS.md`.

### 9. Run one service in public for 90 days

- **What changes.** Add to `SYS-601` `pass_bar` (or as a joint requirement of `SYS-601`, `CLD-502` and `DBS-701`): one small service built on the student's own engine, deployed on AWS from the Terraform labs, with a public status page, a stated availability target, weekly load and fault injection, and a published 90-day report with every incident's postmortem. Raise `SYS-601` `hours` from 150 to 210, with the 60 hours in Q4. Update `00_REQUIREMENTS.md` and the course README.
- **Gain.** Practicality 7.5 to 8.
- **Effort.** Setup 4 hours. Study 60 hours. A small monthly cloud bill.
- **Pros.** Replaces lab conditions with elapsed time, real bills and real incidents, the nearest solo equivalent of a placement. Ties three courses into one artifact.
- **Cons.** No real users, so the load is synthetic and nobody is harmed by an outage. Cost runs for three months. A status page can be gamed by choosing an easy target.
- **Evidence.** Compulsory industry experience at NUS and NTU [S1] [S6]. Residency as supervised practice [P1].

### 10. Publish the scale of the program honestly on the public record

- **What changes.** Add a short "How this compares" block to `00_PROGRAM.md` and to the dashboard template in `scripts/build_dashboard.py`: planned hours as a share of a 180-credit bachelor's degree, the share of hours under each evidence tier, the count of attempts failed, and a link to this file. Add `benchmark` fields to `program.json` so the numbers are generated and not typed.
- **Gain.** Credibility up about half a point with careful readers.
- **Effort.** Setup 4 hours. Study none.
- **Pros.** A program that states it is about half a degree in volume, with 16% of hours proctored, is believed on its other claims. Costs almost nothing. Protects against the superlative claim being repeated in public, where one informed reader would sink it.
- **Cons.** Smaller numbers on the front page. Conflicts with the wish for the title in the owner's request.
- **Evidence.** Table 3.1. Section 2. The disclaimer already in `program.json`.

### Projected scores after all ten

| Dimension | Now | After |
| :--- | :---: | :---: |
| Depth and difficulty | 6 | 7.5 |
| Breadth | 7 | 7.5 |
| Volume | 4.5 | 5.5 |
| Assessment | 4 | 5.5 |
| Practicality | 7 | 8 |
| Credibility | 4 | 5 |
| Feedback and peers | 3 | 3.5 |
| Sustainability | 7.5 | 7 |
| **Mean** | **5.4** | **6.2** |

Planned hours would be about 3,435, still under two thirds of one bachelor's degree. Sustainability drops slightly because the easy second year is gone.

### Considered and left out

- **A proctored German C2 exam.** The strongest single change available. Excluded by the owner's rule.
- **Mock interviews, outside examiners, merged pull requests as bars.** Excluded by the solo rule.
- **CFA Levels II and III.** 600 more hours for the exams, and the charter still needs 4,000 hours of qualifying work that study cannot supply [P9].
- **Raising the weekly cap.** Excluded by the owner's rule, and the research in `00_SCHEDULE.md` argues against it.
- **Matching comparator volume.** Reaching 5,400 hours at the cap takes about two and a half years of full 45-hour weeks. Possible, and a decision about a life more than about a curriculum.

---

## 7. What could not be verified

1. Codeforces rating bands and percentiles. The site refused automated reading; bands come from third-party documentation [R12] and percentiles from a community post [R13]. The 1400 and 1600 percentiles are estimates.
2. Oral exam format at MIPT and Moscow State, and that MIPT research work starts in year three.
3. MIPT admission statistics (secondary source, year uncertain) and School of Data Analysis competition (secondary).
4. Yao Class official yearly intake and any exit rule; Turing Class size (press only); Peking University total intake.
5. CMU School of Computer Science admit rate; CMU 15-445 syllabus details (site unreachable); whether MIT 6-3 and CMU CS hold programme accreditation (absence from lists only).
6. Putnam statistics (official site refused automated reading; figures from snippets).
7. NUS indicative grade profile; NTU internship credit value.
8. French preparatory class weekly hours; Indian institute seat count.
9. Any pass rate for the Goethe C2 exam. None is published. Do not cite one.
10. Neurosurgery and surgery oral board pass rates; years to actuarial fellowship; average time to the CFA charter.
11. The CFA "300 hours" figure is stated by CFA Institute as recommended study time; it was not found attributed to a candidate survey, which is how `00_REQUIREMENTS.md` describes it.
12. The US Foreign Service Institute class-hour figure for German: 828 on the current page, 900 on archived pages. `00_REQUIREMENTS.md` uses 900.
13. Completion percentages for self-paced online courses (study confirmed at [P23], figures not read).
14. Training and selectivity at trading and large technology firms beyond one job posting.
15. Items named in section 6 from general knowledge: MIT's request not to publish lab solutions, test-centre delivery of SOA Exam P, current availability of past exam papers per course, the Gossip Glomers and Elle references, and the reliability of AI scoring for C2 writing and speaking.
16. Class-hour length at Tsinghua (45 or 60 minutes), which moves the Yao Class workload figure.

Three things found in the repository while reading, for whoever edits those files (not changed here): `07_algorithmic_thinker/README.md` shows tier "A" where `program.json` says A2; `11_independent_research/README.md` lists an "8-Reviewer Defense" gate that conflicts with the solo rule; and items 11 and 12 above.

---

## 8. Sources

### Russia

- [R1] MIPT, programme document for 03.03.01, 2024 intake (read through a web archive copy): https://new.mipt.ru/sveden/files/rij/OOP_2024.pdf
- [R2] Moscow State University, Faculty of Mechanics and Mathematics, programme document for 01.05.01: https://math.msu.ru/sites/default/files/opop_-_spc_-_fmim_-_fundamentalnaya_matematika_-_3_0.pdf
- [R3] Yandex School of Data Analysis: https://shad.yandex.ru/
- [R4] Yandex School of Data Analysis, admission: https://shad.yandex.ru/enroll
- [R5] All-Russian Olympiad 2025 results (state-affiliated news page): https://xn--90aivcdt6dxbc.xn--p1ai/articles/news/bolee-4-tysyach-chelovek-stali-prizerami-vserossiyskoy-olimpiady-shkolnikov/
- [R6] Federal Law 273, article 71 (legal-text mirror): https://legalacts.ru/doc/273_FZ-ob-obrazovanii/glava-8/statja-71/
- [R7] ITMO University news, ICPC titles: https://news.itmo.ru/en/news/7462/
- [R8] Federal standard 010400, Order 538 of 2010 (superseded): https://cmc.msu.ru/sites/cmc/files/docs/mon_010400_62_20100520_538.pdf ; current standard, Order 9 of 2018: https://legalacts.ru/doc/prikaz-minobrnauki-rossii-ot-10012018-n-9-ob-utverzhdenii/
- [R9] MIPT admissions report (press): https://mel.fm/novosti/4879631-mfti-i-mgtu-imeni-baumana-zayavili-o-snizhenii-prokhodnogo-balla-na-tekhnicheskiye-spetsialnosti
- [R10] School of Data Analysis competition (press): https://kod.ru/yandex-shad-na-tret-bolshe-spetcialistov
- [R11] ICPC winners list (encyclopedia): https://en.wikipedia.org/wiki/International_Collegiate_Programming_Contest
- [R12] Codeforces rank bands (third-party library documentation): https://cforces.readthedocs.io/en/latest/enums/rank.html
- [R13] Codeforces rating distribution (community post): https://codeforces.com/blog/entry/127427

### China

- [C1] Tsinghua University, Yao Class training plan 2023: https://www.tsinghua.edu.cn/jxjywj/bkzy2023/zxzy/29-2.pdf
- [C2] Tsinghua IIIS, Yao Class guide 2021: https://iiis.tsinghua.edu.cn/__local/3/88/67/2CC837124131562C0DF40649981_AEB1EFCD_7E9E1.pdf?e=.pdf
- [C3] Tsinghua admissions, Yao Class guide 2024: https://join-tsinghua.edu.cn/qinghuadaxue2024nianyaobanbaokaozhinan.pdf
- [C4] Peking University EECS, Turing Class programme (attachment on this page): https://eecs.pku.edu.cn/info/1083/12593.htm
- [C5] Turing Class size (press): https://news.bjd.com.cn/2026/06/27/11831154.shtml
- [C6] Gaokao registrations 2026 (state news agency citing the ministry): https://www.news.cn/20260603/8c64a5880000444d9f3ce86864b064e1/c.html
- [C7] Gaokao registrations 2025: https://www.news.cn/politics/20250528/1bed6e1b106f4b988b684634d8d92694/c.html
- [C8] Tsinghua 2025 intake: https://www.tsinghua.edu.cn/info/1182/120656.htm
- [C9] National Olympiad in Informatics regulations: https://www.noi.cn/gynoi/tlgd/2008-12-25/710424.shtml
- [C10] Tsinghua undergraduate study guide 2024 (credit definition): https://www.zlc.tsinghua.edu.cn/__local/A/08/7A/3B4B8EB527245C168658AD6117A_92053F65_2C99DF.pdf
- [C11] Ministry of Education notice on guaranteed admission: http://www.moe.gov.cn/jyb_xwfb/s271/202511/t20251103_1418853.html
- [C12] IOI statistics, China: https://stats.ioinformatics.org/countries/CHN

### United States

- [U1] MIT Registrar, unit definition: https://registrar.mit.edu/faculty-curriculum-support/curriculum-schedule-planning/proposing-subject/calculating-instructional
- [U2] MIT General Institute Requirements: https://catalog.mit.edu/mit/undergraduate-education/general-institute-requirements/
- [U3] MIT Course 6-3 degree chart: https://catalog.mit.edu/degree-charts/computer-science-engineering-course-6-3/
- [U4] MIT academic standards: https://advising.mit.edu/committee-on-academic-performance/academic-standards/
- [U5] MIT Common Data Set 2025-26: https://ir.mit.edu/projects/2025-26-common-data-set/
- [U6] MIT subject listing, Course 6: https://catalog.mit.edu/subjects/6/
- [U7] MIT 6.5840 course information: https://pdos.csail.mit.edu/6.824/general.html
- [U8] CMU BS in Computer Science: https://coursecatalog.web.cmu.edu/schools-colleges/schoolofcomputerscience/undergraduatecomputerscience/computer-science-bs/
- [U9] CMU academic regulations, unit definition: https://coursecatalog.web.cmu.edu/aboutcmu/undergraduateacademicregulations/
- [U10] CMU School of Computer Science courses: https://coursecatalog.web.cmu.edu/schools-colleges/schoolofcomputerscience/courses/
- [U11] CMU 15-213: https://www.cs.cmu.edu/~213/
- [U12] Stanford BS Computer Science: https://bulletin.stanford.edu/programs/CS-BS
- [U13] Stanford unit of credit: https://bulletin.stanford.edu/academic-polices/courses/unit-of-credit
- [U14] Stanford CS PhD qualifying exams: https://www.cs.stanford.edu/phd-program-requirements-qualifying-exams
- [U15] Caltech graduation requirements: https://catalog.caltech.edu/current/information-for-undergraduate-students/graduation-requirements-all-options/
- [U16] Caltech core requirements: https://catalog.caltech.edu/current/information-for-undergraduate-students/graduation-requirements-all-options/core-institute-requirements-all-options/
- [U17] Caltech catalog, unit definition: https://catalog-prod.resources.caltech.edu/documents/catalog_25_26_part5.pdf
- [U18] MIT 6.1810 course information: https://pdos.csail.mit.edu/6.1810/2025/general.html
- [U19] CMU 15-445 syllabus: https://15445.courses.cs.cmu.edu/fall2026/syllabus.html
- [U20] Caltech Common Data Set 2025-26: https://iro.caltech.edu/documents/35129/Caltech_CDS_2025-26_August_2026.pdf
- [U21] Caltech honor code: https://www.admissions.caltech.edu/why-caltech/student-life/honor-code and https://deans.caltech.edu/documents/24878/Honor_Code_Handbook.pdf
- [U22] Putnam competition results, 2024: https://maa.org/news/results-of-the-85th-william-lowell-putnam-mathematical-competition/

### Singapore

- [S1] NUS Computer Science curriculum: https://www.comp.nus.edu.sg/programmes/ug/cs/curr/
- [S2] NUS Registrar, unit workload rule: https://www.nus.edu.sg/registrar/docs/default-source/administrative-policies-procedures/transcript-information-grade-legend.pdf
- [S3] NUS School of Computing undergraduate FAQ 2026-27: https://www.comp.nus.edu.sg/wp-content/uploads/2026/07/SOC-UG_FAQs-2026_27.pdf
- [S4] NTU College of Computing and Data Science curriculum: https://www.ntu.edu.sg/computing/discover-ccds/curriculum
- [S5] NTU indicative grade profile: https://www.ntu.edu.sg/docs/default-source/undergraduate-admissions/igp/ntu_igp.pdf
- [S6] Ministry of Education course finder, NTU Computer Science: https://www.moe.gov.sg/coursefinder/coursedetail/csc-bachelor-of-computing-in-computer-science
- [S7] Public Service Commission scholarships award ceremony 2026: https://www.psd.gov.sg/newsroom/opening-address-by-mr-lee-tzu-yang-at-the-2026-psc-scholarships-award-ceremony/
- [S8] Public Service Commission, selection process: https://www.psc.gov.sg/scholarships/apply-for-scholarship/psc-scholarships/
- [S9] Public Service Commission, scholarship terms: https://www.psc.gov.sg/scholarships/undergraduate-scholarships/psc-scholarships/
- [S10] President's Scholarship ceremony 2026: https://www.psd.gov.sg/newsroom/speech-by-president-tharman-shanmugaratnam-at-the-presidents-scholarship-awards-ceremony-2026/
- [S11] Ministry of Education, 2025 A-level results: https://www.moe.gov.sg/news/press-releases/20260227-release-of-the-2025-singapore-cambridge-gce-a-level-examination-results

### Professions

- [P1] ACGME Common Program Requirements (Residency) 2026: https://www.acgme.org/globalassets/pfassets/programrequirements/2026-prs/cprresidency_2026.pdf
- [P2] ACGME Neurological Surgery requirements: https://www.acgme.org/globalassets/pfassets/programrequirements/2025-reformatted-requirements/160_neurologicalsurgery_2025_reformatted.pdf
- [P3] American Board of Neurological Surgery, oral examination: https://www.abns.org/content/oral-examination
- [P4] USMLE performance data: https://www.usmle.org/performance-data
- [P5] Dyrbye et al. (2018), JAMA 320(11). doi:10.1001/jama.2018.12615
- [P6] Rodrigues et al. (2018), PLoS ONE 13(11). doi:10.1371/journal.pone.0206840
- [P7] CFA Institute, Level I results August 2026: https://www.cfainstitute.org/about/press-room/2026/cfa-institute-reports-results-cfa-program-level-i-testing-august-2026
- [P8] CFA Institute, exam page and programme page: https://www.cfainstitute.org/programs/cfa-program/exam and https://www.cfainstitute.org/programs/cfa-program
- [P9] CFA Institute, charter requirements: https://www.cfainstitute.org/programs/cfa-program/charter
- [P10] Society of Actuaries, associate requirements: https://www.soa.org/education/exam-req/edu-asa-req/
- [P11] Society of Actuaries, Exam P results July 2026: https://www.soa.org/globalassets/assets/files/exam-results/2026/edu-2026-07-p-percents-pqbb5w6x.pdf
- [P12] Society of Actuaries, Exam FM results August 2026: https://www.soa.org/globalassets/assets/files/exam-results/2026/edu-2026-08-fm-percents-4ra5x3d4.pdf
- [P13] Society of Actuaries, fellowship exam results 2026: https://www.soa.org/globalassets/assets/files/exam-results/2026/fsa-march/edu-2026-03-fsa-percents-0y6vh8n6.pdf and https://www.soa.org/globalassets/assets/files/exam-results/2026/fsa-july/edu-2026-07-fsa-percents-s9zscwrb.pdf
- [P14] Casualty Actuarial Society, exam statistics to autumn 2025: https://www.casact.org/sites/default/files/2026-01/Exam_Statistics_from_2011-Present_Fall_2025_File_To_PDF.pdf
- [P15] Be An Actuary, exam tips: https://www.beanactuary.org/actuarial-exams/exam-tips-tricks/
- [P16] AWS SAA-C03 exam guide: https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-associate-03/solutions-architect-associate-03.html
- [P17] AWS SAP-C02 exam guide: https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-02/solutions-architect-professional-02.html
- [P18] Trading firm job posting describing new-hire training: https://www.janestreet.com/join-jane-street/position/8573523002/
- [P19] ABRSM piano practical syllabus 2025 and 2026: https://www.abrsm.org/sites/default/files/2024-06/Piano%202025%20&%202026%20Prac%20syllabus%2020240524_access.pdf
- [P20] ABRSM, regulated levels: https://www.abrsm.org/en-gb/about-our-exams/regulatory-bodies-and-ucas-points
- [P21] US Department of State, foreign language training: https://www.state.gov/national-foreign-affairs-training-center/foreign-language-training
- [P22] Goethe-Institut, C2 exam information: https://www.goethe.de/ins/mm/de/spr/prf/gzc2/inf.html
- [P23] Reich and Ruiperez-Valiente (2019), Science 363. doi:10.1126/science.aav7958

### Germany and language frameworks

- [G1] European Commission, ECTS Users' Guide 2015: https://education.ec.europa.eu/sites/default/files/document-library-docs/ects-users-guide_en.pdf
- [G2] KMK structural guidelines for bachelor's and master's courses: https://www.kmk.org/fileadmin/Dateien/veroeffentlichungen_beschluesse/2003/2003_10_10-Accredidation-Bachelors-Masters-study-courses.pdf
- [G3] Goethe-Institut, C2 exam regulations: https://www.goethe.de/pro/relaunch/prf/de/Durchfuehrungsbestimmungen_C2_neu.pdf
- [G4] Council of Europe, CEFR Companion Volume 2020: https://rm.coe.int/16809ea0d4

### Other

- [O1] JEE Advanced 2026 result press release: https://jeeadv.ac.in/documents/Result2026PressRelease.pdf
- [O2] Ecole Polytechnique, admission statistics 2025: https://www.polytechnique.edu/admission-cycle-ingenieur/sites/admission/files/content/Livret_Stats_2025.pdf
- [X1] Gossip Glomers distributed systems challenges (not re-read for this file): https://fly.io/dist-sys/
- [X2] Elle transactional consistency checker (not re-read for this file): https://github.com/jepsen-io/elle
