# QNT-801: Reading and Problem Sets

Generated from [`literature/QNT-801.json`](../../literature/QNT-801.json). Course page: [`10_stochastic_ml_rl_and_quant/README.md`](../../10_stochastic_ml_rl_and_quant/README.md). How a unit is worked: [`reading/README.md`](../README.md).

The reading supports ten worked derivations, a leakage check that can be defended, and enough reinforcement learning and pricing background to rerun and explain a replication on camera. Twelve units of five hours each; everything else is consulted when a lab needs it.

5 core source(s), 12 units, 60 of the course's 180 hours. A sitting is 15 points; 12 passes.

## Sources

| Source | Authors | Kind | Tier | Why it is listed | Reading guide |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [Understanding Machine Learning: From Theory to Algorithms](uml.md) | Shai Shalev-Shwartz and Shai Ben-David | book | Core | The source for the generalisation derivations in the readiness check: finite classes, VC dimension, Rademacher complexity and PAC-Bayes. |  |
| [Introduction to Online Convex Optimization](hazan_oco.md) | Elad Hazan | book | Core | The source for the regret derivations (online gradient descent, Hedge, bandit feedback) and the regret-curve checks in the labs. |  |
| [Advances in Financial Machine Learning](afml.md) | Marcos López de Prado | book | Core | The source for the data-leakage check the repository must ship: overlapping labels, purged and embargoed cross-validation and the deflated Sharpe ratio; the same habits protect a competition entry from an overfitted validation score. |  |
| [Options, Futures, and Other Derivatives](hull.md) | John C. Hull | book | Core | The stochastic calculus strand the course README names: Itô's lemma, the Black-Scholes-Merton model, risk-neutral valuation and Monte Carlo pricing. |  |
| [Reinforcement Learning: An Introduction](sutton_barto.md) | Richard S. Sutton and Andrew G. Barto | book | Core | The foundation under the deep reinforcement learning replication: bandits, Bellman equations and temporal-difference updates, which the defence may ask about while the run is on screen. |  |
| Stochastic Calculus for Finance II: Continuous-Time Models | Steven E. Shreve | book | Reference | Stands in for the unnamed Itô and Girsanov notes of the README; consulted for the rigorous statement and proof of Girsanov's theorem. |  |
| High-Dimensional Probability: An Introduction with Applications in Data Science | Roman Vershynin | book | Reference | Consulted for the concentration inequalities (Hoeffding, Bernstein, McDiarmid) in assignments A04 and A05. |  |
| Probability in High Dimension (lecture notes) | Ramon van Handel | book | Reference | Consulted for proofs of concentration and suprema of random processes beyond what the core text gives. |  |
| Prediction, Learning, and Games | Nicolo Cesa-Bianchi and Gabor Lugosi | book | Reference | Consulted for expert-advice and bandit regret proofs (EXP3) in assignments A01 to A03. |  |
| Stochastic Network Optimization with Application to Communication and Queueing Systems | Michael J. Neely | book | Reference | Consulted for the Lyapunov drift-plus-penalty derivation in assignments A08 and A09; it is part of the ten derivations but has no unit here. |  |
| Data Networks | Dimitri Bertsekas and Robert Gallager | book | Reference | Consulted for queueing background behind the max-weight simulation. |  |
| Denoising Diffusion Probabilistic Models | Jonathan Ho, Ajay Jain and Pieter Abbeel | paper | Reference | Primary paper for the diffusion branch of the replication; read only if that branch is chosen. |  |
| Generative Modeling by Estimating Gradients of the Data Distribution | Yang Song and Stefano Ermon | paper | Reference | Primary paper on score matching with Langevin dynamics, named in the README next to DDPM. |  |
| Flow Straight and Fast: Learning to Generate and Transfer Data with Rectified Flow | Xingchao Liu, Chengyue Gong and Qiang Liu | paper | Reference | Candidate result to reproduce for assignment A10. |  |
| DrM: Mastering Visual Reinforcement Learning through Dormant Ratio Minimization | Guowei Xu, Ruijie Zheng, Yongyuan Liang and others | paper | Reference | Candidate result to reproduce for assignment A10 and the plasticity problem in the advanced set (ICLR 2024). |  |
| ACE: Off-Policy Actor-Critic with Causality-Aware Entropy Regularization | Tianying Ji, Yongyuan Liang, Yan Zeng and others | paper | Reference | Candidate result to reproduce for assignment A10 (ICML 2024). |  |
| Uni-O4: Unifying Online and Offline Deep Reinforcement Learning with Multi-Step On-Policy Optimization | Kun Lei, Zhengmao He, Chenhao Lu, Kaizhe Hu, Yang Gao and Huazhe Xu | paper | Reference | Background for the offline-to-online benchmark the README names (ICLR 2024). |  |
| MENTOR: Mixture-of-Experts Network with Task-Oriented Perturbation for Visual Reinforcement Learning | Suning Huang, Zheyu Zhang, Tianhai Liang and others | paper | Reference | Named in the README as a current paper from the same group (ICML 2025); background only. |  |
| Katyusha: The First Direct Acceleration of Stochastic Gradient Methods | Zeyuan Allen-Zhu | paper | Reference | Consulted for the accelerated variance-reduction derivation in assignments A01 to A03. |  |
| The Deflated Sharpe Ratio: Correcting for Selection Bias, Backtest Overfitting, and Non-Normality | David H. Bailey and Marcos López de Prado | paper | Reference | The original statement of the formula used in the second unit on the López de Prado book; consulted to confirm the definitions. |  |
| A Closed-Form Solution for Options with Stochastic Volatility with Applications to Bond and Currency Options | Steven L. Heston | paper | Reference | Consulted for the model behind the Heston Monte Carlo pricer the README lists as an implementation. |  |
| Multicalibration: Calibration for the (Computationally-Identifiable) Masses | Ursula Hebert-Johnson, Michael P. Kim, Omer Reingold and Guy N. Rothblum | paper | Reference | Consulted for the multicalibration plots the README lists; the README names the topic, not this paper. |  |
| Computing Nonvacuous Generalization Bounds for Deep (Stochastic) Neural Networks with Many More Parameters than Training Data | Gintare Karolina Dziugaite and Daniel M. Roy | paper | Reference | Consulted for the method behind the non-vacuous PAC-Bayes computation in assignments A04 and A05. |  |
| Train Faster, Generalize Better: Stability of Stochastic Gradient Descent | Moritz Hardt, Benjamin Recht and Yoram Singer | paper | Reference | The assignments name Hardt only by surname; this is the most likely paper meant, consulted for stability-based generalisation. |  |
| Exploring Generalization in Deep Learning | Behnam Neyshabur, Srinadh Bhojanapalli, David McAllester and Nathan Srebro | paper | Reference | The assignments name Neyshabur only by surname; this is the most likely paper meant, consulted for norm-based and PAC-Bayes generalisation measures. |  |
| Machine Learning course notes (repository ZizouHe/Machine-Learning) | Liwei Wang (lecturer); notes kept by the repository owner | course | Reference | Public notes for the statistical learning module; consulted next to the core text. |  |
| Advanced Theoretical Computer Science, spring 2018 (course page) | Jian Li | course | Reference | Course page for online learning and stochastic optimisation; consulted for lecture notes. |  |
| Advanced Theoretical Computer Science, spring 2022 (course page) | Jian Li | course | Reference | Later run of the same course; consulted for bandit and optimisation notes. |  |
| Advanced Theoretical Computer Science, spring 2023 (course page) | Jian Li | course | Reference | Run covering stochastic calculus and diffusion models; consulted for the link between stochastic differential equations and generative models. |  |
| Stochastic Network Optimization (course 80470084, course page) | Longbo Huang | course | Reference | Course page for the Lyapunov module; consulted with the Neely book. |  |
| Reinforcement learning slides, part 1 (CoAI group) | CoAI group, Tsinghua University | course | Reference | Slide deck linked in the README; consulted as a summary next to Sutton and Barto. |  |
| CS 285: Deep Reinforcement Learning | Sergey Levine (UC Berkeley) | course | Reference | Lectures for the deep methods (actor-critic, offline learning) that the replication uses and the core text does not cover. |  |
| Graduate machine learning course, Department of Computer Science and Technology, Tsinghua University | Tsinghua University | course | Not used | Named in the README without a public page; it duplicates the statistical learning module covered by the core text. |  |
| Quantitative optimisation course 80470273, Tsinghua University | Tsinghua University | course | Not used | Named in the README by course number only, with no public materials; the stochastic calculus strand is covered by Hull. |  |
| Deep reinforcement learning and embodied intelligence course 80470253, Tsinghua University | Huazhe Xu | course | Not used | Named in the README by course number only, with no public materials; its papers are listed one by one above. |  |

## Core sources, unit by unit

### Understanding Machine Learning: From Theory to Algorithms

Shai Shalev-Shwartz and Shai Ben-David. Cambridge University Press, 2014. Free online: https://www.cs.huji.ac.il/~shais/UnderstandingMachineLearning/. Unit pointers: from memory, to be confirmed on first use. Prepares: the readiness check.

[Assignment sheets](uml.md) · [test forms](uml.tests.md) · [answer key](uml.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `QNT-801/uml/u01` | [PAC learning and finite hypothesis classes](uml.md#u01) | Chapters 2 to 4: empirical risk minimisation, the PAC and agnostic PAC models, uniform convergence for finite classes | 5 | Q8, week 1 |
| `QNT-801/uml/u02` | [VC dimension and the growth function](uml.md#u02) | Chapter 5 (no free lunch, in brief) and Chapter 6: shattering, VC dimension, Sauer's lemma, the fundamental theorem | 5 | Q8, week 2 |
| `QNT-801/uml/u03` | [Rademacher complexity and PAC-Bayes bounds](uml.md#u03) | Chapter 26 (Rademacher complexity, Massart's lemma, linear classes) and Chapter 31 (PAC-Bayes) | 5 | Q8, week 3 |

### Introduction to Online Convex Optimization

Elad Hazan. MIT Press, 2022, second edition. Free online: https://arxiv.org/abs/1909.05207. Unit pointers: from memory, to be confirmed on first use. Prepares: the readiness check.

[Assignment sheets](hazan_oco.md) · [test forms](hazan_oco.tests.md) · [answer key](hazan_oco.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `QNT-801/hazan_oco/u01` | [Gradient descent and online gradient descent](hazan_oco.md#u01) | Chapter 2 (basic concepts in convex optimisation, gradient descent) and Chapter 3 (first-order algorithms for online convex optimisation) | 5 | Q8, week 4 |
| `QNT-801/hazan_oco/u02` | [Experts, regularisation and bandit feedback](hazan_oco.md#u02) | Chapter 1 (the experts problem and Hedge), Chapter 5 (regularisation, follow the regularised leader, multiplicative updates) and Chapter 6 (bandit convex optimisation and EXP3) | 5 | Q8, week 5 |

### Advances in Financial Machine Learning

Marcos López de Prado. Wiley, 2018. To buy or borrow. Unit pointers: from memory, to be confirmed on first use. Prepares: the public artifact, the outside exam or platform, the recorded defence.

[Assignment sheets](afml.md) · [test forms](afml.tests.md) · [answer key](afml.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `QNT-801/afml/u01` | [Labels that overlap, sample uniqueness and purged k-fold](afml.md#u01) | Chapter 3 (labelling, the triple-barrier method), Chapter 4 (sample weights, concurrency and uniqueness) and Chapter 7 (cross-validation in finance: purging and embargo) | 5 | Q8, week 6 |
| `QNT-801/afml/u02` | [Backtest overfitting, combinatorial purged cross-validation and the deflated Sharpe ratio](afml.md#u02) | Chapter 11 (the dangers of backtesting), Chapter 12 (backtesting through cross-validation, combinatorial purged cross-validation) and Chapter 14 (backtest statistics: probabilistic and deflated Sharpe ratio) | 5 | Q8, week 7 |

### Options, Futures, and Other Derivatives

John C. Hull. Pearson, 2018, tenth edition. To buy or borrow. Unit pointers: from memory, to be confirmed on first use. Prepares: the readiness check.

[Assignment sheets](hull.md) · [test forms](hull.tests.md) · [answer key](hull.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `QNT-801/hull/u01` | [Itô's lemma, geometric Brownian motion and the Black-Scholes-Merton price](hull.md#u01) | Chapter 14 (Wiener processes and Itô's lemma) and Chapter 15 (the Black-Scholes-Merton model) | 5 | Q8, week 8 |
| `QNT-801/hull/u02` | [Risk-neutral valuation, change of measure and Monte Carlo](hull.md#u02) | Chapter 28 (martingales and measures: market price of risk, change of numeraire) with the Monte Carlo sections of Chapter 21 (basic numerical procedures) | 5 | Q8, week 9 |

### Reinforcement Learning: An Introduction

Richard S. Sutton and Andrew G. Barto. MIT Press, 2018, second edition. Free online: http://incompleteideas.net/book/the-book-2nd.html. Unit pointers: from memory, to be confirmed on first use. Prepares: the public artifact, the recorded defence, the readiness check.

[Assignment sheets](sutton_barto.md) · [test forms](sutton_barto.tests.md) · [answer key](sutton_barto.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `QNT-801/sutton_barto/u01` | [Bandits: action values, exploration and upper confidence bounds](sutton_barto.md#u01) | Chapter 2 (multi-armed bandits): action-value methods, incremental updates, nonstationary problems, upper-confidence-bound action selection | 5 | Q8, week 10 |
| `QNT-801/sutton_barto/u02` | [Markov decision processes, Bellman equations and dynamic programming](sutton_barto.md#u02) | Chapter 3 (finite Markov decision processes) and Chapter 4 (dynamic programming: policy evaluation, policy improvement, value iteration) | 5 | Q8, week 11 |
| `QNT-801/sutton_barto/u03` | [Temporal-difference learning: TD(0), Sarsa and Q-learning](sutton_barto.md#u03) | Chapter 6 (temporal-difference learning): TD prediction, Sarsa, Q-learning, Expected Sarsa | 5 | Q8, week 11 |
