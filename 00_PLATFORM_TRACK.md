# The Platform Track

Four courses on the layers that sit under every other system: the operating system, the scheduler, the network between workloads, the controls that keep tenants apart, and the parallel hardware beside the processor. They were added on 2026-12-30 from two goals the owner set: pass the three certifications most job postings filter on within the first quarter, and build depth that will still matter in twenty years.

Every number here comes from [`program.json`](program.json). Exam facts were checked against the issuers' own pages on 2026-12-30; prices and versions will drift and must be checked again before booking.

## The idea

A certificate gets an application past a filter. A demo that works proves little, because a model can produce one in minutes. So each course pairs its exams with one project that is **broken on purpose and measured**: failures are scripted, the system must keep its promises through them, and the raw output of every run is published with what went wrong on the first attempt.

## The four courses

| Code | Course | Quarters | Hours | Exams | Project |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `PLT-501` | [Infrastructure as Code & Kubernetes](13_platform_engineering/README.md) | 1, 2 | 240 | Terraform Associate (004), CKA | [A platform that survives five game days](13_platform_engineering/PROJECT.md) |
| `LNX-601` | [Linux Systems & the Hardware Boundary](14_linux_systems/README.md) | 4, 5 | 180 | LFCS | [A tuned host and a low-jitter data plane](14_linux_systems/PROJECT.md) |
| `SEC-701` | [Cluster Security & Networking](15_cluster_security_and_networking/README.md) | 5, 6 | 270 | CKNE, CKS | [A cluster for tenants who do not trust each other](15_cluster_security_and_networking/PROJECT.md) |
| `ACC-801` | [Parallel Computing & Accelerators](16_accelerated_computing/README.md) | 8, 9 | 180 | None (stretch: NVIDIA AI Networking) | [One kernel, one fabric, one serving benchmark](16_accelerated_computing/PROJECT.md) |

Together with `CLD-502` (SAA-C03 and SAP-C02) that is eight outside exams and four public projects.

## The first twelve weeks

The three certifications that clear most recruiter screens are sat in quarter 1, in this order.

| Week | Exam | Course | Format | Pass mark | Price | Free retake |
| :-: | :--- | :--- | :--- | :--- | :--- | :-: |
| 3 | AWS Solutions Architect Associate (SAA-C03) | `CLD-502` | 65 questions, 130 minutes, test centre | 720 of 1,000 | USD 150 | No |
| 5 | HashiCorp Terraform Associate (004) | `PLT-501` | Multiple choice, 60 minutes, remote proctor, Terraform 1.12 | Not published | USD 70.50 | No |
| 11 | Certified Kubernetes Administrator (CKA) | `PLT-501` | Hands-on terminal, 2 hours, remote proctor | 66% | USD 445 | One |

- **Why this order.** Passing SAA-C03 gives a voucher for half off the next AWS exam, which pays for part of SAP-C02. The platform is written in Terraform, so that exam comes once the first modules exist. CKA comes last, after the cluster has been built and broken at least twice.
- **Readiness.** SAA-C03 and Terraform have no free retake: sit each only after two timed practice exams at 80% or higher. CKA includes two simulator sessions; both must reach 80%.
- **SAA-C03 at a test centre.** AWS offers both; the test centre keeps `CLD-502` in tier A1.
- **The project runs alongside.** Every week of quarter 1 builds one layer of the platform, so exam preparation and the project are the same hours. Game days 4 and 5, the write-ups and the recorded defence finish in quarter 2 at 4 hours a week.

## The later exams

| Quarter | Exam | Course | Format | Pass mark | Price | Notes |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 4 | LFCS | `LNX-601` | Hands-on terminal, 2 hours | 67% | USD 445 | One free retake. Only man pages are allowed |
| 5 | CKNE | `SEC-701` | Hands-on, 2 hours | 67% | USD 445 | Available since 2026-11-10. No prerequisite |
| 6 | CKS | `SEC-701` | Hands-on terminal, 2 hours | 67% | USD 445 | Requires CKA. A CKA and CKS bundle is USD 825 |

- **All four Linux Foundation exams are valid for two years.** CKA is sat in quarter 1 and CKS in quarter 6, about fifteen months apart. The Linux Foundation extends a CKA to match a later CKS, so the gap is safe if CKS is not delayed past quarter 8.
- **List prices for all six track exams plus SAA-C03 come to about USD 2,000,** or about USD 1,935 with the CKA and CKS bundle. The Linux Foundation runs frequent sales; the sale prices in the original plan were not verified and are not relied on here.
- **A CKIE exam** (Kubernetes inference) was announced for 2027 with no details. It is not part of any pass bar. If it exists by quarter 8 it becomes a second stretch goal for `ACC-801`.

## What lasts

The exams expire in two or three years. These five subjects do not, and each has a home in the program.

| Subject | What it covers | Where it is studied | Where it is proved |
| :--- | :--- | :--- | :--- |
| The operating system and the hardware boundary | Virtual memory, caches, NUMA, scheduling, interrupts, storage I/O, eBPF | `SIL-701` (how a kernel is built), `LNX-601` (how one is run and measured) | The host benchmark; the operating systems exam paper |
| Networking and wire protocols | Ethernet, TCP/IP, BGP, DNS, TLS, congestion control, packet-level debugging | `SEC-701`, `ACC-801`; `SIL-701` builds a TCP stack in its CS144 labs | The packet walks, the attack log, the fabric faults |
| Systems programming | One compiled language (Rust), memory layout, concurrency, profiling | `DBS-701`, `SIL-701`, and the operator and data-plane code in `PLT-501` and `LNX-601` | The storage engine; the operator; the ingestion service |
| Distributed systems and storage | Consensus, replication, isolation, log-structured and tree storage, backpressure, idempotency, simulation testing | `SYS-601`, `DBS-701` | The Maelstrom and Elle checkers; the five game days |
| Parallel computing and accelerators | The GPU execution model, memory-bandwidth and compute limits, collective communication, kernels | `ACC-801` | The roofline chart; the serving benchmark |

## How the track joins the rest of the program

| Link | What is shared | What is not |
| :--- | :--- | :--- |
| `CLD-502` and `PLT-501` | One AWS account, one Terraform style. The platform's network, IAM and storage layer is the SAA-C03 syllabus applied | Each has its own exams |
| `SYS-601` and `PLT-501` | The platform may host the 90-day public service | Game days and failure labs are separate deliverables; nothing is counted twice |
| `DBS-701` and `PLT-501` | The storage engine may replace PostgreSQL as the platform's stateful service once it passes its crash-recovery tests | The engine is assessed in `DBS-701` only |
| `LNX-601` and `SEC-701` | The tuned host image is the base of the security cluster | |
| `SIL-701` and `LNX-601` | Theory in one, measurement in the other | |
| `THY-801` and `SEC-701` | The cryptography behind certificates and signatures | |
| `MTH-501` and `ACC-801` | The arithmetic in the cost models | |

The comprehensive defences in quarters 4 and 8 draw on platform courses like any other passed course.

## How results are counted

- **Tier A1R.** The HashiCorp and Linux Foundation exams are proctored remotely: a person watches by webcam and screen share after an ID is shown to the camera. That is weaker than a test centre, so `PLT-501`, `LNX-601` and `SEC-701` each also need their project and one recorded defence. `ACC-801` has no exam and is tier B.
- **The recorded defence.** The public beacon picks one game day, fault or attack from the list in [`00_ADVANCED_PROBLEMS.md`](00_ADVANCED_PROBLEMS.md), and it is run live in one take against the pass mark in [`00_VERIFICATION.md`](00_VERIFICATION.md).
- **Verification by a stranger.** AWS and HashiCorp issue Credly badges with a public page. The Linux Foundation has a [verification tool](https://training.linuxfoundation.org/certification/verify-certifications) that takes a certificate ID and a last name; the ID is recorded beside the result.
- **Every exam is registered before it is sat** and closed whether it was passed or failed, like every other exam in the program.

## Costs

| Item | Estimate | Basis |
| :--- | :--- | :--- |
| Exam fees, track plus SAA-C03 | About USD 2,000 at list price | Issuer pages, 2026-12-30 |
| AWS for the `PLT-501` platform | USD 25 to 60 | The original plan's target, not yet measured. The cluster runs only while in use, and `make down` removes everything billable |
| Rented GPU nodes for `ACC-801` | Not estimated | Prices change monthly. Set a limit before the sprint and publish the amount spent |
| `LNX-601`, `SEC-701` and the fabric lab | None | Virtual machines on one computer |

## What was not verified

- Sale prices for Linux Foundation exams, and whether a sale will fall when each exam is due.
- Whether CKS requires the CKA to be unexpired on the day. The issuer says only that the candidate must hold it.
- The AWS spending target for the platform.
- Whether the rented machines for `ACC-801` will expose the network features (RDMA, congestion marking, flow control) the plan hopes to measure. If they do not, that part is practised in simulation and the report says so.
- The answer keys of the reading problems written for these four courses were checked by the tool for form, and by hand only in a sample.
