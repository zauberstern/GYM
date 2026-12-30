# RES-901: Independent Research Project

| Group | Units | Planned hours | Result decided by | Evidence tier |
| :--- | :---: | :---: | :--- | :--- |
| Advanced elective | `8` | `240h` | Public preprint, reproducible artifact and a recorded defence | B (public artifact with a recorded defence) |

---

## I. Scope, Methodological Nuance & Falsifiability

1. **From Consumer to Producer of Knowledge:** Coursework validates mastery of known results; research validates the ability to formulate an unsolved problem, prove or measure a novel contribution, and withstand adversarial peer scrutiny.
2. **Reproducibility & Negative-Result Honesty:** Top systems and ML venues reject cherry-picked benchmarks. Every artifact ships with a one-command Docker/Nix harness regenerating all figures from raw data alongside an explicit Threats-to-Validity section documenting exact workload regimes where baselines win.
3. **Four Independent Verification Gates:** Structured around four non-coursework doctoral milestones: Admission Comprehensive, Oral Qualification, Cold-Machine Artifact Pre-Defense, and a recorded public defence.

---

## II. Course materials

| Stage | Directory / Artifact | Purpose |
| :--- | :--- | :--- |
| **1. Readings** | [`01_readings/`](01_readings/) | 25+ primary SOSP / OSDI / VLDB / SIGMOD / STOC / NeurIPS papers |
| **2. Lectures** | [`02_lectures/`](02_lectures/) | Literature gap matrices, experimental design, and statistical power checklists |
| **3. Recitations** | [`03_recitations/`](03_recitations/) | Paper-refereeing drills (writing crisp Reject/Accept reviews for published papers) |
| **4. Assignments** | [`04_assignments/RESEARCH_DELIVERABLES.md`](04_assignments/RESEARCH_DELIVERABLES.md) | Gap matrix, 10-page proposal, AE-ready reproducible artifact, and camera-ready preprint |
| **5. Exams** | [`05_exams/RESEARCH_REVIEW_GATES.md`](05_exams/RESEARCH_REVIEW_GATES.md) | The four review gates: readiness exam, proposal, artifact audit and recorded defence |

---

## III. Review gates

| Gate | What happens | Who decides |
| :---: | :--- | :--- |
| **1. Readiness** | Closed-book 2-hour written exam across `DBS-701`, `SYS-601`, `ALG-601` and probability, taken from published university papers, scored against the published solutions | Self-scored against a key (tier C). It gates entry to the project and is not a result |
| **2. Proposal** | 10-page research proposal with a literature gap table and a planned experiment | Self-review against a published checklist, after a critique by an AI model; both are kept in the repository |
| **3. Artifact** | Every headline figure is reproduced on a clean machine from one command, within 5% | Anyone: the repository is public (tier B) |
| **4. Defence** | A recorded 90-minute defence: the public beacon picks a figure to reproduce live and the claims to defend, with an AI model asking the questions | Anyone: the recording is public and timestamped (tier B) |

Practice reviews from an AI model are useful for finding holes before submission. They are practice. Submitting the paper to a peer-reviewed venue is a stretch goal and is not needed to pass.

---

## IV. Completion and outside assessment

- **Pass bar:** A paper published as a public preprint with an artifact that reproduces every figure from one command, plus a recorded 90-minute defence in which the public beacon picks a figure to reproduce live and the claims to defend.
- **Stretch:** Paper submitted to a peer-reviewed workshop or conference.
- **Readiness check before the outside assessment:** 10-page proposal, self-reviewed against a published checklist after a critique by an AI model.
- **Recorded defences needed:** 1 on beacon-picked course material. Each is registered before it starts and published whether it passes or fails.
- **Pass mark for a defence:** The picked figure is regenerated live and matches the published one, and each picked claim is answered with its supporting result on screen.
- **Reading units and tests:** [`reading/RES-901/`](../reading/RES-901/README.md). Each core source is split into units with a closed-book test; `make reading` shows which are open.
- **Where the result is recorded:** [`ledger/external_proofs.json`](../ledger/external_proofs.json), with a link anyone can open. Units count as earned only once that link exists. See [`00_REQUIREMENTS.md`](../00_REQUIREMENTS.md).
- **Harder problems:** [`00_ADVANCED_PROBLEMS.md`](../00_ADVANCED_PROBLEMS.md#res-901).
