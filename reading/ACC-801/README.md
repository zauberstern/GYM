# ACC-801: Reading and Problem Sets

Generated from [`literature/ACC-801.json`](../../literature/ACC-801.json). Course page: [`16_accelerated_computing/README.md`](../../16_accelerated_computing/README.md). How a unit is worked: [`reading/README.md`](../README.md).

The reading supplies the models that the repository's figures are checked against: SIMT execution and GPU memory, the roofline, the scaling laws, the cost of collectives, and the leaf-spine fabric with its congestion signals. There is no outside exam; the units prepare the kernel, the fabric lab, the serving benchmark and the recorded defence.

5 core source(s), 8 units, 40 of the course's 180 hours. A sitting is 15 points; 12 passes.

## Sources

| Source | Authors | Kind | Tier | Why it is listed | Reading guide |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [Programming Massively Parallel Processors: A Hands-on Approach](pmpp.md) | Wen-mei W. Hwu, David B. Kirk and Izzat El Hajj | book | Core | The standard text on how a GPU executes threads and serves memory, which the custom kernel and its profile depend on. |  |
| [Roofline: An Insightful Visual Performance Model for Multicore Architectures](roofline.md) | Samuel Williams, Andrew Waterman and David Patterson | paper | Core | Defines the chart the kernel is published on and the bound against which its share of memory bandwidth or arithmetic throughput is stated. |  |
| [Introduction to Parallel Computing](grama.md) | Ananth Grama, Anshul Gupta, George Karypis and Vipin Kumar | book | Core | Gives the speedup and efficiency metrics and the start-up plus per-byte cost model used to predict all-reduce and all-to-all times before they are measured. |  |
| [RFC 7938: Use of BGP for Routing in Large-Scale Data Centers](rfc7938.md) | Petr Lapukhov, Ariff Premji and Jon Mitchell (editor) | paper | Core | The design the simulated fabric follows: Clos topology, EBGP on every link, the AS numbering and equal-cost multipath, which the scripted BGP faults break. |  |
| [Congestion Control for Large-Scale RDMA Deployments](dcqcn.md) | Yibo Zhu, Haggai Eran, Daniel Firestone, Chuanxiong Guo, Marina Lipshteyn, Yehonatan Liron, Jitendra Padhye, Shachar Raindel, Mohamad Haj Yahia and Ming Zhang | paper | Core | Explains why RoCEv2 needs ECN-based rate control on top of priority flow control, and is a model of an evaluation reported with medians and tails. |  |
| Computer Architecture: A Quantitative Approach | John L. Hennessy and David A. Patterson | book | Reference | The chapter on data-level parallelism in vector, SIMD and GPU architectures is the second explanation of SIMT and of the roofline when a unit leaves a gap. |  |
| BGP in the Data Center | Dinesh G. Dutt | book | Reference | A short practical account of the RFC 7938 design with configuration in FRRouting; consulted while building the fabric lab and its BGP faults. |  |
| RFC 3168: The Addition of Explicit Congestion Notification (ECN) to IP | K. Ramakrishnan, Sally Floyd and David Black | paper | Reference | The definition of the ECN field and of the TCP response to it; sections 5 and 6 are read before the DCQCN unit. |  |
| CUDA C++ Programming Guide | NVIDIA Corporation | course | Reference | Looked up for the exact limits and semantics of threads, blocks, shared memory and streams while writing the kernel. |  |
| Triton language documentation | The Triton authors (OpenAI and contributors) | course | Reference | Looked up for the language's block-level programming model and autotuning if the kernel is written in Triton instead of CUDA C++. |  |
| Systems Performance: Enterprise and the Cloud | Brendan Gregg | book | Reference | The methodology and benchmarking chapters are the checklist for the serving benchmark and the postmortem; no mastery test is set on them here. |  |
| Optimization of Collective Communication Operations in MPICH | Rajeev Thakur, Rolf Rabenseifner and William Gropp | paper | Reference | Shows how a real library switches between collective algorithms by message size and process count, which the cost-model unit only predicts. |  |
| Reevaluating Amdahl's Law | John L. Gustafson | paper | Reference | The two-page original of the scaled-speedup argument, read beside the chapter on analytical modelling. |  |
| FRRouting User Guide | The FRRouting project contributors | course | Reference | Reference for the BGP configuration and show commands used in the Containerlab fabric and in the live diagnosis. |  |

## Core sources, unit by unit

### Programming Massively Parallel Processors: A Hands-on Approach

Wen-mei W. Hwu, David B. Kirk and Izzat El Hajj. Morgan Kaufmann (Elsevier), 2022, fourth edition; chapter numbers as on the publisher's page. To buy or borrow. Unit pointers: checked against the publisher's or author's page. Prepares: the public artifact, the readiness check.

[Assignment sheets](pmpp.md) · [test forms](pmpp.tests.md) · [answer key](pmpp.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `ACC-801/pmpp/u01` | [Blocks, warps and the SIMT execution model](pmpp.md#u01) | Chapter 4 (Compute Architecture and Scheduling) | 5 | Q8, week 3 |
| `ACC-801/pmpp/u02` | [Memory on a GPU: registers, shared memory, global memory and coalescing](pmpp.md#u02) | Chapters 5 and 6 (Memory Architecture and Data Locality; Performance Considerations) | 5 | Q8, week 5 |

### Roofline: An Insightful Visual Performance Model for Multicore Architectures

Samuel Williams, Andrew Waterman and David Patterson. Communications of the ACM 52(4), April 2009; section numbers as in the authors' technical report UCB/EECS-2008-134 (October 2008), which has a longer title. Free online: www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-134.html. Unit pointers: checked against the publisher's or author's page. Prepares: the public artifact, the recorded defence.

[Assignment sheets](roofline.md) · [test forms](roofline.tests.md) · [answer key](roofline.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `ACC-801/roofline/u01` | [The roofline model: operational intensity, the two roofs and the ceilings under them](roofline.md#u01) | Sections 3, 4, 5 and 7 as numbered in the technical report (The Roofline Model; Adding Ceilings to the Model; Tying the 3Cs to Operational Intensity; Fallacies about Roofline) | 6 | Q8, week 7 |

### Introduction to Parallel Computing

Ananth Grama, Anshul Gupta, George Karypis and Vipin Kumar. Addison-Wesley, 2003, second edition; chapter titles as on the authors' contents page. To buy or borrow. Unit pointers: checked against the publisher's or author's page. Prepares: the public artifact, the recorded defence.

[Assignment sheets](grama.md) · [test forms](grama.tests.md) · [answer key](grama.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `ACC-801/grama/u01` | [Speedup, efficiency and the laws of Amdahl and Gustafson](grama.md#u01) | Chapter 5 (Analytical Modeling of Parallel Programs): performance metrics, the effect of granularity, scalability and minimum execution time | 5 | Q8, week 9 |
| `ACC-801/grama/u02` | [Collective communication: broadcast, reduction, all-reduce and their cost models](grama.md#u02) | Chapter 4 (Basic Communication Operations), with the communication cost model of chapter 2 (Parallel Programming Platforms) | 5 | Q8, week 11 |

### RFC 7938: Use of BGP for Routing in Large-Scale Data Centers

Petr Lapukhov, Ariff Premji and Jon Mitchell (editor). IETF, Informational, August 2016. Free online: www.rfc-editor.org/rfc/rfc7938. Unit pointers: checked against the publisher's or author's page. Prepares: the public artifact, the readiness check, the recorded defence.

[Assignment sheets](rfc7938.md) · [test forms](rfc7938.tests.md) · [answer key](rfc7938.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `ACC-801/rfc7938/u01` | [Leaf-spine fabrics, equal-cost paths and EBGP as the only routing protocol](rfc7938.md#u01) | Sections 3, 5, 6 and 7 (Data Center Topologies Overview; Routing Protocol Design; ECMP Considerations; Routing Convergence Properties) | 6 | Q9, week 5 |

### Congestion Control for Large-Scale RDMA Deployments

Yibo Zhu, Haggai Eran, Daniel Firestone, Chuanxiong Guo, Marina Lipshteyn, Yehonatan Liron, Jitendra Padhye, Shachar Raindel, Mohamad Haj Yahia and Ming Zhang. ACM SIGCOMM 2015, pages 523 to 536. Free online: www.microsoft.com/en-us/research/publication/congestion-control-for-large-scale-rdma-deployments. Unit pointers: from memory, to be confirmed on first use. Prepares: the public artifact, the readiness check, the recorded defence.

[Assignment sheets](dcqcn.md) · [test forms](dcqcn.tests.md) · [answer key](dcqcn.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `ACC-801/dcqcn/u01` | [RDMA over Ethernet: ECN marking, priority flow control and DCQCN](dcqcn.md#u01) | The sections that state why priority flow control alone is not enough, the DCQCN algorithm (congestion point, notification point, reaction point) and the buffer settings; read sections 5 and 6 of RFC 3168 first for the ECN field | 4 | Q9, week 8 |
| `ACC-801/dcqcn/u02` | [Reading and producing an evaluation: percentiles, tails and timelines](dcqcn.md#u02) | The evaluation sections (the microbenchmarks and the benchmark traffic), read for how medians and tail percentiles are reported and what is held fixed between runs | 4 | Q9, week 11 |
