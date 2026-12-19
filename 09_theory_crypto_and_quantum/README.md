<img src="../assets/sigils/accademia_linceorum.png" align="right" width="84" alt="Accademia Linceorum" />

# THY-801: Complexity Theory, Post-Quantum Cryptography, Game Theory & Quantum CS

| Priority | Credits | Target Hours | External Judge |
| :--- | :---: | :---: | :--- |
| `P3` (Season III+) | `8` | `160h` | Public LaTeX Proof Portfolio + Property-Tested Rust ZK/LWE Repo + Live Proof Defense |

---

## I. Scope, Mathematical Nuance & Cryptographic Rigor

1. **Formal Security Reductions Over Ad-Hoc Crypto:** Implementing a cryptographic primitive without understanding its exact security reduction and transcript-binding assumptions leads to real-world soundness breaks (such as "Frozen Heart" Fiat-Shamir forgeries where public statements are omitted from the hash).
2. **Complexity & Information-Theoretic Boundaries:** Establishes exact decidability and complexity separations (Cook-Levin, Savitch, `IP = PSPACE`, PCPs, lattice LWE hardness) alongside algorithmic mechanism design (Myerson's Lemma, VCG truthfulness, Myerson-Satterthwaite impossibility, and Price of Anarchy).
3. **Quantum Linear Algebra:** Treats quantum computing strictly as unitary operators on Hilbert spaces, deriving QFT, Grover optimality, and Shor period-finding without popular-science hand-waving.

---

## II. Five-Stage Curriculum Map

| Stage | Directory / Artifact | Purpose |
| :--- | :--- | :--- |
| **1. Readings** | [`01_readings/`](01_readings/) | Arora & Barak, Boneh & Shoup, Nisan/Roughgarden, Nielsen & Chuang, Tsinghua IIIS notes |
| **2. Lectures** | [`02_lectures/`](02_lectures/) | Clean proof sketches, reduction diagrams, and soundness/completeness derivations |
| **3. Recitations** | [`03_recitations/`](03_recitations/) | Timed proof drills and explicit attack-construction exercises |
| **4. Assignments** | [`04_assignments/THEORY_PSETS_AND_CRYPTO_POC.md`](04_assignments/THEORY_PSETS_AND_CRYPTO_POC.md) | 12 formal proof PSETs + Rust Schnorr/Fiat-Shamir ZK & toy Ring-LWE implementation |
| **5. Exams** | [`05_exams/THEORY_COMPREHENSIVE_EXAMS.md`](05_exams/THEORY_COMPREHENSIVE_EXAMS.md) | Two 120m closed-book comprehensive exams + 30m blank-board theorem defense |

---

## III. Tsinghua IIIS (Yao Class) Curriculum Spine

| Module | Tsinghua IIIS Source | Canonical Literature | Proof / Implementation Artifact |
| :--- | :--- | :--- | :--- |
| **1. Complexity Theory** | IIIS `30470134` (Prof. Ran Duan) · [Logic & Computation I](https://hep.tsinghua.edu.cn/~liwj/lecture01.pdf) · `80470214` | [Arora & Barak](https://theory.cs.princeton.edu/complexity/) · Sipser | Formal proofs: Cook-Levin, Savitch, `IP = PSPACE` (Sum-Check), PCP foundations |
| **2. Lattice & ZK Crypto** | [Prof. Yilei Chen Course Index](http://www.chenyilei.net/courses.html) (`40470024`) · [iiisthu](https://github.com/iiisthu) | [Boneh & Shoup](https://toc.cryptobook.us/) · Katz & Lindell | Rust Sigma protocol + Fiat-Shamir transform + toy Ring-LWE encryption |
| **3. Algorithmic Game Theory** | IIIS `30470154` / `80470223` · [Costly Computation Paper](https://conference.iiis.tsinghua.edu.cn/ICS2010/content/paper/Paper_11.pdf) | Nisan, Roughgarden, Tardos & Vazirani · Roughgarden | Myerson optimal auction, VCG proofs, Price of Anarchy, bidding-ring attacks |
| **4. Quantum CS** | IIIS `40470284` · `80470242` Quantum Complexity | Nielsen & Chuang · Watrous · Aaronson | Linear-algebra simulation of QFT, Grover, Shor period-finding, and Bell violation |

---

## IV. Graduation & External Verification

- **External Proof Requirement ([`ledger/external_proofs.json`](../ledger/external_proofs.json)):** Public repository containing 12 typeset proof PSETs + property-tested Rust ZK/LWE implementation + unedited 30-minute chalkboard proof defense.
- **Advanced Depth Extensions:** [`00_ADVANCED_CHALLENGES_AND_NUANCE_BANK.md`](../00_ADVANCED_CHALLENGES_AND_NUANCE_BANK.md#9-thy-801-complexity-cryptography-game-theory--quantum) (Frozen-Heart Fiat-Shamir Forgery Exploit & Patch + Vickrey Bidding-Ring Collusion).
