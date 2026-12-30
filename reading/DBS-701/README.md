# DBS-701: Reading and Problem Sets

Generated from [`literature/DBS-701.json`](../../literature/DBS-701.json). Course page: [`06_dbms_and_oss_creator/README.md`](../../06_dbms_and_oss_creator/README.md). How a unit is worked: [`reading/README.md`](../README.md).

The reading serves three things: the subsystems of the public storage engine, the two recorded defences in which a subsystem is explained and changed, and one closed-book MIT database quiz. Petrov and four papers carry the engine; the CMU lectures carry the quiz.

7 core source(s), 14 units, 80 of the course's 300 hours. A sitting is 15 points; 12 passes.

## Sources

| Source | Authors | Kind | Tier | Why it is listed | Reading guide |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [Database Internals: A Deep Dive into How Distributed Data Systems Work](petrov.md) | Alex Petrov | book | Core | Part I is the map for the engine: page layout, B-trees, buffer management, recovery and log-structured storage, each of which is a subsystem a defence can pick. | [guide](../../06_dbms_and_oss_creator/01_readings/digests/01_database_internals_a_deep_dive_into_how_distributed_data_systems_wor.md) |
| [CMU 15-445/645 Introduction to Database Systems](cmu_15445.md) | Andy Pavlo and the Carnegie Mellon Database Group | course | Core | The lecture strand that prepares the closed-book quiz: indexes, sorting and joins, query optimization and concurrency control at the level of a 6.830 paper. |  |
| [ARIES: A Transaction Recovery Method Supporting Fine-Granularity Locking and Partial Rollbacks Using Write-Ahead Logging](aries.md) | C. Mohan, Don Haderle, Bruce Lindsay, Hamid Pirahesh, Peter Schwarz | paper | Core | The engine's crash recovery follows it, and a log trace with exact LSNs is a standard quiz problem. |  |
| [The Log-Structured Merge-Tree (LSM-Tree)](lsm_oneil.md) | Patrick O'Neil, Edward Cheng, Dieter Gawlick, Elizabeth O'Neil | paper | Core | The cost argument behind the engine's storage layout: why batched merges beat in-place index updates and how component ratios set the write cost. |  |
| [WiscKey: Separating Keys from Values in SSD-Conscious Storage](wisckey.md) | Lanyu Lu, Thanumalai Sankaranarayana Pillai, Andrea Arpaci-Dusseau, Remzi Arpaci-Dusseau | paper | Core | Shows with numbers how much of an LSM-tree's write amplification is value bytes, and what a value log costs in garbage collection and crash handling. |  |
| [Serializable Isolation for Snapshot Databases](cahill_ssi.md) | Michael Cahill, Uwe Röhm, Alan Fekete | paper | Core | The algorithm behind the isolation level the engine claims and the Elle check has to confirm. |  |
| [FoundationDB: A Distributed Unbundled Transactional Key Value Store](fdb_simulation.md) | Jingyu Zhou, Meng Xu, Alexander Shraer and others | paper | Core | Its section on simulation testing is the model for the engine's deterministic simulation harness; the course's paper list cites it under the title of the 2014 talk on the same method. |  |
| Testing Distributed Systems w/ Deterministic Simulation | Will Wilson | audio | Reference | The Strange Loop 2014 talk whose title the paper list uses; watched once alongside the FoundationDB paper, no problems are set on it. |  |
| MIT 6.830 and 6.5830 Database Systems: past quizzes with solutions | Samuel Madden and the MIT database group | standard | Reference | The registered exam papers; they set the level of every problem here and are sat, not studied, so that the picked paper stays unseen. |  |
| Designing Data-Intensive Applications | Martin Kleppmann | book | Reference | Chapters 3, 7, 8 and 9 give a second explanation of storage, transactions and consistency; it is a core source of SYS-601 and is only consulted here. |  |
| Spanner: Google's Globally-Distributed Database | James Corbett, Jeffrey Dean and others | paper | Reference | Background for the distributed work kept for v0.2; read in SYS-601. |  |
| In Search of an Understandable Consensus Algorithm | Diego Ongaro, John Ousterhout | paper | Reference | Replication is outside v0.1 and the paper is worked through in SYS-601; consulted if a defence question touches it. |  |
| CMU 15-721 Advanced Database Systems | Andy Pavlo | course | Reference | Single lectures are consulted for MVCC design choices and for one of the 12 paper critiques; the course as a whole is beyond the pass bar. |  |
| LeanStore: In-Memory Data Management Beyond Main Memory | Viktor Leis, Michael Haubenschild, Alfons Kemper, Thomas Neumann | paper | Reference | A candidate for a paper critique on buffer management; the engine's buffer pool does not depend on it. |  |
| The Bw-Tree: A B-tree for New Hardware Platforms | Justin Levandoski, David Lomet, Sudipta Sengupta | paper | Reference | Consulted with Petrov's chapter 6 on B-tree variants; a candidate for a paper critique. |  |
| An Introduction to B-epsilon-trees and Write-Optimization | Michael Bender, Martin Farach-Colton, William Jannen and others | paper | Reference | Consulted with Petrov's chapter 6 for the middle ground between B-trees and LSM-trees; a candidate for a paper critique. |  |
| Efficient Locking for Concurrent Operations on B-Trees | Philip Lehman, S. Bing Yao | paper | Reference | The B-link tree named in the course scope; consulted with the unit on index latching. |  |
| Designing Access Methods: The RUM Conjecture | Manos Athanassoulis, Michael Kester, Lukas Maas and others | paper | Reference | The read, update and memory trade-off named in the course scope; a short read that frames the B-tree against the LSM-tree. |  |
| Generalized Isolation Level Definitions | Atul Adya, Barbara Liskov, Patrick O'Neil | paper | Reference | Defines the anomalies G0 to G2 that the recitation drills and the Elle report use. |  |
| Elle: Inferring Isolation Anomalies from Experimental Observations | Kyle Kingsbury, Peter Alvaro | paper | Reference | Explains what the checker in the engine's CI reports; consulted when wiring up the history check. |  |
| Benchmarking Cloud Serving Systems with YCSB | Brian Cooper, Adam Silberstein, Erwin Tam, Raghu Ramakrishnan, Russell Sears | paper | Reference | Needed only for the stretch benchmark write-up. |  |
| Rust Atomics and Locks: Low-Level Concurrency in Practice | Mara Bos | book | Reference | Consulted when the engine needs an atomic or a lock it does not get from the standard library; the lock-free audit is stretch work. | [guide](../../06_dbms_and_oss_creator/01_readings/digests/04_rust_atomics_and_locks_low_level_concurrency_in_practice_mara_bos.md) |
| Practical TLA+: Planning Driven Development | Hillel Wayne | book | Reference | Serves the stretch goal of a TLA+ specification checked with TLC; not needed for the pass bar. | [guide](../../06_dbms_and_oss_creator/01_readings/digests/03_practical_tla_planning_driven_development_hillel_wayne.md) |
| DuckDB in Action | Mark Needham, Michael Hunger, Michael Simons | book | Not used | A user's guide to an analytical SQL engine; vectorized SQL execution belongs to v0.2, outside this course. | [guide](../../06_dbms_and_oss_creator/01_readings/digests/02_duckdb_in_action_meap_v08_mark_needham_michael_hunger_etc.md) |
| MonetDB/X100: Hyper-Pipelining Query Execution | Peter Boncz, Marcin Zukowski, Niels Nes | paper | Not used | Vectorized execution is planned for v0.2 and does not serve the key-value engine or the quiz. |  |
| Efficiently Compiling Efficient Query Plans for Modern Hardware | Thomas Neumann | paper | Not used | Query compilation is planned for v0.2 and does not serve the key-value engine or the quiz. |  |
| Access Path Selection in a Relational Database Management System | Patricia Selinger, Morton Astrahan, Donald Chamberlin, Raymond Lorie, Thomas Price | paper | Not used | The join optimizer named for v0.2; the quiz level of optimization is covered by the CMU lectures. |  |

## Core sources, unit by unit

### Database Internals: A Deep Dive into How Distributed Data Systems Work

Alex Petrov. O'Reilly, 2019, first edition. Part I (chapters 1 to 7) is worked through; Part II on distributed systems is consulted only.. Local file, not tracked. Unit pointers: checked against the local copy's table of contents. Prepares: the recorded defence, the public artifact, the closed-book exam paper.

[Assignment sheets](petrov.md) · [test forms](petrov.tests.md) · [answer key](petrov.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `DBS-701/petrov/u01` | [Storage engine architecture and B-tree basics](petrov.md#u01) | Chapters 1 and 2 | 6 | Q1, week 3 |
| `DBS-701/petrov/u02` | [Page layout, slotted pages and B-tree implementation](petrov.md#u02) | Chapters 3 and 4 | 6 | Q1, week 5 |
| `DBS-701/petrov/u03` | [Buffer management, the write-ahead rule and recovery policies](petrov.md#u03) | Chapter 5 | 6 | Q1, week 7 |
| `DBS-701/petrov/u04` | [B-tree variants and log-structured storage](petrov.md#u04) | Chapters 6 and 7 | 7 | Q1, week 10 |

### CMU 15-445/645 Introduction to Database Systems

Andy Pavlo and the Carnegie Mellon Database Group. Fall 2023 offering: lecture videos, slides and notes. Units are named by lecture topic because lecture numbers differ between terms.. Free online: 15445.courses.cs.cmu.edu. Unit pointers: from memory, to be confirmed on first use. Prepares: the closed-book exam paper.

[Assignment sheets](cmu_15445.md) · [test forms](cmu_15445.tests.md) · [answer key](cmu_15445.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `DBS-701/cmu_15445/u01` | [Hash tables, B+tree indexes and index latching](cmu_15445.md#u01) | Lectures on hash tables, B+tree indexes and index concurrency control | 5 | Q2, week 2 |
| `DBS-701/cmu_15445/u02` | [External sorting and join algorithms](cmu_15445.md#u02) | Lectures on sorting and aggregation and on join algorithms | 6 | Q2, week 3 |
| `DBS-701/cmu_15445/u03` | [Query execution, cost estimation and join ordering](cmu_15445.md#u03) | Lectures on query execution and on query planning and optimization | 5 | Q2, week 4 |
| `DBS-701/cmu_15445/u04` | [Serializability, two-phase locking and deadlocks](cmu_15445.md#u04) | Lectures on concurrency control theory and on two-phase locking | 6 | Q2, week 6 |
| `DBS-701/cmu_15445/u05` | [Timestamp ordering, multiversioning and isolation levels](cmu_15445.md#u05) | Lectures on timestamp ordering and optimistic concurrency control and on multi-version concurrency control | 6 | Q2, week 7 |

### ARIES: A Transaction Recovery Method Supporting Fine-Granularity Locking and Partial Rollbacks Using Write-Ahead Logging

C. Mohan, Don Haderle, Bruce Lindsay, Hamid Pirahesh, Peter Schwarz. ACM Transactions on Database Systems 17(1), 1992. Free online: the author's copy and course reading lists carry the paper; search by title. Unit pointers: from memory, to be confirmed on first use. Prepares: the closed-book exam paper, the public artifact, the recorded defence, the readiness check.

[Assignment sheets](aries.md) · [test forms](aries.tests.md) · [answer key](aries.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `DBS-701/aries/u01` | [Restart recovery: analysis, redo, undo and compensation records](aries.md#u01) | Sections on the overview of ARIES, data structures, normal processing and restart processing (sections 3 to 6 in the journal version) | 8 | Q2, week 9 |

### The Log-Structured Merge-Tree (LSM-Tree)

Patrick O'Neil, Edward Cheng, Dieter Gawlick, Elizabeth O'Neil. Acta Informatica 33(4), 1996. Free online: the first author's university page carries the paper; search by title. Unit pointers: from memory, to be confirmed on first use. Prepares: the public artifact, the recorded defence, the readiness check.

[Assignment sheets](lsm_oneil.md) · [test forms](lsm_oneil.tests.md) · [answer key](lsm_oneil.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `DBS-701/lsm_oneil/u01` | [Rolling merges and the multi-component cost argument](lsm_oneil.md#u01) | Sections on the two-component LSM-tree algorithm and on cost-performance and the multi-component LSM-tree (sections 2 and 3) | 4 | Q2, week 10 |

### WiscKey: Separating Keys from Values in SSD-Conscious Storage

Lanyu Lu, Thanumalai Sankaranarayana Pillai, Andrea Arpaci-Dusseau, Remzi Arpaci-Dusseau. USENIX FAST 2016. Free online: usenix.org/conference/fast16. Unit pointers: from memory, to be confirmed on first use. Prepares: the public artifact, the readiness check.

[Assignment sheets](wisckey.md) · [test forms](wisckey.tests.md) · [answer key](wisckey.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `DBS-701/wisckey/u01` | [Key-value separation, the value log and its garbage collection](wisckey.md#u01) | Sections on background and motivation (write and read amplification) and on the WiscKey design (sections 2 and 3) | 4 | Q2, week 11 |

### Serializable Isolation for Snapshot Databases

Michael Cahill, Uwe Röhm, Alan Fekete. ACM SIGMOD 2008. Free online: the authors' university pages carry the paper; search by title. Unit pointers: from memory, to be confirmed on first use. Prepares: the public artifact, the recorded defence, the readiness check.

[Assignment sheets](cahill_ssi.md) · [test forms](cahill_ssi.tests.md) · [answer key](cahill_ssi.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `DBS-701/cahill_ssi/u01` | [Dangerous structures and the serializable snapshot isolation algorithm](cahill_ssi.md#u01) | Sections on background (snapshot isolation, write skew, the serialization graph) and on the Serializable SI algorithm (sections 2 and 3) | 6 | Q3, week 11 |

### FoundationDB: A Distributed Unbundled Transactional Key Value Store

Jingyu Zhou, Meng Xu, Alexander Shraer and others. ACM SIGMOD 2021. Free online: foundationdb.org/files/fdb-paper.pdf. Unit pointers: from memory, to be confirmed on first use. Prepares: the public artifact, the recorded defence, the readiness check.

[Assignment sheets](fdb_simulation.md) · [test forms](fdb_simulation.tests.md) · [answer key](fdb_simulation.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `DBS-701/fdb_simulation/u01` | [Deterministic simulation testing](fdb_simulation.md#u01) | Section on simulation testing (section 4), with the parts of the design section that describe the single-threaded actor model it rests on | 5 | Q1, week 11 |
