# Introduction to Online Convex Optimization: Assignment Sheets

`QNT-801` · Elad Hazan · MIT Press, 2022, second edition · [course reading page](README.md) · [test forms](hazan_oco.tests.md) · [answer key](hazan_oco.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Gradient descent and online gradient descent

`QNT-801/hazan_oco/u01` · read: Chapter 2 (basic concepts in convex optimisation, gradient descent) and Chapter 3 (first-order algorithms for online convex optimisation) · 5 hours

The edition's own exercises: Exercises of Chapters 2 and 3

**Before reading, attempt these two questions.**

1. In online convex optimisation, what is regret measured against, and why is a regret that grows like $\sqrt{T}$ counted as success?
2. After a gradient step leaves a convex feasible set, the iterate is projected back. Which property of Euclidean projection onto a convex set keeps the regret proof intact?

**Worked example.** The feasible set is the Euclidean unit ball in $R^2$. At $x_t = (0.6, 0.8)$ the loss is linear, $f_t(x) = -x_1 + 2x_2$, and the step size is $\eta = 0.5$. Compute the next iterate of online gradient descent.

1. Gradient: $g = (-1, 2)$.
2. Unprojected step: $y = x_t - \eta g = (0.6 + 0.5, 0.8 - 1.0) = (1.1, -0.2)$.
3. $\|y\| = \sqrt{1.21 + 0.04} = 1.118 > 1$, so project by dividing by the norm.

Answer: $x_{t+1} = (0.984, -0.179)$.

**Now you, with some steps given.** Same unit ball and the same point $x_t = (0.6, 0.8)$, but the loss is $f_t(x) = (x_1 + x_2 - 2)^2$ and $\eta = 0.5$. Compute the next iterate of online gradient descent.

1. The gradient of $(a^\top x - b)^2$ is $2(a^\top x - b)a$; here the residual is $0.6 + 0.8 - 2 = -0.6$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Derive, in words and formulas, the $O(GD\sqrt{T})$ regret bound of online gradient descent and say what changes for strongly convex losses.

Sit it: `make sit UNIT=QNT-801/hazan_oco/u01`

<a id="u02"></a>

## u02: Experts, regularisation and bandit feedback

`QNT-801/hazan_oco/u02` · read: Chapter 1 (the experts problem and Hedge), Chapter 5 (regularisation, follow the regularised leader, multiplicative updates) and Chapter 6 (bandit convex optimisation and EXP3) · 5 hours

The edition's own exercises: Exercises of Chapters 5 and 6

**Before reading, attempt these two questions.**

1. Hedge with $N$ experts, losses in $[0,1]$ and learning rate $\epsilon$ has regret at most $\epsilon T + \ln N/\epsilon$. For $N = 8$ and $T = 800$, which $\epsilon$ minimises the bound and what is the bound?
2. In a bandit problem only the loss of the chosen arm is seen. How can a full loss vector be estimated without bias from that single number?

**Worked example.** Hedge runs on 3 experts with learning rate $\epsilon = 0.5$, starting from equal weights. In round 1 the losses are $(1, 0, 0.5)$. Give the distribution used in round 2.

1. Multiply each weight by $e^{-\epsilon \cdot loss}$: $(e^{-0.5}, 1, e^{-0.25}) = (0.6065, 1, 0.7788)$.
2. Sum: $2.3853$.
3. Normalise.

Answer: $p_2 = (0.254, 0.419, 0.327)$.

**Now you, with some steps given.** Continue the worked example: in round 2 the losses are $(0, 1, 1)$. Give the expected loss of Hedge in round 2 and the distribution used in round 3.

1. $p_2 = (0.2543, 0.4192, 0.3265)$ and the unnormalised weights are $(0.6065, 1, 0.7788)$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how Hedge arises from regularisation and how EXP3 adapts it to bandit feedback, including what each costs in regret.

Sit it: `make sit UNIT=QNT-801/hazan_oco/u02`
