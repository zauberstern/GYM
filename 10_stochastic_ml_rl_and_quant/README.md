# QNT-801: Probability, Machine Learning & Quantitative Methods

| Group | Units | Planned hours | Result decided by | Evidence tier |
| :--- | :---: | :---: | :--- | :--- |
| Advanced elective | `6` | `180h` | Reproducible replication repository and a public leaderboard | B (public artifact with a recorded defence) |

---

## I. Scope, Mathematical Nuance & Empirical Honesty

1. **Statistical Rigor Over Backtest Curve-Fitting:** Financial ML and deep RL are plagued by silent data leakage, multiple-testing selection bias, and non-stationary distribution shift. Every quantitative experiment enforces Combinatorially Purged Cross-Validation (CPCV) with embargo windows and López de Prado's Deflated Sharpe Ratio.
2. **Unified Stochastic Analysis:** Connects Itô calculus and Girsanov's change of measure (derivative pricing and risk-neutral valuation) directly to score-based diffusion / Rectified Flow SDEs and Lyapunov drift-plus-penalty queueing stability.
3. **Reproducible Frontier Engineering:** Every paper replication ships with locked random seeds, wall-clock/sample-efficiency curves, and honest ablation tables showing where methods degrade.

---

## II. Course materials

| Stage | Directory / Artifact | Purpose |
| :--- | :--- | :--- |
| **1. Readings** | [`01_readings/`](01_readings/) | Tsinghua IIIS ATCS / SNO / Embodied AI primary papers, Vershynin, Hazan, Neely, López de Prado |
| **2. Lectures** | [`02_lectures/`](02_lectures/) | Closed-book derivations of Itô's Lemma, Girsanov, Rademacher/PAC-Bayes, and Lyapunov drift |
| **3. Recitations** | [`03_recitations/`](03_recitations/) | Timed SDE, convex-duality, and regret-bound proof drills |
| **4. Assignments** | [`04_assignments/STOCHASTIC_ML_AND_QUANT_LABS.md`](04_assignments/STOCHASTIC_ML_AND_QUANT_LABS.md) | 10 mathematical proofs and reproducible PyTorch/Python implementations |
| **5. Exams** | [`05_exams/QUANT_AND_ML_EXAMS.md`](05_exams/QUANT_AND_ML_EXAMS.md) | 120m Stochastic/Opt comp + 90m Quant Data-Leakage Forensics Exam + 45m ablation defense |

---

## III. Stochastic, ML & Deep RL Seminar Spine

| Module | Tsinghua IIIS Public Source | Canonical Texts & Primary Papers | Verifiable Implementation |
| :--- | :--- | :--- | :--- |
| **1. Statistical Learning & PGMs** | [ZizouHe/Machine-Learning](https://github.com/ZizouHe/Machine-Learning) (Prof. Liwei Wang) · DCST Grad ML | Shalev-Shwartz & Ben-David · Vershynin · van Handel | Rademacher/VC & nonvacuous PAC-Bayes bound computation |
| **2. Online Learning & Bandits** | [ATCS 2018](https://people.iiis.tsinghua.edu.cn/~jianli/courses/ATCS2018spring/ATCS-2018s.htm) · [ATCS 2022](https://people.iiis.tsinghua.edu.cn/~jianli/courses/ATCS2022spring/ATCS-2022s.htm) (Prof. Jian Li) | Hazan · Cesa-Bianchi & Lugosi · López de Prado *AFML* | Katyusha SVRG, UCB/Contextual Bandits, Multicalibration regret plots |
| **3. Stochastic Calculus & Diffusion** | [ATCS 2023](https://people.iiis.tsinghua.edu.cn/~jianli/courses/ATCS2023spring/ATCS-2023s.htm) (Prof. Jian Li) · `80470273` Quant Opt | Hull · Itô/Girsanov notes · DDPM, SMLD, *Rectified Flow* | From-scratch Rectified Flow / Score Diffusion + Heston Monte Carlo pricer |
| **4. Stochastic Network Opt** | [SNO (`80470084`)](http://people.iiis.tsinghua.edu.cn/~huang/sno.html) (Prof. Longbo Huang) | M. J. Neely (2010) · Bertsekas & Gallager | Lyapunov `[O(1/V), O(V)]` proof + Max-Weight backpressure simulation |
| **5. Deep Reinforcement Learning** | IIIS `80470253` (Prof. Huazhe Xu) · [CoAI RL Slides](https://coai.cs.tsinghua.edu.cn/hml/media/files/RL-part1.pdf) · [UC Berkeley CS 285](https://rail.eecs.berkeley.edu/deeprlcourse/) | IIIS Papers: *DrM* (ICLR '24), *ACE* (ICML '24), *Uni-O4* (ICLR '24), *MENTOR* (ICML '25) | Reproducible *DrM* / Offline-to-Online RL plasticity recovery benchmark |

---

**A public leaderboard.** One closed competition on a public leaderboard platform, entered from an account registered in the commitment register beforehand and finished in the top 20%. The ranking is set by the platform's hidden test set. It is bound to an account, so the course still needs its recorded defence.

**Prerequisite.** `MTH-501` comes first; this course assumes its probability and linear algebra.

---

## IV. Completion and outside assessment

- **Pass bar:** Public repository that reproduces a published result from fixed seeds with one command, with an ablation table and a data-leakage check, plus one closed competition on a public leaderboard platform finished in the top 20% from an account registered beforehand.
- **Stretch:** A second replication in a different area.
- **Readiness check before the outside assessment:** 10 worked derivations.
- **Recorded defences needed:** 1 on beacon-picked course material. Each is registered before it starts and published whether it passes or fails.
- **Pass mark for a defence:** The one-command run finishes on camera and its numbers match the registered ones within the stated tolerance.
- **Reading units and tests:** [`reading/QNT-801/`](../reading/QNT-801/README.md). Each core source is split into units with a closed-book test; `make reading` shows which are open.
- **Where the result is recorded:** [`ledger/external_proofs.json`](../ledger/external_proofs.json), with a link anyone can open. Units count as earned only once that link exists. See [`00_REQUIREMENTS.md`](../00_REQUIREMENTS.md).
- **Harder problems:** [`00_ADVANCED_PROBLEMS.md`](../00_ADVANCED_PROBLEMS.md#qnt-801).
