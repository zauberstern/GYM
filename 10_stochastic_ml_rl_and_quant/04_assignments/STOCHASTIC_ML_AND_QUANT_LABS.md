# Track 10 (`QNT-801`) — Assignments: Stochastic Calculus, Online Learning, Diffusion & Deep RL

> **Benchmark:** Tsinghua IIIS ATCS (Prof. Jian Li), Stochastic Network Optimization (Prof. Longbo Huang), and Embodied AI / Deep RL (Prof. Huazhe Xu / UC Berkeley CS285).

---

## Mandatory Research Replications & Mathematical PSETs

| ID | Deliverable | Canonical Anchor | Verification Standard |
| :--- | :--- | :--- | :--- |
| **A01–A03** | **Stochastic Optimization & Online Bandits Proofs** | Prof. Jian Li ATCS 2018/2022 · Hazan · Cesa-Bianchi | Derive regret bounds for OGD, Mirror Descent, UCB1, EXP3, and Katyusha acceleration + runnable Python regret-curve verification. |
| **A04–A05** | **High-Dimensional Probability & PAC-Bayes Bounds** | Vershynin · van Handel · Hardt/Neyshabur | Prove Hoeffding/Bernstein/McDiarmid inequalities, Rademacher complexity generalization bounds, and compute a non-vacuous PAC-Bayes bound on a small PyTorch classifier. |
| **A06–A07** | **Stochastic Calculus & Quantitative Finance** | ATCS 2023 · López de Prado · Hull | Derive Itô's Lemma, Girsanov's change of measure, and Black-Scholes PDE from scratch; implement purged/embargoed k-fold financial CV (zero look-ahead leakage). |
| **A08–A09** | **Lyapunov Drift & Stochastic Network Optimization** | Prof. Longbo Huang (`80470084`) · Neely | Derive drift-plus-penalty `[O(1/V), O(V)]` utility-delay trade-off and simulate Max-Weight scheduling stability under stochastic arrivals. |
| **A10** | **Flagship Replication: Rectified Flow or Deep RL** | Liu et al. *Rectified Flow* / IIIS *DrM* / *ACE* | From-scratch PyTorch replication with deterministic seeds, ablation table, wall-clock/sample-efficiency plots, and reproducible GitHub README. |
