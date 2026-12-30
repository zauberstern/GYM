# What the library is missing

Five sources for each of the 17 courses, in order of return on the time spent reading them: 35 books, 46 papers and 4 official guides, compiled on 2026-12-30. None of the 85 is on the reading registers today. `MAN-401` was added later the same day; its ten books are listed in [`17_mandarin/README.md`](../17_mandarin/README.md). `STO-601` followed; its books are in [`18_stochastic_calculus/README.md`](../18_stochastic_calculus/README.md).

**How they were chosen.** Each course's pass bar was set against its register in [`literature/`](../literature/README.md), and a source earned its place by covering something the bar tests and the shelf lacks. After that came standing in its field, then brevity. Books and papers compete for the same five places, so some courses are mostly papers.

**How far to trust this.** Every title below was matched to a library index, publisher or issuer page on that date, except *Buddenbrooks*, which the index lacked and nobody doubts. What each source contains, and how it ranks, is an AI's judgement from general knowledge; the books were not opened for this list. Where an item says it is free online, an open copy was found.

**What adopting them costs.** Quarters 1 to 6 already run within about an hour and a half of the 45-hour weekly cap. *Core* below means it deserves a place among the tested units, in most cases by displacing something. *Reference* means keep it within reach and read the part you need.

## If you only add ten

| | Source | Course | Why first |
| ---: | :--- | :--- | :--- |
| 1 | Automatic Reliability Testing for Cluster Management Controllers | `PLT-501` | Improves the first project directly, in quarter 1 |
| 2 | Can Applications Recover from fsync Failures? | `DBS-701` | Finds a real bug class in the engine |
| 3 | Erkundungen C2: Integriertes Kurs- und Arbeitsbuch | `GER-402` | The C2 course has no C2 book |
| 4 | Organizing Your AWS Environment Using Multiple Accounts | `CLD-502` | Free, and central to SAP-C02 |
| 5 | On Ideal Lattices and Learning with Errors over Rings | `THY-801` | Specifies what must be implemented |
| 6 | Understanding Modern Storage APIs: libaio, SPDK, and io_uring | `LNX-601` | Fills the io_uring gap |
| 7 | Efficient Memory Management for Large Language Model Serving with PagedAttention | `ACC-801` | The serving benchmark has no reading |
| 8 | Leakage and the Reproducibility Crisis in Machine-Learning-Based Science | `QNT-801` | Is the leakage check the bar demands |
| 9 | How to Prove It, 3rd ed. | `MTH-501` | Every proof after it gets easier |
| 10 | Producing Wrong Data Without Doing Anything Obviously Wrong! | `RES-901` | Protects the final result from embarrassment |

## `ALG-601` Algorithms & Problem Solving

The shelf is strong on contest technique and lecture notes. It has no reference with full proofs, and nothing that teaches how to attack a problem you have never seen.

| | Source | Role | What it adds |
| ---: | :--- | :--- | :--- |
| 1 | **[Problem-Solving Strategies](https://doi.org/10.1007/b97682)**<br>Arthur Engel, Springer, 1998 | Book, core | The training book for olympiad teams: invariants, extremal arguments, pigeonhole, colouring. Those ideas are what separate a 1600 rating from a 1300, and this is the only pick aimed straight at the rating bar. |
| 2 | **[Introduction to Algorithms, 4th ed.](https://openalex.org/W7252377174)**<br>Cormen, Leiserson, Rivest and Stein, MIT Press, 2022 | Book, reference | The standard proofs, in the notation most university exam papers use. Look things up in it for the recorded closed-book exam. |
| 3 | **[Algorithms](https://jeffe.cs.illinois.edu/teaching/algorithms/)**<br>Jeff Erickson, 2019, free online | Book, core | The clearest writing anywhere on recursion, backtracking and dynamic programming as one idea. Free under a Creative Commons licence. |
| 4 | **[Reducibility Among Combinatorial Problems](https://doi.org/10.1007/978-1-4684-2001-2_9)**<br>Richard Karp, 1972 | Paper, reference | Twenty-one hard problems tied together. It teaches you to recognise when no fast algorithm is coming, which saves whole contests. |
| 5 | **[Self-Adjusting Binary Search Trees](https://doi.org/10.1145/3828.3835)**<br>Sleator and Tarjan, Journal of the ACM, 1985 | Paper, reference | Where splay trees come from, and the best worked example of amortised analysis. |

Next in line: Skiena, *The Algorithm Design Manual* (3rd ed., 2020), for interviews more than contests.

## `SYS-601` Distributed Systems & System Design

Twenty-eight sources and hardly any theory. The course builds on Raft and Spanner without the papers that define the words they use.

| | Source | Role | What it adds |
| ---: | :--- | :--- | :--- |
| 1 | **[Time, Clocks, and the Ordering of Events in a Distributed System](https://doi.org/10.1145/359545.359563)**<br>Leslie Lamport, Communications of the ACM, 1978 | Paper, core | Defines happened-before. Everything on ordering, including two Gossip Glomers challenges, rests on these eight pages. |
| 2 | **[Linearizability: A Correctness Condition for Concurrent Objects](https://doi.org/10.1145/78969.78972)**<br>Herlihy and Wing, ACM TOPLAS, 1990 | Paper, core | The exact meaning of 'strongly consistent'. Maelstrom checks for it, so the defence should be able to define it. |
| 3 | **[Dynamo: Amazon's Highly Available Key-value Store](https://doi.org/10.1145/1294261.1294281)**<br>DeCandia and others, SOSP 2007 | Paper, core | The other side of the argument from Spanner: quorums, vector clocks, hinted handoff. Reading the two together is most of a system design interview. |
| 4 | **[The Tail at Scale](https://doi.org/10.1145/2408776.2408794)**<br>Dean and Barroso, Communications of the ACM, 2013 | Paper, core | Why the slowest one per cent of requests decides how a large service feels. Use it directly in the 90-day service report. |
| 5 | **[Introduction to Reliable and Secure Distributed Programming](https://doi.org/10.1007/978-3-642-15260-3)**<br>Cachin, Guerraoui and Rodrigues, Springer, 2011 | Book, reference | Broadcast, consensus and failure detectors as precise modules with proofs. The right preparation for the recorded exam paper. |

Next in line: Saltzer, Reed and Clark, *End-to-End Arguments in System Design* (1984); Fischer, Lynch and Paterson on the impossibility of consensus (1985).

## `CLD-502` Cloud Architecture

Plenty of exam guides, and none of the documents or papers in which AWS explains itself.

| | Source | Role | What it adds |
| ---: | :--- | :--- | :--- |
| 1 | **[Organizing Your AWS Environment Using Multiple Accounts](https://docs.aws.amazon.com/whitepapers/latest/organizing-your-aws-environment/organizing-your-aws-environment.html)**<br>Amazon Web Services whitepaper, revised 2025, free | Guide, core | Multi-account design is the backbone of SAP-C02 and the part self-taught candidates have least practice in. The best hour-for-hour return on this page. |
| 2 | **[Disaster Recovery of Workloads on AWS: Recovery in the Cloud](https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html)**<br>Amazon Web Services whitepaper, free | Guide, core | Backup, pilot light, warm standby and multi-site, with recovery time and data loss for each. Both exams ask for this choice, and the platform project has to make it. |
| 3 | **[Amazon DynamoDB: A Scalable, Predictably Performant, and Fully Managed NoSQL Database Service](https://www.usenix.org/conference/atc22/presentation/elhemali)**<br>Elhemali and others, USENIX ATC 2022 | Paper, reference | Explains partitions, adaptive capacity and throttling from the inside, so the exam's DynamoDB questions stop being trivia. |
| 4 | **[Amazon Aurora: Design Considerations for High Throughput Cloud-Native Relational Databases](https://doi.org/10.1145/3035918.3056101)**<br>Verbitski and others, SIGMOD 2017 | Paper, reference | 'The log is the database.' Explains Aurora's failover and replica behaviour, and doubles as reading for DBS-701. |
| 5 | **[Cloud FinOps, 2nd ed.](https://www.oreilly.com/library/view/cloud-finops-2nd-edition/9781492098348/)**<br>Storment and Fuller, O'Reilly, 2023 | Book, reference | The standard text on cloud cost. Useful for the exam's cost questions and for keeping the platform project's bill respectable. |

Next in line: The Firecracker paper (NSDI 2020); Bornholt and others on checking S3 with lightweight formal methods (SOSP 2021).

## `GER-402` German

The course aims at C2 and its textbooks stop at C1. There is no C2 coursebook, no authoritative grammar and nothing on style.

| | Source | Role | What it adds |
| ---: | :--- | :--- | :--- |
| 1 | **[Erkundungen C2: Integriertes Kurs- und Arbeitsbuch](https://www.exlibris.ch/de/buecher-buch/deutschsprachige-buecher/anne-buscha/erkundungen-deutsch-als-fremdsprache-c2-integriertes-kurs-und/id/9783969150832/)**<br>Anne Buscha and co-authors, Schubert | Book, core | The next volume in a series the course already uses at B2 and C1. Its absence is the largest single hole in the library. A newer printing exists (ISBN 9783969150832); check the publisher's site before ordering. |
| 2 | **[Deutsch für Kenner: Die neue Stilkunde](https://openlibrary.org/books/OL2472538M)**<br>Wolf Schneider, Piper | Book, core | Schneider ran a famous school for journalists and is very funny about bad German. It covers the step from correct to good, which is what C2 writing is marked on. |
| 3 | **Buddenbrooks: Verfall einer Familie**<br>Thomas Mann, 1901 | Book, core | Long sentences, dry irony and three registers in one house. It extends the reading list past Remarque's plain style. |
| 4 | **[Duden: Die Grammatik, 10th ed.](https://www.duden.de/grammatik)**<br>Edited by Angelika Wöllstein, Duden, 2022 | Book, reference | The reference that settles arguments. The tenth edition was rewritten from scratch. |
| 5 | **[How Large a Vocabulary Is Needed for Reading and Listening?](https://doi.org/10.3138/cmlr.63.1.59)**<br>Paul Nation, Canadian Modern Language Review, 2006 | Paper, reference | Estimates 8,000 to 9,000 word families for comfortable unassisted reading. The study is on English, so treat it as a guide, but it turns 'more vocabulary' into a target for the card deck. |

Next in line: Buscha, Szita and Raven, *C-Grammatik* (Schubert), if more drill is wanted at C1 and C2. Its details were not checked.

## `DBS-701` Database Systems

Excellent on structures and isolation. Thin on the failure the course is really about: what happens when the disk lies.

| | Source | Role | What it adds |
| ---: | :--- | :--- | :--- |
| 1 | **[Can Applications Recover from fsync Failures?](https://doi.org/10.1145/3450338)**<br>Rebello and others, USENIX ATC 2020, journal version 2021 | Paper, core | Shows real databases losing data because they retried fsync. It should become a test in the engine's CI in the same week it is read. |
| 2 | **[All File Systems Are Not Created Equal](https://openalex.org/W1412006679)**<br>Pillai and others, OSDI 2014 | Paper, core | Which write orderings file systems actually promise. Read it before writing the log, because it changes the design. |
| 3 | **[A Critique of ANSI SQL Isolation Levels](https://doi.org/10.1145/223784.223785)**<br>Berenson and others, SIGMOD 1995 | Paper, core | Defines snapshot isolation and write skew. The course's papers by Cahill and Adya both answer this one. |
| 4 | **[Transaction Processing: Concepts and Techniques](https://openalex.org/W1515932031)**<br>Jim Gray and Andreas Reuter, Morgan Kaufmann, 1992 | Book, reference | Logging, locking and recovery from the people who built them. A thousand pages; use the recovery and lock manager chapters. |
| 5 | **[Modern B-Tree Techniques](https://doi.org/10.1561/1900000028)**<br>Goetz Graefe, Foundations and Trends in Databases, 2011 | Paper, reference | Everything practitioners know about B-trees that textbooks leave out, in one survey. Good material for the subsystem defence. |

Next in line: Hellerstein, Stonebraker and Hamilton, *Architecture of a Database System* (2007), for the whole-system view.

## `FIN-501` Financial Modeling

Good on spreadsheets, light on valuation, and silent on the evidence that spreadsheets are usually wrong.

| | Source | Role | What it adds |
| ---: | :--- | :--- | :--- |
| 1 | **[Valuation: Measuring and Managing the Value of Companies, 8th ed.](https://www.wiley-vch.de/en/areas-interest/finance-economics-law/valuation-978-1-394-27941-8)**<br>Koller, Goedhart and Wessels (McKinsey), Wiley, 2025 | Book, core | The standard on what a DCF means. The formulas are the easy part of the timed build; this explains the assumptions. |
| 2 | **[Investment Banking: Valuation, LBOs, M&A, and IPOs, 3rd ed.](https://openalex.org/W3081514267)**<br>Rosenbaum and Pearl, Wiley, 2020 | Book, core | Step-by-step builds in the layout banks use. The closest thing in print to the recorded exercise. |
| 3 | **[Financial Modeling, 5th ed.](https://mitpressbookstore.mit.edu/book/9780262046428)**<br>Benninga and Mofkadi, MIT Press, 2022 | Book, reference | One book from cost of capital to option pricing, now with Python and R beside the Excel. Could replace two older titles on the shelf. |
| 4 | **[What We Know About Spreadsheet Errors](https://doi.org/10.4018/joeuc.1998040102)**<br>Raymond Panko, 1998 | Paper, core | The field studies behind the audit checks. An hour's reading that justifies the whole pass bar. |
| 5 | **[A Critical Review of the Literature on Spreadsheet Errors](https://doi.org/10.1016/j.dss.2008.06.001)**<br>Powell, Baker and Lawson, Decision Support Systems, 2008 | Paper, reference | Sorts error types properly and is sceptical of the popular numbers. Read it straight after Panko. |

Next in line: Damodaran's books on valuation, for hard cases such as young or loss-making companies.

## `MUS-101` Piano

A beginner's course with no beginner's method: pieces and scales, and nothing that connects them.

| | Source | Role | What it adds |
| ---: | :--- | :--- | :--- |
| 1 | **[Adult Piano Adventures All-in-One Piano Course, Book 1](https://pianoadventures.com/piano-books/adult-piano-adventures/level-1/)**<br>Nancy and Randall Faber, 2nd ed. | Book, core | Lessons, technique and theory in one volume for adults starting from nothing. The missing spine of the course. |
| 2 | **[The AB Guide to Music Theory, Part I](https://www.sheetmusicplus.com/en/product/the-ab-guide-to-music-theory-part-i-5851684.html)**<br>Eric Taylor, ABRSM | Book, reference | Covers theory for ABRSM Grades 1 to 5 in 128 pages. All the theory this course needs, and it matches the stretch exam's board. |
| 3 | **[It's Not How Much; It's How](https://doi.org/10.1177/0022429408328851)**<br>Duke, Simmons and Cash, Journal of Research in Music Education, 2009 | Paper, core | Pianists learned one passage; how they handled mistakes predicted the result better than how long they practised. It should shape every 15-minute session. |
| 4 | **[Optimizing Music Learning: Blocked and Interleaved Practice](https://doi.org/10.3389/fpsyg.2016.01251)**<br>Carter and Grahn, Frontiers in Psychology, 2016, free online | Paper, reference | Tests switching between pieces against finishing one at a time. Supports the way the daily session is split. |
| 5 | **[The Art of Piano Playing](https://openalex.org/W566936195)**<br>Heinrich Neuhaus, 1973 in English | Book, reference | From the teacher of Richter and Gilels. Mostly beyond a beginner, and worth it for what it says about listening. |

Next in line: Ericsson, Krampe and Tesch-Römer on deliberate practice (1993), already cited in the handbook.

## `FIN-502` Finance & Investment

The official curriculum is enough to pass, and mock exams are worth more than any book here. These five are for understanding what is being memorised.

| | Source | Role | What it adds |
| ---: | :--- | :--- | :--- |
| 1 | **[International Financial Statement Analysis, 4th ed.](https://www.ellibs.com/book/9781119682141/international-financial-statement-analysis)**<br>Thomas Robinson, CFA Institute Investment Series, Wiley, 2020 | Book, reference | The same institute, more worked examples, on a large and unforgiving topic. Use it only where mock scores are weak. |
| 2 | **[Financial Shenanigans, 4th ed.](https://www.mheducation.com/highered/mhp/product/financial-shenanigans-fourth-edition.html)**<br>Schilit, Perler and Engelhart, McGraw-Hill, 2018 | Book, reference | How real companies dressed up their accounts. It makes the reporting-quality readings memorable, and it is good company on a train. |
| 3 | **[Portfolio Selection](https://doi.org/10.1111/j.1540-6261.1952.tb01525.x)**<br>Harry Markowitz, Journal of Finance, 1952 | Paper, reference | The source of the portfolio topic: fifteen pages that turned 'diversify' into arithmetic. |
| 4 | **[Capital Asset Prices](https://doi.org/10.1111/j.1540-6261.1964.tb02865.x)**<br>William Sharpe, Journal of Finance, 1964 | Paper, reference | Where beta comes from. Read it once and the security market line no longer needs a card. |
| 5 | **[The Cost of Capital, Corporation Finance and the Theory of Investment](https://openalex.org/W2944240366)**<br>Modigliani and Miller, American Economic Review, 1958 | Paper, reference | The argument behind the capital structure questions, in the authors' own words. |

Next in line: None. A second full mock would serve better than a sixth title.

## `MTH-501` Probability, Linear Algebra & Discrete Mathematics

Four core texts, one reference and no book on how to write a proof, although THY-801 is about to demand twelve sets of them.

| | Source | Role | What it adds |
| ---: | :--- | :--- | :--- |
| 1 | **[How to Prove It, 3rd ed.](https://doi.org/10.1017/9781108539890)**<br>Daniel Velleman, Cambridge University Press, 2019 | Book, core | Teaches proof as a craft with rules. It pays off in THY-801, ALG-601 and every recorded exam. |
| 2 | **[Probability for Risk Management, 3rd ed.](https://www.soa.org/globalassets/assets/files/edu/2027/spring/syllabi/2027-01-exam-p-syllabus.pdf)**<br>Hassett, Stewart and Milovanovic, ACTEX, 2021 | Book, core | Written for Exam P, and one of the four textbooks the Society of Actuaries suggests in its January 2027 syllabus. |
| 3 | **[Linear Algebra Done Right, 4th ed.](https://doi.org/10.1007/978-3-031-41026-0)**<br>Sheldon Axler, Springer, 2024, free online | Book, reference | The same subject as Strang seen from the other side: maps before matrices. Open access. |
| 4 | **[Concrete Mathematics, 2nd ed.](https://openalex.org/W7248099662)**<br>Graham, Knuth and Patashnik, Addison-Wesley, 1994 | Book, reference | Sums, recurrences and generating functions with jokes in the margins. The arithmetic of algorithm analysis. |
| 5 | **[The Fundamental Theorem of Linear Algebra](https://doi.org/10.1080/00029890.1993.11990500)**<br>Gilbert Strang, American Mathematical Monthly, 1993 | Paper, core | The four subspaces in a few pages by the course's own author. An ideal closed-book unit. |

Next in line: Trefethen and Bau, *Numerical Linear Algebra* (1997), ahead of ACC-801.

## `PLT-501` Platform Engineering

Manuals and exam lists. Missing are the ideas behind the system, the craft of infrastructure code, and any research on breaking operators, which is the project itself.

| | Source | Role | What it adds |
| ---: | :--- | :--- | :--- |
| 1 | **[Automatic Reliability Testing for Cluster Management Controllers](https://www.usenix.org/conference/osdi22/presentation/sun)**<br>Sun and others, OSDI 2022 | Paper, core | Sieve, a tool that found 46 bugs in ten popular controllers by feeding them stale or missing state. Run it, or its three fault patterns, against the custom operator. No other pick improves the project as much. |
| 2 | **[Kubernetes Patterns, 2nd ed.](https://www.oreilly.com/library/view/kubernetes-patterns-2nd/9781098131678/)**<br>Ibryam and Huß, O'Reilly, 2023 | Book, core | Why Kubernetes objects are shaped as they are, with whole chapters on controllers and operators. |
| 3 | **[Infrastructure as Code, 3rd ed.](https://www.oreilly.com/library/view/-/9781098150341/)**<br>Kief Morris, O'Reilly, 2025 | Book, core | How to split, test and change infrastructure safely. The Terraform documentation explains the commands; this explains the judgement. |
| 4 | **[Borg, Omega, and Kubernetes](https://queue.acm.org/detail.cfm?ID=2898444)**<br>Burns and others, ACM Queue, 2016 | Paper, core | Ten years of Google's mistakes, told by the people who made them. One evening, and ideal for the defence. |
| 5 | **[Chaos Engineering: System Resiliency in Practice](https://www.oreilly.com/library/view/-/9781492043850/)**<br>Rosenthal and Jones, O'Reilly, 2020 | Book, reference | How to run a game day as an experiment with a hypothesis. The five game days should follow its form. |

Next in line: Acto (SOSP 2023), end-to-end testing for operators; the original Borg paper (EuroSys 2015).

## `LNX-601` Linux Systems & the Hardware Boundary

The project measures io_uring and XDP, and no core reading teaches either the first or how to measure honestly.

| | Source | Role | What it adds |
| ---: | :--- | :--- | :--- |
| 1 | **[Understanding Modern Storage APIs: libaio, SPDK, and io_uring](https://doi.org/10.1145/3534056.3534945)**<br>Didona and others, SYSTOR 2022, free online | Paper, core | Closes the gap noted when this course was built: io_uring had no tested reading. A careful comparison and a model for the benchmark report. |
| 2 | **[Open Versus Closed: A Cautionary Tale](https://www.usenix.org/conference/nsdi-06/open-versus-closed-cautionary-tale)**<br>Schroeder, Wierman and Harchol-Balter, NSDI 2006, free online | Paper, core | The same server can look ten times faster depending on how the load generator waits. Read it before trusting any latency figure. |
| 3 | **[Tales of the Tail](https://doi.org/10.1145/2670979.2670988)**<br>Li and others, ACM SoCC 2014 | Paper, core | Hunts down hardware, kernel and application causes of tail latency one at a time. In effect the project's method, already refereed. |
| 4 | **[The eXpress Data Path](https://doi.org/10.1145/3281411.3281443)**<br>Høiland-Jørgensen and others, CoNEXT 2018, free online | Paper, core | The design paper for XDP by its authors. The tutorial shows how; this shows why, and gives numbers to compare against. |
| 5 | **[Performance Analysis and Tuning on Modern CPUs, 2nd ed.](https://github.com/dendibakh/perf-book)**<br>Denis Bakhvalov, 2024 | Book, reference | Reading hardware counters and finding out what the processor is waiting for. Picks up where Gregg stops. |

Next in line: Cai and others, *Understanding Host Network Stack Overheads* (SIGCOMM 2021); *The Linux Scheduler: A Decade of Wasted Cores* (EuroSys 2016).

## `SEC-701` Cluster Security & Networking

Detailed on tools and nearly silent on principles. A zero-trust project without the document that defines zero trust is a little bold.

| | Source | Role | What it adds |
| ---: | :--- | :--- | :--- |
| 1 | **[Zero Trust Architecture, SP 800-207](https://doi.org/10.6028/NIST.SP.800-207)**<br>NIST, 2020, free | Guide, core | The definition the project claims to meet. Map each control in the attack log to its tenets. |
| 2 | **[Security Engineering, 3rd ed.](https://doi.org/10.1002/9781119644682)**<br>Ross Anderson, Wiley, 2020 | Book, core | The best book in the field and a pleasure to read. Take the chapters on access control, multilevel security and economics. |
| 3 | **[The Protection of Information in Computer Systems](https://doi.org/10.1109/PROC.1975.9939)**<br>Saltzer and Schroeder, Proceedings of the IEEE, 1975 | Paper, core | Least privilege and fail-safe defaults, stated for the first time. Fifty years on, CKS still examines them. |
| 4 | **[in-toto: Providing Farm-to-Table Guarantees for Bits and Bytes](https://openalex.org/W2967772953)**<br>Torres-Arias and others, USENIX Security 2019, free online | Paper, core | The model beneath SLSA attestations, which the offline install relies on. |
| 5 | **[Application Container Security Guide, SP 800-190](https://doi.org/10.6028/NIST.SP.800-190)**<br>NIST, 2017, free | Guide, reference | A tidy threat list for images, registries, orchestrators and hosts. Use it to find an attack the eight have missed. |

Next in line: The Sigstore paper (CCS 2022); Google's *BeyondCorp* (2014).

## `ACC-801` Parallel Computing & Accelerators

Covers kernels and networks. The third part of the bar, a language model served across two nodes, has no reading at all.

| | Source | Role | What it adds |
| ---: | :--- | :--- | :--- |
| 1 | **[Efficient Memory Management for Large Language Model Serving with PagedAttention](https://doi.org/10.1145/3600006.3613165)**<br>Kwon and others, SOSP 2023, free online | Paper, core | The vLLM paper. It explains the bottleneck the serving benchmark is most likely to hit. |
| 2 | **[MLPerf Inference Benchmark](https://doi.org/10.1109/ISCA45697.2020.00045)**<br>Reddi and others, ISCA 2020, free online | Paper, core | The agreed rules for measuring inference: scenarios, latency limits, what may be reported. Borrow them and the published numbers become comparable. |
| 3 | **[RDMA over Ethernet for Distributed AI Training at Meta Scale](https://doi.org/10.1145/3651890.3672233)**<br>Gangidi and others, SIGCOMM 2024 | Paper, core | How a real fabric of this kind was built, tuned and broken. The six lab faults should be checked against it. |
| 4 | **[FlashAttention](https://doi.org/10.52202/068431-1189)**<br>Dao and others, NeurIPS 2022, free online | Paper, reference | A famous speed-up that came from counting memory traffic. The ideal companion to the roofline exercise. |
| 5 | **[The Datacenter as a Computer, 3rd ed.](https://doi.org/10.1007/978-3-031-01761-2)**<br>Barroso, Hölzle and Ranganathan, 2018 | Book, reference | Power, cost and failure for the building as a whole. Short, and it puts the other four in context. |

Next in line: Guo and others, *RDMA over Commodity Ethernet at Scale* (SIGCOMM 2016), the earlier account from Microsoft.

## `SIL-701` Operating Systems & Compilers

Good on labs. It has no book on the machine underneath them, and none of the founding papers.

| | Source | Role | What it adds |
| ---: | :--- | :--- | :--- |
| 1 | **[Computer Systems: A Programmer's Perspective, 3rd ed.](https://csapp.cs.cmu.edu/3e/about.html)**<br>Bryant and O'Hallaron, Pearson, 2015 | Book, core | The standard bridge from C to the machine. Read the chapters on machine code, memory and linking before the first lab. |
| 2 | **[The RISC-V Reader](https://openalex.org/W2925161445)**<br>Patterson and Waterman, 2017 | Book, core | The instruction set rCore and minidecaf both target, in one slim book by its designers. |
| 3 | **[Congestion Avoidance and Control](https://doi.org/10.1145/52324.52356)**<br>Van Jacobson, SIGCOMM 1988, free online | Paper, core | The paper that rescued the internet, and the reasoning behind the TCP you build in CS144. |
| 4 | **[The UNIX Time-Sharing System](https://doi.org/10.1145/361011.361061)**<br>Ritchie and Thompson, Communications of the ACM, 1974, free online | Paper, core | The design xv6 copies, explained by its authors in eleven pages. A lesson in leaving things out. |
| 5 | **[Efficiently Computing Static Single Assignment Form](https://doi.org/10.1145/115372.115320)**<br>Cytron and others, ACM TOPLAS, 1991, free online | Paper, reference | The algorithm at the centre of every modern optimising compiler. For the student who wants minidecaf to do more than pass. |

Next in line: Poletto and Sarkar, *Linear Scan Register Allocation* (1999), a weekend's work in a real compiler.

## `THY-801` Theory of Computation & Cryptography

The bar asks for a Schnorr proof and a Ring-LWE scheme. Neither original paper is on the list.

| | Source | Role | What it adds |
| ---: | :--- | :--- | :--- |
| 1 | **[On Ideal Lattices and Learning with Errors over Rings](https://doi.org/10.1145/2535925)**<br>Lyubashevsky, Peikert and Regev, Journal of the ACM, 2013, free online | Paper, core | The definition of Ring-LWE, and so the specification of half the implementation. |
| 2 | **[Efficient Signature Generation by Smart Cards](https://doi.org/10.1007/BF00196725)**<br>Claus Schnorr, Journal of Cryptology, 1991, free online | Paper, core | The specification of the other half. It was written at Goethe University, a tram ride away. |
| 3 | **[The Knowledge Complexity of Interactive Proof Systems](https://doi.org/10.1137/0218012)**<br>Goldwasser, Micali and Rackoff, SIAM Journal on Computing, 1989 | Paper, core | Invents zero knowledge. Without it the Schnorr proof is a recipe; with it, a theorem. |
| 4 | **[A Decade of Lattice Cryptography](https://doi.org/10.1561/0400000074)**<br>Chris Peikert, Foundations and Trends, 2016 | Paper, reference | The best survey of the area, and the bridge from Regev's paper to code that works. |
| 5 | **[The Nature of Computation](https://doi.org/10.1093/acprof:oso/9780199233212.001.0001)**<br>Moore and Mertens, Oxford University Press, 2011 | Book, reference | Complexity theory with wit, pictures and excellent problems. Read it beside Arora and Barak, for morale. |

Next in line: Thaler, *Proofs, Arguments, and Zero-Knowledge* (2022, free online), for going further.

## `QNT-801` Probability, Machine Learning & Quantitative Methods

Deep in learning theory and reinforcement learning, with no general statistics text and nothing on what wins a tabular leaderboard.

| | Source | Role | What it adds |
| ---: | :--- | :--- | :--- |
| 1 | **[Leakage and the Reproducibility Crisis in Machine-Learning-Based Science](https://doi.org/10.1016/j.patter.2023.100804)**<br>Kapoor and Narayanan, Patterns, 2023, free online | Paper, core | A catalogue of the ways data leaks. The pass bar requires a leakage check and this is the checklist. |
| 2 | **[XGBoost: A Scalable Tree Boosting System](https://doi.org/10.1145/2939672.2939785)**<br>Chen and Guestrin, KDD 2016, free online | Paper, core | On tabular data, boosted trees remain the thing to beat. The shortest path to the top 20 per cent runs through this paper. |
| 3 | **[The Elements of Statistical Learning, 2nd ed.](https://doi.org/10.1007/978-0-387-84858-7)**<br>Hastie, Tibshirani and Friedman, Springer, 2009 | Book, core | The missing foundation: model selection, boosting, regularisation. Chapters 7 and 10 repay the effort first. |
| 4 | **[… and the Cross-Section of Expected Returns](https://doi.org/10.1093/rfs/hhv059)**<br>Harvey, Liu and Zhu, Review of Financial Studies, 2016 | Paper, core | Counts hundreds of published factors and argues that most are probably false. Necessary before believing any backtest, above all one's own. |
| 5 | **[Probabilistic Machine Learning: An Introduction](https://www.penguinrandomhouse.com/books/704184/probabilistic-machine-learning-by-kevin-p-murphy/)**<br>Kevin Murphy, MIT Press, 2022 | Book, reference | One modern volume from Bayes to deep networks, in consistent notation. |

Next in line: Grinsztajn and others on why trees still beat deep learning on tables (NeurIPS 2022); Henderson and others, *Deep Reinforcement Learning That Matters* (AAAI 2018).

## `RES-901` Independent Research Project

Covers how to read and how to benchmark. Writing the paper and drawing the figures are left to instinct.

| | Source | Role | What it adds |
| ---: | :--- | :--- | :--- |
| 1 | **[Producing Wrong Data Without Doing Anything Obviously Wrong!](https://doi.org/10.1145/1508244.1508275)**<br>Mytkowicz and others, ASPLOS 2009, free online | Paper, core | Changing the size of an environment variable can alter a benchmark's result. Read it before running the first experiment. |
| 2 | **[Scientific Benchmarking of Parallel Computing Systems](https://doi.org/10.1145/2807591.2807644)**<br>Hoefler and Belli, SC 2015 | Paper, core | Twelve rules for reporting performance. Turn them into the artifact's checklist. |
| 3 | **[Writing for Computer Science, 3rd ed.](https://doi.org/10.1007/978-1-4471-6639-9)**<br>Justin Zobel, Springer, 2014 | Book, core | The whole journey from hypothesis to referee's report, for exactly this kind of paper. |
| 4 | **[The Science of Scientific Writing](https://openalex.org/W1642165138)**<br>Gopen and Swan, American Scientist, 1990 | Paper, core | Where readers look for the point of a sentence. A few pages that improve every page after them. |
| 5 | **[The Visual Display of Quantitative Information, 2nd ed.](https://www.edwardtufte.com/book/the-visual-display-of-quantitative-information/)**<br>Edward Tufte, Graphics Press, 2001 | Book, reference | The defence turns on a figure picked at random, so every figure had better be good. |

Next in line: Georges and others, *Statistically Rigorous Java Performance Evaluation* (2007); Collberg and Proebsting on repeatability (2016).

## To adopt one

Add it to the course's file in `literature/` with its units, questions and answer keys, then run `python3 scripts/gym_literature.py check CODE`, `make reading-build` and `make syllabus`. The last step registers a new problem bank, so do several at once.
