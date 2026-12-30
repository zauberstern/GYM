# ACC-801: Parallel Computing & Accelerators

| Group | Units | Planned hours | Result decided by | Evidence tier |
| :--- | :---: | :---: | :--- | :--- |
| Platform track | `6` | `180h` | Public repository with profiles, a fabric lab and a serving benchmark, and a recorded defence | B (public artifact and recorded defence) |

---

## I. Scope

1. **Why this course exists.** The other platform courses stop at the processor. This one covers what sits beside it: many simple cores running the same instruction, limited by memory bandwidth more often than by arithmetic, and joined across machines by a network whose losses and pauses decide how fast a job runs.
2. **No outside exam.** There is no vendor-neutral hands-on exam for this material, so the result rests on a public repository and a recorded defence (tier B). The NVIDIA AI Networking professional certification is the stretch goal.
3. **Measured against a limit, not against itself.** A kernel that is twice as fast as a slow baseline says little. The project places the kernel on a roofline chart and states what share of the hardware's limit it reaches.
4. **Most of it is free.** The data-centre fabric is simulated with Containerlab and FRRouting on one computer. Only the two-node serving benchmark needs rented machines, in one short sprint with a spending limit set beforehand.

---

## II. Course materials

| Stage | Material | Purpose |
| :--- | :--- | :--- |
| **1. Readings** | *Programming Massively Parallel Processors* (Hwu, Kirk and El Hajj); the roofline paper (Williams, Waterman and Patterson, 2009); *BGP in the Data Center* (Dinesh Dutt); RFC 7938 and RFC 3168; the vendor documentation for whichever kernel language is used | Models first, tools second. Tool documentation is read at the time of use because it changes |
| **2. Lecture notes** | One page per model: the roofline, Amdahl's and Gustafson's laws, the cost of a ring and a tree all-reduce, equal-cost paths in a leaf-spine fabric | Each with one worked number |
| **3. Sections** | Timed fault drills in the simulated fabric: a script injects one fault, the clock runs until it is named with evidence | Speed for the recorded defence |
| **4. Assignments** | The kernel, the fabric lab and the serving benchmark in [`PROJECT.md`](PROJECT.md) | The public artifact |
| **5. Exams** | None | The defence is the assessment |

---

## III. Topic progression

| Weeks | Strand | Work |
| :-: | :--- | :--- |
| **1-4** | Execution model | How a GPU runs a kernel, its memory hierarchy, arithmetic intensity, the roofline for the rented machine type |
| **5-8** | The kernel | A reference implementation, the custom kernel, the test on random inputs, the profile and the roofline chart |
| **9-12** | The fabric | A leaf-spine topology in simulation with BGP, then six scripted faults, each run from one command |
| **13-16** | Collectives and serving | All-reduce cost models checked against a measured run; the serving stack prepared and tested on one machine |
| **17-20** | The sprint | Two rented multi-GPU nodes for a few days: baseline network tests, the serving benchmark with telemetry, one induced bottleneck and its recovery |
| **21-24** | Write-up and assessment | The postmortem, the published figures with their raw telemetry, the recorded defence |

**Prerequisites.** `LNX-601` for NUMA and measurement, `SEC-701` for BGP and packet-level debugging, `MTH-501` for the arithmetic in the cost models.

**A caution on sources.** This field moves quickly and the tools named in the project will change. The course is built on the models, which do not. Check current vendor documentation before each lab; treat anything written from memory, including by an AI model, as unverified until a measurement confirms it.

---

## IV. Completion and outside assessment

- **Pass bar:** Public repository with one custom GPU kernel that matches a reference implementation on random inputs and is profiled against a baseline, with a roofline chart stating the share of peak memory bandwidth or arithmetic throughput reached; a simulated leaf-spine fabric lab whose six scripted faults each run from one command; a serving benchmark on two rented multi-GPU nodes with published telemetry for time to first token, inter-token latency and saturation; and a postmortem of one induced bottleneck with its recovery curve; plus one recorded defence in which the public beacon picks a fabric fault that is diagnosed live in the simulated lab and a published figure that is explained from its raw telemetry.
- **Stretch:** NVIDIA AI Networking professional certification passed.
- **Readiness check before the outside assessment:** The kernel passes its reference test on 1,000 random inputs, and all six fabric faults are diagnosed once from a cold start inside 30 minutes each.
- **Recorded defences needed:** 1 general defence: a fabric fault diagnosed live and a published figure rebuilt from its raw telemetry. It is registered before it starts and published whether it passes or fails.
- **Pass mark for the defence:** The picked fabric fault is named with its evidence inside the time limit and the fabric passes its check after the fix, and the picked figure is rebuilt from the raw telemetry to within 5% of the published value. The list the beacon picks from is in [`00_ADVANCED_PROBLEMS.md`](../00_ADVANCED_PROBLEMS.md#acc-801).
- **The project:** [`PROJECT.md`](PROJECT.md) states what is built, what is measured and what must be published. The code lives in its own public repository, never inside this one.
- **Reading units and tests:** [`reading/ACC-801/`](../reading/ACC-801/README.md). Each core source is split into units with a closed-book test; `make reading` shows which are open.
- **Where the result is recorded:** [`ledger/external_proofs.json`](../ledger/external_proofs.json), with a link anyone can open. Units count as earned only once that link exists. See [`00_REQUIREMENTS.md`](../00_REQUIREMENTS.md).
- **How the track fits together:** [`00_PLATFORM_TRACK.md`](../00_PLATFORM_TRACK.md).
