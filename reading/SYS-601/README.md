# SYS-601: Reading and Problem Sets

Generated from [`literature/SYS-601.json`](../../literature/SYS-601.json). Course page: [`05_system_design_and_eng/README.md`](../../05_system_design_and_eng/README.md). How a unit is worked: [`reading/README.md`](../README.md).

The reading prepares the three design defences and the closed-book MIT 6.824 paper, and supplies the failure analysis used in the labs and the 90-day service. Five sources are worked through; the other books of the folder are consulted or left out.

5 core source(s), 13 units, 70 of the course's 210 hours. A sitting is 15 points; 12 passes.

## Sources

| Source | Authors | Kind | Tier | Why it is listed | Reading guide |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [System Design Interview: An Insider's Guide (volume 1)](xu_vol1.md) | Alex Xu | book | Core | Sets the format of a 45-minute design answer and the capacity arithmetic that checklist items 1, 2 and 11 ask for. | [guide](../../05_system_design_and_eng/01_readings/digests/41_system_design_alex_xu_vol_1.md) |
| [Designing Data-Intensive Applications](ddia.md) | Martin Kleppmann and Chris Riccomini | book | Core | The main text for replication, sharding, transactions, faults and consensus, which both the exam and the design defences test. | [guide](../../05_system_design_and_eng/01_readings/digests/09_designing_data_intensive_applications_the_big_ideas_behind_reliable_.md) |
| [In Search of an Understandable Consensus Algorithm (Extended Version)](raft.md) | Diego Ongaro and John Ousterhout | paper | Core | Raft is examined in every MIT 6.824 paper on the registered list and is what the replicated log challenge builds on. |  |
| [Spanner: Google's Globally-Distributed Database](spanner.md) | James C. Corbett, Jeffrey Dean and others | paper | Core | A 6.824 reading that the exams ask about, and the reference design for the global ledger defence prompt. | [guide](../../05_system_design_and_eng/01_readings/digests/37_spanner_google_s_globally_distributed_database.md) |
| [Release It! Design and Deploy Production-Ready Software](release_it.md) | Michael T. Nygard | book | Core | Names the failure modes and the countermeasures used in the failure labs, the 90-day service and checklist items 7 to 10. | [guide](../../05_system_design_and_eng/01_readings/digests/31_release_it_design_and_deploy_production_ready_software_michael_t_nyg.md) |
| MIT 6.824 (now 6.5840) Distributed Systems: lecture notes, labs and past exams | Robert Morris, Frans Kaashoek and course staff | course | Reference | The closed-book exam is one of its past papers; the notes and the other past papers are consulted, and the exam itself is not practised in advance. |  |
| Gossip Glomers: a series of distributed systems challenges | Fly.io with Kyle Kingsbury | course | Reference | The six challenges of the pass bar; worked as labs, not as reading. |  |
| Maelstrom: a workbench for learning distributed systems (documentation) | Kyle Kingsbury | standard | Reference | Documentation of the checker that judges the challenges; consulted while building. |  |
| System Design Interview: An Insider's Guide, Volume 2 | Alex Xu and Sahn Lam | book | Reference | More worked designs (proximity service, payment system, metrics); a design is read when a drill prompt matches it. | [guide](../../05_system_design_and_eng/01_readings/digests/42_system_design_alex_xu_vol_2.md) |
| Think Distributed Systems | Dominik Tornow | book | Reference | A second explanation of system models, ordering and consensus when a chapter of the main text does not land. | [guide](../../05_system_design_and_eng/01_readings/digests/46_think_distributed_systems_dominik_tornow.md) |
| Streaming Systems | Tyler Akidau, Slava Chernyak and Reuven Lax | book | Reference | Watermarks and windowing for the event-time lab; consulted for that lab only. | [guide](../../05_system_design_and_eng/01_readings/digests/38_streaming_systems.md) |
| High Performance MySQL | Baron Schwartz, Peter Zaitsev and Vadim Tkachenko | book | Reference | Replication and locking details of one real database for the isolation lab. | [guide](../../05_system_design_and_eng/01_readings/digests/18_high_performance_mysql_optimization_backups_and_replication_baron_sc.md) |
| MySQL Concurrency: Locking and Transactions for MySQL Developers and DBAs | Jesper Wisborg Krogh | book | Reference | Gap locks and deadlock traces for the write skew lab. | [guide](../../05_system_design_and_eng/01_readings/digests/23_mysql_concurrency_locking_and_transactions_for_mysql_developers_and_.md) |
| High Performance Browser Networking | Ilya Grigorik | book | Reference | Latency numbers for TCP, TLS and HTTP when a design needs them. | [guide](../../05_system_design_and_eng/01_readings/digests/17_high_performance_browser_networking_what_every_web_developer_should_.md) |
| Elasticsearch in Action | Radu Gheorghe, Matthew Lee Hinman and Roy Russo | book | Reference | Consulted if a defence prompt involves search. | [guide](../../05_system_design_and_eng/01_readings/digests/12_elasticsearch_in_action_radu_gheorghe_matthew_lee_hinman_etc.md) |
| Site Reliability Engineering: How Google Runs Production Systems | Betsy Beyer, Chris Jones, Jennifer Petoff and Niall Richard Murphy (editors) | book | Reference | Service level objectives, error budgets and postmortem format for the 90-day service. Named in the course description; no local copy. |  |
| Systems Performance: Enterprise and the Cloud | Brendan Gregg | book | Reference | The USE method and flame graphs for the performance postmortem. Named in the exam guide; no local copy. |  |
| Metastable Failures in Distributed Systems | Nathan Bronson, Abutalib Aghayev, Aleksey Charapko and Timothy Zhu | paper | Reference | The paper behind the harder retry-storm problem; read when that problem is attempted. |  |
| Building Secure and Reliable Systems | Heather Adkins, Betsy Beyer, Paul Blankinship and others | book | Reference | Consulted for recovery and incident handling during the 90-day service. | [guide](../../05_system_design_and_eng/01_readings/digests/04_building_secure_and_reliable_systems_best_practices_for_designing_im.md) |
| Software Architecture in Practice | Len Bass, Paul Clements and Rick Kazman | book | Reference | Quality attribute scenarios and tactics, as vocabulary for the trade-off item of the checklist. | [guide](../../05_system_design_and_eng/01_readings/digests/35_software_architecture_in_practice_sei_series_in_software_engineering.md) |
| Building Multi-Tenant SaaS Architectures | Tod Golding | book | Reference | Tenant isolation models, consulted if a prompt is multi-tenant. | [guide](../../05_system_design_and_eng/01_readings/digests/03_building_multi_tenant_saas_architectures_tod_golding.md) |
| Cloud Application Architecture Patterns | Kyle Brown, Bobby Woolf and Joseph Yoder | book | Reference | A pattern catalogue to look names up in. | [guide](../../05_system_design_and_eng/01_readings/digests/05_cloud_application_architecture_patterns_designing_building_and_moder.md) |
| Designing Distributed Systems | Brendan Burns | book | Reference | Container-level patterns (sidecar, sharded service, work queue), consulted when deploying the service. | [guide](../../05_system_design_and_eng/01_readings/digests/10_designing_distributed_systems_2nd_edition_patterns_and_paradigms_for.md) |
| System Design and Software Architecture Intensive Interview Workbook | No author named on the local file | book | Reference | Extra drill prompts for the 24 timed drills. | [guide](../../05_system_design_and_eng/01_readings/digests/40_system_design_software_architecture_intensive_interview_workbook.md) |
| A Philosophy of Software Design | John Ousterhout | book | Reference | Module design for the lab code; no part of the pass bar tests it. | [guide](../../05_system_design_and_eng/01_readings/digests/01_a_philosophy_of_software_design_2nd_edition_ousterhout_john.md) |
| Unit Testing Principles, Practices, and Patterns | Vladimir Khorikov | book | Reference | Consulted for the test suites of the labs. | [guide](../../05_system_design_and_eng/01_readings/digests/47_unit_testing_principles_practices_and_patterns_vladimir_khorikov.md) |
| Working Effectively with Legacy Code | Michael C. Feathers | book | Reference | Seams and characterisation tests, consulted for the labs. | [guide](../../05_system_design_and_eng/01_readings/digests/49_working_effectively_with_legacy_code_feathers_michael_c.md) |
| Software Engineering at Google | Titus Winters, Tom Manshreck and Hyrum Wright | book | Reference | Background on testing and change management at scale; consulted, not studied. | [guide](../../05_system_design_and_eng/01_readings/digests/36_software_engineering_at_google_lessons_learned_from_programming_over.md) |
| Advanced Algorithms and Data Structures | Marcello La Rocca | book | Not used | Belongs to ALG-601; filed in this folder only. | [guide](../../05_system_design_and_eng/01_readings/digests/02_advanced_algorithms_and_data_structures_marcello_la_rocca.md) |
| Elements of Programming Interviews in Python | Adnan Aziz, Tsung-Hsien Lee and Amit Prakash | book | Not used | Belongs to ALG-601; filed in this folder only. | [guide](../../05_system_design_and_eng/01_readings/digests/13_elements_of_programming_interviews_in_python.md) |
| Data Contracts: Developing Production-Grade Pipelines at Scale | Chad Sanderson, Mark Freeman and B. E. Schmidt | book | Not used | Data pipeline governance; nothing in the pass bar tests it. | [guide](../../05_system_design_and_eng/01_readings/digests/06_data_contracts_developing_production_grade_pipelines_at_scale_chad_s.md) |
| Data Mesh: Delivering Data-Driven Value at Scale | Zhamak Dehghani | book | Not used | Organisation of analytical data; nothing in the pass bar tests it. | [guide](../../05_system_design_and_eng/01_readings/digests/07_data_mesh_delivering_data_driven_value_at_scale_zhamak_dehghani.md) |
| Dependency Injection Principles, Practices, and Patterns | Mark Seemann and Steven van Deursen | book | Not used | Object-oriented code structure, not distributed systems. | [guide](../../05_system_design_and_eng/01_readings/digests/08_dependency_injection_principles_practices_and_patterns_mark_seemann_.md) |
| Effective TypeScript | Dan Vanderkam | book | Not used | A language book; does not serve the pass bar. | [guide](../../05_system_design_and_eng/01_readings/digests/11_effective_typescript_83_specific_ways_to_improve_your_typescript_2nd.md) |
| Fluent Python | Luciano Ramalho | book | Not used | A language book; does not serve the pass bar. | [guide](../../05_system_design_and_eng/01_readings/digests/14_fluent_python_clear_concise_and_effective_programming_2nd_edition_lu.md) |
| Functional Programming in PHP | Michael Bruno Lochemem | book | Not used | A language book; does not serve the pass bar. | [guide](../../05_system_design_and_eng/01_readings/digests/15_functional_programming_in_php_a_primer_for_composing_software_in_php.md) |
| Fundamentals of Data Engineering | Joe Reis and Matt Housley | book | Not used | Data engineering survey; belongs with DBS-701 if anywhere. | [guide](../../05_system_design_and_eng/01_readings/digests/16_fundamentals_of_data_engineering_third_early_release_joe_reis_matt_h.md) |
| Large Scale Apps with Svelte and TypeScript | Damiano Fusco | book | Not used | A front-end framework book; does not serve the pass bar. | [guide](../../05_system_design_and_eng/01_readings/digests/19_large_scale_apps_with_svelte_and_typescript_damiano_fusco.md) |
| Learn React with TypeScript | Carl Rippon | book | Not used | A front-end framework book; does not serve the pass bar. | [guide](../../05_system_design_and_eng/01_readings/digests/20_learn_react_with_typescript_third_edition_a_beginner_s_guide_to_buil.md) |
| Lecture Notes on Collaborative Software Projects | Alejandra J. Magana | book | Not used | Team project practice; the course is worked alone. | [guide](../../05_system_design_and_eng/01_readings/digests/21_lecture_notes_on_collaborative_software_projects_practices_concepts_.md) |
| Modern Testing with PHP | Mauro Chojrin | book | Not used | A language book; does not serve the pass bar. | [guide](../../05_system_design_and_eng/01_readings/digests/22_modern_testing_with_php_mauro_chojrin.md) |
| PHP 8 Objects, Patterns, and Practice | Matt Zandstra | book | Not used | A language book; does not serve the pass bar. | [guide](../../05_system_design_and_eng/01_readings/digests/24_php_8_objects_patterns_and_practice_mastering_oo_enhancements_design.md) |
| PHP 8 Objects, Patterns, and Practice, Volume 1 | Matt Zandstra | book | Not used | A language book, and the same material as the one-volume edition. | [guide](../../05_system_design_and_eng/01_readings/digests/25_php_8_objects_patterns_and_practice_volume_1_mastering_oo_enhancemen.md) |
| PHP 8 Objects, Patterns, and Practice, Volume 2 | Matt Zandstra | book | Not used | A language book, and the same material as the one-volume edition. | [guide](../../05_system_design_and_eng/01_readings/digests/26_php_8_objects_patterns_and_practice_volume_2_mastering_essential_dev.md) |
| PHP Notes for Professionals | GoalKicker.com (compiled from Stack Overflow Documentation) | book | Not used | A language reference; does not serve the pass bar. | [guide](../../05_system_design_and_eng/01_readings/digests/27_php_notes_for_professionals_php_notes_for_professionals.md) |
| PHP Programming in the AI Era | Doug Bierer and Rainier Sarabia | book | Not used | A language book; does not serve the pass bar. | [guide](../../05_system_design_and_eng/01_readings/digests/28_php_programming_in_the_ai_era_doug_bierer_rainier_sarabia.md) |
| Prompting PHP and Symfony for Web Development | Alexander Yarovoy | book | Not used | A framework book; does not serve the pass bar. | [guide](../../05_system_design_and_eng/01_readings/digests/29_prompting_php_and_symfony_for_web_development_build_production_ready.md) |
| Python Microservices Development | Tarek Ziadé | book | Not used | Framework-level service code in one language; the failure analysis this course tests is covered by the core list. | [guide](../../05_system_design_and_eng/01_readings/digests/30_python_microservices_development_build_test_deploy_and_scale_microse.md) |
| Solutions Architect's Handbook | Saurabh Shrivastava and Neelanjali Srivastav | book | Not used | Cloud architecture survey; overlaps CLD-502 and adds nothing the pass bar tests. | [guide](../../05_system_design_and_eng/01_readings/digests/32_saurabh_shrivastava_neelanjali_srivastav_solutions_architect_s_handb.md) |
| Seriously Good Software: Code That Works, Survives, and Wins | Marco Faella | book | Not used | Code quality in Java; does not serve the pass bar. | [guide](../../05_system_design_and_eng/01_readings/digests/33_seriously_good_software_code_that_works_survives_and_wins_java_marco.md) |
| Software Architecture Metrics | Christian Ciceri, Dave Farley, Neal Ford and others | book | Not used | Case studies on measuring architecture in teams; nothing in the pass bar tests it. | [guide](../../05_system_design_and_eng/01_readings/digests/34_software_architecture_metrics_case_studies_to_improve_the_quality_of.md) |
| SvelteKit Up and Running | Dylan Hildenbrand | book | Not used | A front-end framework book; does not serve the pass bar. | [guide](../../05_system_design_and_eng/01_readings/digests/39_sveltekit_up_and_running_leverage_the_power_of_a_next_generation_web.md) |
| The Art of Code | Sandrine Banas | book | Not used | An essay on code aesthetics; does not serve the pass bar. | [guide](../../05_system_design_and_eng/01_readings/digests/43_the_art_of_code_the_surprising_power_of_beauty_in_software_developme.md) |
| The Data Warehouse Lifecycle Toolkit | Ralph Kimball, Margy Ross, Warren Thornthwaite and others | book | Not used | Data warehousing; belongs with DBS-701 if anywhere. | [guide](../../05_system_design_and_eng/01_readings/digests/44_the_data_warehouse_lifecycle_toolkit_2nd_ed_ralph_kimball_margy_ross.md) |
| The Product-Minded Engineer | Drew Hoskins | book | Not used | Product thinking; does not serve the pass bar. | [guide](../../05_system_design_and_eng/01_readings/digests/45_the_product_minded_engineer_drew_hoskins.md) |
| Web Programming with PHP and MySQL | Max Bramer | book | Not used | An introductory language book; does not serve the pass bar. | [guide](../../05_system_design_and_eng/01_readings/digests/48_web_programming_with_php_and_mysql_a_practical_guide_max_bramer.md) |

## Core sources, unit by unit

### System Design Interview: An Insider's Guide (volume 1)

Alex Xu. Second edition, 2020, independently published; 16 chapters. Local file, not tracked. Unit pointers: checked against the local copy's table of contents. Prepares: the recorded defence, the readiness check.

[Assignment sheets](xu_vol1.md) · [test forms](xu_vol1.tests.md) · [answer key](xu_vol1.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `SYS-601/xu_vol1/u01` | [Estimates, rate limits, consistent hashing and the first building blocks](xu_vol1.md#u01) | Chapters 1 to 7: scaling a single server, back-of-the-envelope estimation, the interview framework, rate limiter, consistent hashing, key-value store, unique ID generator | 6 | Q1, week 2 |

### Designing Data-Intensive Applications

Martin Kleppmann and Chris Riccomini. O'Reilly, second edition (the local copy). Its chapters 6 to 10 cover the ground of chapters 5 to 9 of the first edition (2017). Local file, not tracked. Unit pointers: checked against the local copy's table of contents. Prepares: the closed-book exam paper, the recorded defence.

[Assignment sheets](ddia.md) · [test forms](ddia.tests.md) · [answer key](ddia.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `SYS-601/ddia/u01` | [Single-leader replication, failover and replication lag](ddia.md#u01) | Chapter 6, first part: single-leader replication, synchronous and asynchronous followers, node outages, replication logs, problems with replication lag | 6 | Q1, week 3 |
| `SYS-601/ddia/u02` | [Leaderless replication, quorums and concurrent writes](ddia.md#u02) | Chapter 6, second part: multi-leader replication and write conflicts, leaderless replication, quorum reads and writes, detecting concurrent writes | 6 | Q1, week 5 |
| `SYS-601/ddia/u03` | [Sharding, hot keys, rebalancing and secondary indexes](ddia.md#u03) | Chapter 7: sharding by key range and by hash, skewed workloads and hot spots, rebalancing, request routing, local and global secondary indexes | 5 | Q1, week 6 |
| `SYS-601/ddia/u04` | [Weak isolation: read committed, snapshot isolation, lost updates, write skew](ddia.md#u04) | Chapter 8, first part: what a transaction is, read committed, snapshot isolation, lost updates, write skew and phantoms | 6 | Q1, week 7 |
| `SYS-601/ddia/u05` | [Serializability and atomic commit](ddia.md#u05) | Chapter 8, second part: actual serial execution, two-phase locking, serializable snapshot isolation, two-phase commit and distributed transactions | 6 | Q1, week 9 |
| `SYS-601/ddia/u06` | [Unreliable networks, clocks and process pauses](ddia.md#u06) | Chapter 9: partial failures, unreliable networks and timeouts, unreliable clocks, process pauses, majorities, leases and fencing | 6 | Q1, week 10 |
| `SYS-601/ddia/u07` | [Linearizability, logical clocks and consensus](ddia.md#u07) | Chapter 10: linearizability and its cost, ID generators and logical clocks, consensus and its equivalent forms, coordination services | 7 | Q1, week 11 |

### In Search of an Understandable Consensus Algorithm (Extended Version)

Diego Ongaro and John Ousterhout. Extended version of the USENIX ATC 2014 paper, as posted on raft.github.io. Free online: https://raft.github.io/raft.pdf. Unit pointers: from memory, to be confirmed on first use. Prepares: the closed-book exam paper, the public artifact.

[Assignment sheets](raft.md) · [test forms](raft.tests.md) · [answer key](raft.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `SYS-601/raft/u01` | [Leader election, log replication and the safety rules](raft.md#u01) | Extended version, section 5: Raft basics, leader election, log replication, the election restriction and committing entries from earlier terms | 5 | Q2, week 5 |
| `SYS-601/raft/u02` | [Membership changes, log compaction and client interaction](raft.md#u02) | Extended version, sections 6 to 8: joint consensus, snapshots and InstallSnapshot, client interaction and linearizable semantics | 3 | Q2, week 8 |

### Spanner: Google's Globally-Distributed Database

James C. Corbett, Jeffrey Dean and others. OSDI 2012 conference version, 14 pages. Local file, not tracked. Unit pointers: checked against the local copy's table of contents. Prepares: the closed-book exam paper, the recorded defence.

[Assignment sheets](spanner.md) · [test forms](spanner.tests.md) · [answer key](spanner.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `SYS-601/spanner/u01` | [TrueTime, commit wait and timestamped reads](spanner.md#u01) | Sections 2 to 4: implementation (spanservers, Paxos groups, directories), the TrueTime API, concurrency control (timestamps, commit wait, safe time, read-only transactions) | 4 | Q2, week 11 |

### Release It! Design and Deploy Production-Ready Software

Michael T. Nygard. Pragmatic Bookshelf, second edition, 2018. Local file, not tracked. Unit pointers: checked against the local copy's table of contents. Prepares: the recorded defence, the public artifact.

[Assignment sheets](release_it.md) · [test forms](release_it.tests.md) · [answer key](release_it.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `SYS-601/release_it/u01` | [Stability antipatterns](release_it.md#u01) | Chapter 4: integration points, chain reactions, cascading failures, users, blocked threads, self-denial attacks, scaling effects, unbalanced capacities, dogpile, force multiplier, slow responses, unbounded result sets | 5 | Q4, week 6 |
| `SYS-601/release_it/u02` | [Stability patterns](release_it.md#u02) | Chapter 5: timeouts, circuit breaker, bulkheads, steady state, fail fast, let it crash, handshaking, test harnesses, decoupling middleware, shed load, create back pressure, governor | 5 | Q4, week 11 |
