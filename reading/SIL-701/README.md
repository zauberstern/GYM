# SIL-701: Reading and Problem Sets

Generated from [`literature/SIL-701.json`](../../literature/SIL-701.json). Course page: [`08_os_compilers_and_silicon/README.md`](../../08_os_compilers_and_silicon/README.md). How a unit is worked: [`reading/README.md`](../README.md).

The reading prepares one closed-book MIT 6.1810 final and supports the three lab repositories. Two operating-systems texts carry the exam; one kernel text, one compiler text and the TCP lab handouts carry the labs and the recorded change.

5 core source(s), 13 units, 60 of the course's 240 hours. A sitting is 15 points; 12 passes.

## Sources

| Source | Authors | Kind | Tier | Why it is listed | Reading guide |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [Operating Systems: Three Easy Pieces](ostep.md) | Remzi H. Arpaci-Dusseau and Andrea C. Arpaci-Dusseau | book | Core | The textbook behind the scheduling, paging, concurrency and crash-consistency questions that operating-systems exams ask. | [guide](../../08_os_compilers_and_silicon/01_readings/digests/02_operating_systems_three_easy_pieces_remzi_h_arpaci_dusseau_etc.md) |
| [xv6: a simple, Unix-like teaching operating system](xv6_book.md) | Russ Cox, Frans Kaashoek and Robert Morris | book | Core | The text that MIT 6.1810 exams examine: every final asks about xv6's page tables, traps, locks and log. |  |
| [rCore-Tutorial-Book-v3](rcore_book.md) | Yifan Wu and the rCore-OS community (Tsinghua University) | book | Core | The step-by-step text for the Rust kernel whose chapter tests are the first third of the pass bar. |  |
| [Engineering a Compiler](eac.md) | Keith D. Cooper and Linda Torczon | book | Core | Covers the liveness analysis, SSA construction and graph-colouring allocation that the later minidecaf stages and a requested change in them require. |  |
| [CS144 Introduction to Computer Networking: lab checkpoint handouts](cs144_labs.md) | Keith Winstein and the Stanford CS144 staff | course | Core | The specification of the user-space TCP stack whose test suite is part of the pass bar. |  |
| MIT 6.1810 (formerly 6.S081) Operating System Engineering: lectures, xv6 labs and past exams | Frans Kaashoek, Robert Morris and course staff | course | Reference | Source of the registered final papers and of the xv6 labs; lectures are watched only where a book unit leaves a gap. |  |
| rCore-Tutorial-Code (LearningOS) | rCore-OS and LearningOS contributors | course | Reference | Reference code and test harness for each rCore chapter; consulted while doing the labs, not read as a text. |  |
| MiniDecaf tutorial | Tsinghua University compiler course staff (decaf-lang) | course | Reference | The stage-by-stage lab instructions for the compiler; read as each stage is built, with no separate mastery test. |  |
| Compilers: Principles, Techniques, and Tools | Alfred V. Aho, Monica S. Lam, Ravi Sethi and Jeffrey D. Ullman | book | Reference | Second reference for parsing theory and data-flow frameworks when Cooper and Torczon is too brief. |  |
| MIT 6.035 Computer Language Engineering | Martin Rinard, Saman Amarasinghe and course staff | course | Reference | Lecture notes on code generation and optimisation, consulted for a second explanation of a compiler stage. |  |
| TCP-Lab-Docs (thu-cs-lab) | Tsinghua University computer networks course staff | course | Reference | A second description of TCP state handling, consulted when a CS144 checkpoint test fails for an unclear reason. |  |
| Computer Architecture: A Quantitative Approach | John L. Hennessy and David A. Patterson | book | Reference | Looked up for caches, TLB hardware and pipelining when an operating-systems unit depends on them. |  |
| Stanford CS144 lecture videos and notes | Nick McKeown, Philip Levis and Keith Winstein | course | Reference | Background on TCP and IP behind the checkpoint handouts; watched only for the topic a checkpoint needs. |  |
| Systems Performance: Enterprise and the Cloud | Brendan Gregg | book | Reference | Method and tools for the profiling assignment and the stretch benchmark write-up; the kernel labs and the exam do not depend on it. | [guide](../../08_os_compilers_and_silicon/01_readings/digests/03_systems_performance_brendan_gregg.md) |
| C++ Concurrency in Action | Anthony Williams | book | Reference | Memory-order rules and lock-free queue design for the stretch ring buffer; not needed for the pass bar. | [guide](../../08_os_compilers_and_silicon/01_readings/digests/01_c_concurrency_in_action_anthony_williams.md) |
| uCore OS lab | Tsinghua University operating systems course staff | course | Not used | The older C teaching kernel for x86; it duplicates the rCore labs and is not part of the pass bar. |  |
| decaf-2019 | Mingkuan Xu | course | Not used | A finished solution repository for an older version of the compiler lab; reading it would defeat the lab. |  |
| thinpad_top, tanlabs and HPC-Lab-Docs (thu-cs-lab) | Tsinghua University computer organisation, networking and HPC course staff | course | Not used | FPGA processor, router hardware and parallel-computing labs; none of them is in the pass bar. |  |
| CMU 15-418 Parallel Computer Architecture and Programming | Kayvon Fatahalian, Todd Mowry and course staff | course | Not used | Parallel programming and SIMD are outside the pass bar and the stretch goal. |  |
| REKCARC-TSC-UHT | PKUanonym and contributors | course | Not used | An archive of past Tsinghua course materials; nothing in it is assessed here. |  |
| iiisthu course repositories | Institute for Interdisciplinary Information Sciences, Tsinghua University | course | Not used | Named in the course table as a pointer only; no specific material from it serves the pass bar. |  |

## Core sources, unit by unit

### Operating Systems: Three Easy Pieces

Remzi H. Arpaci-Dusseau and Andrea C. Arpaci-Dusseau. Arpaci-Dusseau Books, version 1.x (51 numbered chapters; numbers as in the local copy and at ostep.org). Local file, not tracked. Unit pointers: checked against the local copy's table of contents. Prepares: the closed-book exam paper.

[Assignment sheets](ostep.md) · [test forms](ostep.tests.md) · [answer key](ostep.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `SIL-701/ostep/u01` | [CPU scheduling: FIFO, SJF, STCF, round robin and MLFQ](ostep.md#u01) | Chapters 7 to 9 (scheduling introduction, multi-level feedback queue, proportional share) | 5 | Q5, week 2 |
| `SIL-701/ostep/u02` | [Paging, TLBs and multi-level page tables](ostep.md#u02) | Chapters 18 to 20 (paging introduction, TLBs, smaller tables) | 5 | Q5, week 3 |
| `SIL-701/ostep/u03` | [Locks, condition variables and deadlock](ostep.md#u03) | Chapters 28, 30, 31 and 32 (locks, condition variables, semaphores, common concurrency problems) | 5 | Q5, week 4 |
| `SIL-701/ostep/u04` | [File-system layout and crash consistency](ostep.md#u04) | Chapters 40 and 42 (file-system implementation, FSCK and journaling) | 5 | Q5, week 5 |

### xv6: a simple, Unix-like teaching operating system

Russ Cox, Frans Kaashoek and Robert Morris. RISC-V edition, 2024 revision (ten chapters: interfaces, organisation, page tables, traps, interrupts, locking, scheduling, file system, concurrency revisited, summary). Free online: pdos.csail.mit.edu/6.1810. Unit pointers: from memory, to be confirmed on first use. Prepares: the closed-book exam paper.

[Assignment sheets](xv6_book.md) · [test forms](xv6_book.tests.md) · [answer key](xv6_book.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `SIL-701/xv6_book/u01` | [Sv39 page tables and the xv6 address space](xv6_book.md#u01) | Chapters 2 and 3 (operating system organisation; page tables) | 5 | Q5, week 7 |
| `SIL-701/xv6_book/u02` | [Traps, system calls and page faults](xv6_book.md#u02) | Chapter 4 (traps and system calls, including page-fault exceptions) and chapter 5 (interrupts and device drivers) | 5 | Q5, week 8 |
| `SIL-701/xv6_book/u03` | [Spinlocks, scheduling, sleep and wakeup](xv6_book.md#u03) | Chapters 6, 7 and 9 (locking; scheduling; concurrency revisited) | 5 | Q5, week 9 |
| `SIL-701/xv6_book/u04` | [The xv6 file system and its log](xv6_book.md#u04) | Chapter 8 (file system: buffer cache, logging, block allocator, inodes, directories, path names) | 5 | Q5, week 10 |

### rCore-Tutorial-Book-v3

Yifan Wu and the rCore-OS community (Tsinghua University). Third version, online edition (chapters 0 to 9), in Chinese. Free online: rcore-os.cn/rCore-Tutorial-Book-v3. Unit pointers: from memory, to be confirmed on first use. Prepares: the public artifact, the recorded defence.

[Assignment sheets](rcore_book.md) · [test forms](rcore_book.tests.md) · [answer key](rcore_book.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `SIL-701/rcore_book/u01` | [Trap contexts, task switching, stride scheduling and address spaces in rCore](rcore_book.md#u01) | Chapters 2 to 5 (batch system and traps; multiprogramming and time sharing; address spaces; processes) | 4 | Q5, week 11 |

### Engineering a Compiler

Keith D. Cooper and Linda Torczon. Morgan Kaufmann, 2011, second edition. To buy or borrow. Unit pointers: from memory, to be confirmed on first use. Prepares: the public artifact, the recorded defence.

[Assignment sheets](eac.md) · [test forms](eac.tests.md) · [answer key](eac.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `SIL-701/eac/u01` | [Live variables and iterative data-flow analysis](eac.md#u01) | Chapter 8, section 8.6.1 (live information), and chapter 9, section 9.2 (iterative data-flow analysis) | 4 | Q6, week 3 |
| `SIL-701/eac/u02` | [Dominance and construction of SSA form](eac.md#u02) | Chapter 5, section 5.4.2 (static single-assignment form), and chapter 9, sections 9.2.1 and 9.3 (dominance; building SSA) | 4 | Q6, week 6 |
| `SIL-701/eac/u03` | [Register allocation by graph colouring](eac.md#u03) | Chapter 13 (register allocation), the sections on global allocation: live ranges, spill costs, the interference graph, top-down and bottom-up colouring, coalescing | 4 | Q6, week 9 |

### CS144 Introduction to Computer Networking: lab checkpoint handouts

Keith Winstein and the Stanford CS144 staff. Checkpoints 0 to 7 as published for the Minnow code base (2023 onward). Free online: cs144.stanford.edu. Unit pointers: from memory, to be confirmed on first use. Prepares: the public artifact, the recorded defence.

[Assignment sheets](cs144_labs.md) · [test forms](cs144_labs.tests.md) · [answer key](cs144_labs.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `SIL-701/cs144_labs/u01` | [Reassembly, 32-bit sequence numbers, the receive window and the retransmission timer](cs144_labs.md#u01) | Checkpoints 0 to 3 of the lab handouts (byte stream; reassembler; wrapping integers and the TCP receiver; the TCP sender) | 4 | Q6, week 11 |
