<img src="../assets/sigils/collegium_yao_foundry.svg" align="right" width="68" alt="Collegium Yao" />

# 🌊 Track 10 (`QNT-801` — P3 Yao Class Frontier): Stochastic Calculus, Diffusion, ML Theory, Deep RL & Quant

> **Philosophical Grounding (*Boltzmann, Shannon & The Reversal of Entropy*):** Score-based diffusion models literally run the Second Law of Thermodynamics in reverse via stochastic differential equations. Itô calculus and Girsanov's change-of-measure tame Knightian market uncertainty; Lyapunov drift proves stability inside chaotic stochastic queues.
> **Priority Lock:** `P3 — Season III+ / Grand Yao Fellowship`. Pairs directly with `excel-portfolio/` (`FIN-501`).

---

## Tsinghua IIIS Graduate Seminar & Open-Access Spine

| Module | Tsinghua IIIS Public Course | Canonical Textbooks & Primary Papers | Capstone / Implementation |
| :--- | :--- | :--- | :--- |
| **1. Statistical Learning Theory & PGMs** | [ZizouHe/Machine-Learning](https://github.com/ZizouHe/Machine-Learning) (Prof. Liwei Wang) · DCST Grad ML (Profs. Jie Tang & Jun Zhu) | Shalev-Shwartz & Ben-David · Vershynin *High-Dimensional Probability* · van Handel | Derive Rademacher/VC bounds & PAC-Bayes nonvacuous generalization proofs; implement variational inference / factor graph |
| **2. Stochastic Optimization & Bandits** | [ATCS 2018 Spring](https://people.iiis.tsinghua.edu.cn/~jianli/courses/ATCS2018spring/ATCS-2018s.htm) · [ATCS 2022 Spring](https://people.iiis.tsinghua.edu.cn/~jianli/courses/ATCS2022spring/ATCS-2022s.htm) (Prof. Jian Li) | Hazan *Online Convex Opt* · Cesa-Bianchi & Lugosi · Boyd & Vandenberghe · López de Prado *AFML* | Implement Katyusha SVRG, UCB/Contextual Bandits, and Multicalibration with empirical regret plots |
| **3. Stochastic Calculus, Diffusion & Quant** | [ATCS 2023 Spring](https://people.iiis.tsinghua.edu.cn/~jianli/courses/ATCS2023spring/ATCS-2023s.htm) (Prof. Jian Li) · `80470273` FinTech Quant Opt | Hull *Options, Futures* · Itô Integral, Itô's Lemma, Girsanov · DDPM, SMLD, *Rectified Flow* | Implement Rectified Flow / Score-Based Diffusion from scratch + Black-Scholes/Heston SDE Monte Carlo pricer |
| **4. Stochastic Network Optimization** | [Stochastic Network Opt (`80470084`)](http://people.iiis.tsinghua.edu.cn/~huang/sno.html) (Prof. Longbo Huang) | M. J. Neely (2010) · Bertsekas & Gallager | Prove Lyapunov drift-plus-penalty bounds & simulate Max-Weight backpressure scheduler |
| **5. Deep Reinforcement Learning** | IIIS `80470253` (Prof. Huazhe Xu) · [CoAI RL Slides](https://coai.cs.tsinghua.edu.cn/hml/media/files/RL-part1.pdf) · [UC Berkeley CS 285](https://rail.eecs.berkeley.edu/deeprlcourse/) | IIIS Frontier Papers: *DrM* (ICLR '24), *ACE* (ICML '24), *Uni-O4* (ICLR '24), *MENTOR* (ICML '25) | Reproduce Dormant Ratio Minimization (*DrM*) or Offline-to-Online RL benchmark cleanly |

## Go / No-Go Gate (*The Stochastic Syndicate — Collegium Entropiae*)
Derive Itô's Lemma, Girsanov's Theorem, and Lyapunov Drift stability closed-book **AND** publish a reproducible benchmarked Rectified Flow / Stochastic Control / Quant ML repository.
