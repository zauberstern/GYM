# THY-801: Theory of Computation & Cryptography

| Group | Units | Planned hours | Result decided by | Evidence tier |
| :--- | :---: | :---: | :--- | :--- |
| Advanced elective | `6` | `180h` | Public proof portfolio, a tested implementation and a recorded closed-book exam | B (public artifact with a recorded defence) |

---

## I. Scope, Mathematical Nuance & Cryptographic Rigor

1. **Formal Security Reductions Over Ad-Hoc Crypto:** Implementing a cryptographic primitive without understanding its exact security reduction and transcript-binding assumptions leads to real-world soundness breaks (such as "Frozen Heart" Fiat-Shamir forgeries where public statements are omitted from the hash).
2. **Complexity & Information-Theoretic Boundaries:** Establishes exact decidability and complexity separations (Cook-Levin, Savitch, `IP = PSPACE`, PCPs, lattice LWE hardness) alongside algorithmic mechanism design (Myerson's Lemma, VCG truthfulness, Myerson-Satterthwaite impossibility, and Price of Anarchy).
3. **Quantum Linear Algebra:** Treats quantum computing strictly as unitary operators on Hilbert spaces, deriving QFT, Grover optimality, and Shor period-finding without popular-science hand-waving.

---

## II. Course materials

| Stage | Directory / Artifact | Purpose |
| :--- | :--- | :--- |
| **1. Readings** | [`01_readings/`](01_readings/) | Arora & Barak, Boneh & Shoup, Nisan/Roughgarden, Nielsen & Chuang, Tsinghua IIIS notes |
| **2. Lectures** | [`02_lectures/`](02_lectures/) | Clean proof sketches, reduction diagrams, and soundness/completeness derivations |
| **3. Recitations** | [`03_recitations/`](03_recitations/) | Timed proof drills and explicit attack-construction exercises |
| **4. Assignments** | [`04_assignments/THEORY_PSETS_AND_CRYPTO_POC.md`](04_assignments/THEORY_PSETS_AND_CRYPTO_POC.md) | 12 formal proof PSETs + Rust Schnorr/Fiat-Shamir ZK & toy Ring-LWE implementation |
| **5. Exams** | [`05_exams/THEORY_COMPREHENSIVE_EXAMS.md`](05_exams/THEORY_COMPREHENSIVE_EXAMS.md) | Two 120m closed-book comprehensive exams + 30m blank-board theorem defense |

---

## III. Core Theory & Cryptography Spine

| Module | Tsinghua IIIS Source | Canonical Literature | Proof / Implementation Artifact |
| :--- | :--- | :--- | :--- |
| **1. Complexity Theory** | IIIS `30470134` (Prof. Ran Duan) · [Logic & Computation I](https://hep.tsinghua.edu.cn/~liwj/lecture01.pdf) · `80470214` | [Arora & Barak](https://theory.cs.princeton.edu/complexity/) · Sipser | Formal proofs: Cook-Levin, Savitch, `IP = PSPACE` (Sum-Check), PCP foundations |
| **2. Lattice & ZK Crypto** | [Prof. Yilei Chen Course Index](http://www.chenyilei.net/courses.html) (`40470024`) · [iiisthu](https://github.com/iiisthu) | [Boneh & Shoup](https://toc.cryptobook.us/) · Katz & Lindell | Rust Sigma protocol + Fiat-Shamir transform + toy Ring-LWE encryption |
| **3. Algorithmic Game Theory** | IIIS `30470154` / `80470223` · [Costly Computation Paper](https://conference.iiis.tsinghua.edu.cn/ICS2010/content/paper/Paper_11.pdf) | Nisan, Roughgarden, Tardos & Vazirani · Roughgarden | Myerson optimal auction, VCG proofs, Price of Anarchy, bidding-ring attacks |
| **4. Quantum CS** | IIIS `40470284` · `80470242` Quantum Complexity | Nielsen & Chuang · Watrous · Aaronson | Linear-algebra simulation of QFT, Grover, Shor period-finding, and Bell violation |

---

## IV. Completion and outside assessment

- **Pass bar:** 12 typeset problem sets published with solutions and a property-tested Rust implementation of a Schnorr proof and a Ring-LWE scheme, plus one past exam from a public theory of computation course, picked by the public beacon from the registered list, sat closed-book in one recorded take and marked at 70% or higher against the published solutions.
- **Stretch:** One proof formalised in Lean.
- **Readiness check before the outside assessment:** 8 of the 12 problem sets finished and one practice paper at 70% or higher.
- **Recorded defences needed:** 1 on beacon-picked course material, 1 closed-book exam paper. Each is registered before it starts and published whether it passes or fails.
- **Pass mark for a defence:** The picked proof is written closed-book and contains every key step listed in the published solution.
- **Pass mark for the exam paper:** 70% or higher against the published solutions. The marked script is published with the recording so anyone can re-mark it. The papers the beacon picks from are listed in [`ledger/defence_bank.json`](../ledger/defence_bank.json).
- **Reading units and tests:** [`reading/THY-801/`](../reading/THY-801/README.md). Each core source is split into units with a closed-book test; `make reading` shows which are open.
- **Where the result is recorded:** [`ledger/external_proofs.json`](../ledger/external_proofs.json), with a link anyone can open. Units count as earned only once that link exists. See [`00_REQUIREMENTS.md`](../00_REQUIREMENTS.md).
- **Harder problems:** [`00_ADVANCED_PROBLEMS.md`](../00_ADVANCED_PROBLEMS.md#thy-801).
