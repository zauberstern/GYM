# Introduction to Online Convex Optimization: Test Forms

`QNT-801` · [assignment sheets](hazan_oco.md) · [answer key](hazan_oco.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Gradient descent and online gradient descent

`QNT-801/hazan_oco/u01`

**Form A**

- **a1.** The feasible set is the Euclidean unit ball in $R^2$. At $x_t = (0.8, 0.6)$ the loss is $f_t(x) = (3x_1 - 4x_2 - 1)^2$ and the step size is $\eta = 0.1$. Compute the gradient, the unprojected point and the next iterate of online gradient descent.
- **a2.** Online gradient descent with a fixed step $\eta$ on a set of diameter $D = 2$ with gradient norms at most $G = 5$ satisfies regret $\le D^2/(2\eta) + \eta G^2 T/2$. For $T = 10000$ find the step that minimises the bound, the resulting bound, and the number of rounds needed for the average regret per round to be at most $0.01$.

**Form B**

- **b1.** The feasible set is the Euclidean ball of radius 2 in $R^2$. At $x_t = (1.2, 1.6)$ the loss is $f_t(x) = (x_1 - 2x_2 + 4)^2$ and the step size is $\eta = 0.1$. Compute the gradient, the unprojected point and the next iterate of online gradient descent.
- **b2.** Online gradient descent with a fixed step $\eta$ on a set of diameter $D = 4$ with gradient norms at most $G = 3$ satisfies regret $\le D^2/(2\eta) + \eta G^2 T/2$. For $T = 40000$ find the step that minimises the bound, the resulting bound, and the number of rounds needed for the average regret per round to be at most $0.02$.

**Explain (both forms).** Derive, in words and formulas, the $O(GD\sqrt{T})$ regret bound of online gradient descent and say what changes for strongly convex losses.

## u02: Experts, regularisation and bandit feedback

`QNT-801/hazan_oco/u02`

**Form A**

- **a1.** Hedge runs on 3 experts with learning rate $\epsilon = 1$ from equal weights. Losses are $(1,0,0)$ in round 1 and $(1,1,0)$ in round 2. Give the distribution used in round 2, the expected loss of Hedge in round 2 and the distribution used in round 3.
- **a2.** EXP3 holds the distribution $p = (0.5, 0.3, 0.2)$ over three arms, pulls arm 3 and observes loss $0.6$. With learning rate $\eta = 0.1$ and update $p_i \propto p_i e^{-\eta \hat\ell_i}$, give the loss estimate vector, show that it is unbiased, and give the new distribution.

**Form B**

- **b1.** Hedge runs on 4 experts with learning rate $\epsilon = \ln 2$ from equal weights. Losses are $(1,0,1,0)$ in round 1 and $(1,1,0,0)$ in round 2. Give the distribution used in round 2, the expected loss of Hedge in round 2 and the distribution used in round 3, as exact fractions.
- **b2.** EXP3 holds the distribution $p = (0.6, 0.3, 0.1)$ over three arms, pulls arm 2 and observes loss $0.9$. With learning rate $\eta = 0.2$ and update $p_i \propto p_i e^{-\eta \hat\ell_i}$, give the loss estimate vector, state its variance problem in one sentence, and give the new distribution.

**Explain (both forms).** Explain how Hedge arises from regularisation and how EXP3 adapts it to bandit feedback, including what each costs in regret.
