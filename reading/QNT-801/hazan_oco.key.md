# Introduction to Online Convex Optimization: Answer Key

`QNT-801` · [assignment sheets](hazan_oco.md) · [test forms](hazan_oco.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Gradient descent and online gradient descent

**Opening questions**

1. Against the best single fixed point in the feasible set chosen in hindsight for the whole loss sequence. Regret of order $\sqrt{T}$ means the average regret per round goes to zero.
2. Projection does not increase the distance to any point of the set: $\|\Pi(y) - u\| \le \|y - u\|$ for every feasible $u$, so the potential $\|x_t - u\|^2$ used in the proof can only improve.

**The steps left to you**

1. Form the gradient and the unprojected point.
2. Check the norm and project onto the unit ball if needed.

Answer: $g = (-1.2, -1.2)$, $y = (1.2, 1.4)$, $\|y\| = 1.844$, so $x_{t+1} = y/\|y\| = (0.651, 0.759)$.

**Form A**

- **a1.** Residual: $2.4 - 2.4 - 1 = -1$. Gradient: $2(-1)(3,-4) = (-6, 8)$. Unprojected: $y = (0.8 + 0.6, 0.6 - 0.8) = (1.4, -0.2)$ with norm $\sqrt{2} = 1.414$. Projected: $x_{t+1} = (0.990, -0.141)$.
- **a2.** Minimise over $\eta$: $\eta = D/(G\sqrt{T}) = 2/500 = 0.004$. Bound: $GD\sqrt{T} = 10 \cdot 100 = 1000$ (average $0.1$ per round). Average regret $GD/\sqrt{T} \le 0.01$ needs $T \ge (10/0.01)^2 = 10^6$ rounds.

**Form B**

- **b1.** Residual: $1.2 - 3.2 + 4 = 2$. Gradient: $2(2)(1,-2) = (4, -8)$. Unprojected: $y = (1.2 - 0.4, 1.6 + 0.8) = (0.8, 2.4)$ with norm $2.530 > 2$. Projected: $x_{t+1} = 2y/\|y\| = (0.632, 1.897)$.
- **b2.** Minimise over $\eta$: $\eta = D/(G\sqrt{T}) = 4/600 = 0.00667$. Bound: $GD\sqrt{T} = 12 \cdot 200 = 2400$ (average $0.06$ per round). Average regret $GD/\sqrt{T} \le 0.02$ needs $T \ge (12/0.02)^2 = 360000$ rounds.

**Explanation: one point for each**

- Convexity turns regret into a sum of linear terms: $f_t(x_t) - f_t(u) \le g_t^\top (x_t - u)$.
- Expanding $\|x_{t+1} - u\|^2 \le \|x_t - \eta g_t - u\|^2$ (projection does not increase distance) gives $g_t^\top(x_t-u) \le (\|x_t-u\|^2 - \|x_{t+1}-u\|^2)/(2\eta) + \eta\|g_t\|^2/2$.
- Summing telescopes the distance terms to at most $D^2/(2\eta)$ and leaves $\eta G^2 T/2$.
- Balancing the two terms gives $\eta = D/(G\sqrt{T})$ and regret $GD\sqrt{T}$; a decreasing step $D/(G\sqrt{t})$ needs no knowledge of $T$ and costs a constant factor.
- For $\alpha$-strongly convex losses the step $1/(\alpha t)$ gives regret of order $(G^2/\alpha)\log T$.

## u02: Experts, regularisation and bandit feedback

**Opening questions**

1. $\epsilon = \sqrt{\ln N/T} = \sqrt{2.079/800} = 0.051$, giving $2\sqrt{T\ln N} = 81.6$.
2. Importance weighting: set the estimate of the chosen arm to its observed loss divided by the probability with which it was chosen, and zero for the others. Each coordinate then has expectation equal to the true loss.

**The steps left to you**

1. Expected loss is the inner product of $p_2$ with the round 2 losses.
2. Multiply the weights of experts 2 and 3 by $e^{-0.5}$ and normalise.

Answer: Expected loss $0.4192 + 0.3265 = 0.746$. New weights $(0.6065, 0.6065, 0.4724)$, so $p_3 = (0.360, 0.360, 0.280)$.

**Form A**

- **a1.** $p_2 \propto (e^{-1}, 1, 1)$, so $p_2 = (0.155, 0.422, 0.422)$. Expected loss in round 2: $0.155 + 0.422 = 0.578$. $p_3 \propto (e^{-2}, e^{-1}, 1)$, so $p_3 = (0.090, 0.245, 0.665)$.
- **a2.** $\hat\ell = (0, 0, 0.6/0.2) = (0, 0, 3)$. Unbiased: arm $i$ is pulled with probability $p_i$ and then estimated as $\ell_i/p_i$, otherwise 0, so $E\hat\ell_i = p_i \cdot \ell_i/p_i = \ell_i$. New weights $(0.5, 0.3, 0.2e^{-0.3}) = (0.5, 0.3, 0.1482)$, normalised: $(0.527, 0.316, 0.156)$.

**Form B**

- **b1.** Each unit of loss halves a weight. After round 1 the weights are $(1/2, 1, 1/2, 1)$, so $p_2 = (1/6, 1/3, 1/6, 1/3)$. Expected loss in round 2: $1/6 + 1/3 = 1/2$. After round 2 the weights are $(1/4, 1/2, 1/2, 1)$, so $p_3 = (1/9, 2/9, 2/9, 4/9)$.
- **b2.** $\hat\ell = (0, 0.9/0.3, 0) = (0, 3, 0)$. The estimate is unbiased but its size scales like $1/p_i$, so rarely pulled arms get huge estimates and the variance grows as probabilities shrink. New weights $(0.6, 0.3e^{-0.6}, 0.1) = (0.6, 0.1646, 0.1)$, normalised: $(0.694, 0.190, 0.116)$.

**Explanation: one point for each**

- Following the leader without regularisation is unstable: an adversary can make the leader change every round and force linear regret.
- Adding a regulariser and minimising cumulative loss plus regulariser (follow the regularised leader) stabilises the iterates; with negative entropy on the simplex this is the multiplicative update of Hedge.
- Hedge regret with losses in $[0,1]$ is at most $\epsilon T + \ln N/\epsilon$, which is $2\sqrt{T \ln N}$ at the best $\epsilon$.
- EXP3 feeds Hedge an importance-weighted estimate: observed loss divided by the pull probability for the chosen arm, zero elsewhere, which is unbiased.
- The variance of that estimate costs a factor of about $\sqrt{N}$: regret of order $\sqrt{T N \ln N}$ instead of $\sqrt{T \ln N}$.
