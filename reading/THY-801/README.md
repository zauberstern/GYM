# THY-801: Reading and Problem Sets

Generated from [`literature/THY-801.json`](../../literature/THY-801.json). Course page: [`09_theory_crypto_and_quantum/README.md`](../../09_theory_crypto_and_quantum/README.md). How a unit is worked: [`reading/README.md`](../README.md).

The reading prepares the closed-book theory of computation paper through Sipser, the picked-proof defence through the interactive proof chapter of Arora and Barak, and the problem sets and the Rust Schnorr and Ring-LWE implementation through Boneh and Shoup. Game theory and quantum texts are kept for consultation when a problem set needs them.

3 core source(s), 13 units, 70 of the course's 180 hours. A sitting is 15 points; 12 passes.

## Sources

| Source | Authors | Kind | Tier | Why it is listed | Reading guide |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [Introduction to the Theory of Computation](sipser.md) | Michael Sipser | book | Core | The text MIT 18.404J follows; its chapters are the syllabus of the exam paper the beacon picks. |  |
| [Computational Complexity: A Modern Approach](arora_barak.md) | Sanjeev Arora and Boaz Barak | book | Core | Its chapter on interactive proofs gives the sum-check protocol and IP = PSPACE, the proof most likely to be picked for the recorded defence and the subject of the first problem sets. |  |
| [A Graduate Course in Applied Cryptography](boneh_shoup.md) | Dan Boneh and Victor Shoup | book | Core | Gives the security games, the Schnorr protocol, the Fiat-Shamir transform and the lattice chapter that the cryptography problem sets and the Rust implementation are built on. |  |
| Introduction to Modern Cryptography | Jonathan Katz and Yehuda Lindell | book | Reference | Second opinion on definitions and reductions when a proof in Boneh and Shoup is hard to follow; third edition, CRC Press, 2020. |  |
| The Learning with Errors Problem | Oded Regev | paper | Reference | Short survey (2010) of learning with errors and Regev encryption; the fallback for the lattice unit and for the toy Ring-LWE build. |  |
| Course pages of Yilei Chen (Tsinghua IIIS course 40470024, lattices and cryptography) | Yilei Chen | course | Reference | Public lecture notes on lattices to consult for the learning with errors problem set; no mastery is claimed for them. |  |
| MIT 18.404J Theory of Computation, Fall 2020 (MIT OpenCourseWare) | Michael Sipser | course | Reference | Lectures that follow the core text, and the source of one of the exam papers in the defence bank. |  |
| MIT 6.045 Automata, Computability and Complexity, Spring 2007 | Course staff of MIT 6.045 | course | Reference | Source of two of the exam papers in the defence bank; its practice quizzes are used as practice papers for the readiness check. |  |
| Algorithmic Game Theory | Noam Nisan, Tim Roughgarden, Eva Tardos and Vijay Vazirani (editors) | book | Reference | Consulted for the mechanism design problem sets (Myerson, VCG); it does not serve the exam paper, so it has no units. Cambridge University Press, 2007. |  |
| Twenty Lectures on Algorithmic Game Theory | Tim Roughgarden | book | Reference | Shorter route to Myerson's lemma and the price of anarchy for the game theory problem sets. Cambridge University Press, 2016. |  |
| Quantum Computation and Quantum Information | Michael Nielsen and Isaac Chuang | book | Reference | Consulted for the quantum problem sets (Fourier transform, Grover, Shor); outside the exam paper, so no units. Cambridge University Press, 10th anniversary edition, 2010. |  |
| The Theory of Quantum Information | John Watrous | book | Reference | Rigorous linear-algebra treatment to check a derivation in the quantum problem sets. Cambridge University Press, 2018. |  |
| Quantum Computing since Democritus | Scott Aaronson | book | Reference | Background reading that links complexity classes to quantum computing; read for orientation only. Cambridge University Press, 2013. |  |
| Tsinghua IIIS courses 30470134, 80470214, 30470154, 80470223, 40470284 and 80470242 | Tsinghua University, Institute for Interdisciplinary Information Sciences | course | Not used | Named in the course table as the model syllabus, but the numbers lead to no public materials that could be worked through. |  |
| Logic and Computation I, lecture 1 (hep.tsinghua.edu.cn) | Tsinghua University | course | Not used | A single linked lecture file; Sipser covers the same ground in a form the exam paper follows. |  |
| The iiisthu organisation on GitHub | Tsinghua IIIS students and staff | course | Not used | A collection of repositories, not a text; nothing in it is needed for the pass bar. |  |
| Game Theory with Costly Computation | Joseph Halpern and Rafael Pass | paper | Not used | Research paper from Innovations in Computer Science 2010 linked in the game theory row; beyond what the problem sets or the exam need. |  |
| KAIST CS500 Design and Analysis of Algorithms | KAIST School of Computing | course | Not used | Named once as a source course in the assignment sheet; no materials from it are used. |  |

## Core sources, unit by unit

### Introduction to the Theory of Computation

Michael Sipser. Cengage Learning, 2013, third edition. To buy or borrow. Unit pointers: from memory, to be confirmed on first use. Prepares: the closed-book exam paper, the readiness check.

[Assignment sheets](sipser.md) · [test forms](sipser.tests.md) · [answer key](sipser.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `THY-801/sipser/u01` | [Finite automata, regular expressions and the pumping lemma](sipser.md#u01) | Chapter 1 (finite automata, nondeterminism, regular expressions, nonregular languages) | 6 | Q6, week 1 |
| `THY-801/sipser/u02` | [Context-free grammars, pushdown automata and the pumping lemma for context-free languages](sipser.md#u02) | Chapter 2 (context-free grammars, pushdown automata, non-context-free languages) | 6 | Q6, week 2 |
| `THY-801/sipser/u03` | [Turing machines, decidable languages and diagonalization](sipser.md#u03) | Chapter 3 (Turing machines and their variants) and Chapter 4 (decidable languages, undecidability of the acceptance problem) | 6 | Q6, week 3 |
| `THY-801/sipser/u04` | [Reducibility and undecidable problems](sipser.md#u04) | Chapter 5 (undecidable problems from language theory, mapping reducibility) and Section 6.1 (the recursion theorem), read lightly | 6 | Q6, week 4 |
| `THY-801/sipser/u05` | [Time complexity, NP and NP-completeness](sipser.md#u05) | Chapter 7 (measuring complexity, P, NP, NP-completeness, the Cook-Levin theorem, further NP-complete problems) | 7 | Q6, week 5 |
| `THY-801/sipser/u06` | [Space complexity: Savitch, PSPACE-completeness, L and NL](sipser.md#u06) | Chapter 8 (Savitch's theorem, PSPACE, PSPACE-completeness of TQBF, L and NL, NL-completeness, NL equals coNL) | 7 | Q6, week 6 |
| `THY-801/sipser/u07` | [Hierarchy theorems, relativization and probabilistic algorithms](sipser.md#u07) | Chapter 9, the sections on the hierarchy theorems and on relativization; Chapter 10, the section on probabilistic algorithms (BPP) | 5 | Q6, week 7 |

### Computational Complexity: A Modern Approach

Sanjeev Arora and Boaz Barak. Cambridge University Press, 2009, first edition (the authors' draft on the book's site has the same chapter 8). Free online: https://theory.cs.princeton.edu/complexity/. Unit pointers: from memory, to be confirmed on first use. Prepares: the recorded defence, the public artifact.

[Assignment sheets](arora_barak.md) · [test forms](arora_barak.tests.md) · [answer key](arora_barak.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `THY-801/arora_barak/u01` | [Interactive proofs: definitions, private coins and public coins](arora_barak.md#u01) | Chapter 8, the opening sections: interactive proofs with a deterministic verifier, the class IP, the protocol for graph nonisomorphism, public coins and AM, the set lower bound protocol | 4 | Q6, week 8 |
| `THY-801/arora_barak/u02` | [The sum-check protocol and IP = PSPACE](arora_barak.md#u02) | Chapter 8, the section proving IP = PSPACE: arithmetization, the sum-check protocol, and the protocol for TQBF | 5 | Q6, week 9 |

### A Graduate Course in Applied Cryptography

Dan Boneh and Victor Shoup. Version 0.6, January 2023. Free online: https://toc.cryptobook.us/. Unit pointers: checked against the publisher's or author's page. Prepares: the public artifact, the recorded defence.

[Assignment sheets](boneh_shoup.md) · [test forms](boneh_shoup.tests.md) · [answer key](boneh_shoup.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `THY-801/boneh_shoup/u01` | [Security games, advantage and the hybrid argument](boneh_shoup.md#u01) | Chapter 2 (semantic security and attack games), Chapter 3 (the sections on pseudo-random generators and on composing them with a hybrid argument), Chapter 5 (the definition of security against chosen plaintext attack) | 5 | Q6, week 9 |
| `THY-801/boneh_shoup/u02` | [Schnorr identification: completeness, special soundness and honest-verifier zero knowledge](boneh_shoup.md#u02) | Chapter 10 (the sections on cyclic groups and the discrete logarithm assumption) and Chapter 19 (the sections on Schnorr's identification protocol and the basic definitions of Sigma protocols) | 5 | Q6, week 10 |
| `THY-801/boneh_shoup/u03` | [From identification to signatures: the Fiat-Shamir transform](boneh_shoup.md#u03) | Chapter 19 (the section that turns Schnorr identification into Schnorr signatures) and Chapter 20 (the section on non-interactive proofs through the Fiat-Shamir transform) | 4 | Q6, week 11 |
| `THY-801/boneh_shoup/u04` | [Learning with errors, Regev encryption and Ring-LWE](boneh_shoup.md#u04) | Chapter 17 (post-quantum cryptography from lattices): learning with errors, public-key encryption from it, and the ring variant. If the chapter in the posted version does not yet cover these, read Regev's survey The Learning with Errors Problem (2010) for the same material | 4 | Q6, week 11 |
