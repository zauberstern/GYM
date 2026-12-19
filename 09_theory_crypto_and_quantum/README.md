<img src="../assets/sigils/collegium_yao_foundry.svg" align="right" width="68" alt="Collegium Yao" />

# 🔐 Track 9 (`THY-801` — P3 Yao Class Frontier): Complexity, Lattice Cryptography, Game Theory & Quantum CS

> **Philosophical Grounding (*Gödel, Turing & Epistemic Separation*):** Computability and complexity theory draw the hard metaphysical boundary of what any physical universe can know. Zero-Knowledge Proofs (ZK-SNARKs) achieve an epistemological miracle: **decoupling Truth from Knowledge** — proving a statement holds with cryptographic certainty while leaking zero bits of the witness.
> **Priority Lock:** `P3 — Season III+ / Grand Yao Fellowship`.

---

## Tsinghua IIIS (Yao Class) Curriculum & Open-Access Spine

| Module | Tsinghua IIIS Source | Canonical Literature | Capstone / Proof Artifact |
| :--- | :--- | :--- | :--- |
| **1. Theory of Computation & Complexity** | IIIS `30470134` (Prof. Ran Duan) · [Logic & Computation I Notes](https://hep.tsinghua.edu.cn/~liwj/lecture01.pdf) · `80470214` Advanced TCS | [Arora & Barak, *Computational Complexity*](https://theory.cs.princeton.edu/complexity/) · Sipser | Closed-book proofs: Diagonalization, Cook-Levin, Savitch, Toda, PCP intuition, Randomized complexity (`BPP`, `RP`, `IP = PSPACE`) |
| **2. Foundations & Lattice Cryptography** | [Prof. Yilei Chen's IIIS Course Index](http://www.chenyilei.net/courses.html) (`40470024`) · [iiisthu](https://github.com/iiisthu) (`libsnark`, `jsnark`, `SGXPy`) | [Boneh & Shoup, *Applied Cryptography*](https://toc.cryptobook.us/) · Katz & Lindell | Implement a Sigma Protocol + Fiat-Shamir transform + toy LWE (Learning With Errors) lattice encryption scheme in Rust |
| **3. Algorithmic Game Theory** | IIIS `30470154` / `80470223` · [Game Theory w/ Costly Computation](https://conference.iiis.tsinghua.edu.cn/ICS2010/content/paper/Paper_11.pdf) | Nisan, Roughgarden, Tardos & Vazirani · Roughgarden *20 Lectures* | Mechanism design proofs (Myerson's Lemma, VCG auctions, Price of Anarchy, Nash vs. PPAD) |
| **4. Quantum Computer Science** | IIIS `40470284` (Compulsory Yao Core) · `80470242` Quantum Complexity | Nielsen & Chuang · Watrous · Aaronson *Quantum Computing Since Democritus* | Simulate Grover, Shor period-finding & Bell inequality violation from scratch in linear algebra |

## Go / No-Go Gate (*The Zero-Knowledge Order — Arcanum Cryptographiae*)
Pass a 2-hour closed-book Yao-Class Theory & Crypto comprehensive exam **AND** ship a working Rust ZK/LWE proof-of-concept with formal soundness/zero-knowledge reduction notes in `02_lectures/`.
