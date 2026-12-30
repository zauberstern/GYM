# Reinforcement Learning: An Introduction: Answer Key

`QNT-801` · [assignment sheets](sutton_barto.md) · [test forms](sutton_barto.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Bandits: action values, exploration and upper confidence bounds

**Opening questions**

1. An unlucky early draw can make the best arm look bad, and a greedy agent never tries it again, so the estimate is never corrected. The simplest repair is to explore with a small probability $\epsilon$ on every step (or to use optimistic initial values).
2. It grows with the logarithm of the total number of steps so far and shrinks with the number of times that arm has been pulled, typically as $c\sqrt{\ln t / N_t(a)}$.

**The steps left to you**

1. Apply the rule to the rewards 0 and 2.
2. The initial estimate is multiplied by $(1 - \alpha)$ at every update.

Answer: $3 \to 1.5 \to 1.75$. The initial estimate carries weight $(1 - 0.5)^3 = 0.125$.

**Form A**

- **a1.** $\ln 31 = 3.434$. Indices: $1.2 + 0.414 = 1.614$, $1.0 + 0.655 = 1.655$, $0.4 + 1.310 = 1.710$. Arm 3 is chosen. New estimate: $0.4 + (1.0 - 0.4)/3 = 0.60$.
- **a2.** $0 \to 0.1 \to 0.09 \to 0.181$. Weight of $Q_1$: $0.9^3 = 0.729$. Greedy arm: $1 - \epsilon + \epsilon/4 = 0.925$ (exploration picks uniformly among all arms, the greedy one included).

**Form B**

- **b1.** $\ln 25 = 3.219$. Indices: $2.0 + 0.777 = 2.777$, $1.5 + 1.346 = 2.846$, $1.8 + 0.951 = 2.751$. Arm 2 is chosen. New estimate: $1.5 + (3.5 - 1.5)/5 = 1.90$.
- **b2.** $5 \to 4.2 \to 3.96 \to 3.568$. Weight of $Q_1$: $0.8^3 = 0.512$. Greedy arm: $1 - \epsilon + \epsilon/5 = 0.84$.

**Explanation: one point for each**

- Exploiting the arm with the best current estimate maximises the next reward; exploring improves the estimates and so later rewards.
- $\epsilon$-greedy explores at random, without regard to how uncertain or how promising an arm is.
- The UCB rule picks the arm with the largest estimate plus a bonus $c\sqrt{\ln t/N_t(a)}$: an optimistic upper bound on its value.
- The bonus shrinks as an arm is pulled and grows slowly for arms left alone, so every arm keeps being tried but clearly worse arms are tried ever more rarely.
- Sample averages suit stationary problems; a constant step size weights recent rewards more and is needed when the arm values drift.

## u02: Markov decision processes, Bellman equations and dynamic programming

**Opening questions**

1. $v_*(s) = \max_a \sum_{s',r} p(s',r|s,a)(r + \gamma v_*(s'))$: the best action's expected immediate reward plus the discounted optimal value of the next state.
2. For a fixed policy the Bellman equation has no maximum, so it is linear in the values: $v = r_\pi + \gamma P_\pi v$. The optimality equation contains a maximum over actions, which makes it nonlinear, so it is solved by iteration (value or policy iteration).

**The steps left to you**

1. Compute the value of `go` in X and both action values in Y from $V_2$.
2. For the optimality check compute the value of the deviating action in each state using $v_X$ and $v_Y$ and compare.

Answer: Go in X: $0.9(0.8 \cdot 3.71 + 0.2 \cdot 1.9) = 3.013$, so $V_3(X) = 3.013$ and `go` is now greedy. In Y: stay $2 + 0.9(0.9 \cdot 3.71 + 0.1 \cdot 1.9) = 5.176$, go $1.71$, so $V_3(Y) = 5.176$. Optimality: stay in X is worth $1 + 0.9 \cdot 15.82 = 15.24 < 15.82$ and go in Y is worth $0.9 \cdot 15.82 = 14.24 < 18.02$, so (go, stay) is optimal.

**Form A**

- **a1.** $V_1 = (1, 4)$. Sweep 2: X stay $1.8$, go $0.8(0.5 \cdot 4 + 0.5 \cdot 1) = 2.0$; Y stay $4 + 0.8 \cdot 2.5 = 6.0$, go $1.8$. $V_2 = (2.0, 6.0)$, greedy in X is `go`. Sweep 3: X stay $2.6$, go $0.8 \cdot 4 = 3.2$; Y stay $4 + 3.2 = 7.2$, go $2.6$. $V_3 = (3.2, 7.2)$, greedy in X is `go`.
- **a2.** $v_X = 0.8(0.5 v_Y + 0.5 v_X)$ gives $0.6 v_X = 0.4 v_Y$. $v_Y = 4 + 0.8(0.5 v_Y + 0.5 v_X)$ gives $v_Y = 4 + v_X$. So $v_X = 8$, $v_Y = 12$. Deviations: stay in X is worth $1 + 0.8 \cdot 8 = 7.4 < 8$; go in Y is worth $1 + 0.8 \cdot 8 = 7.4 < 12$. The values satisfy the Bellman optimality equation, so the policy is optimal.

**Form B**

- **b1.** $V_1 = (2, 6)$. Sweep 2: X stay $2 + 1.6 = 3.6$, go $-1 + 0.8(0.75 \cdot 6 + 0.25 \cdot 2) = 3.0$; Y stay $6 + 0.8 \cdot 5 = 10.0$, go $1.6$. $V_2 = (3.6, 10.0)$, greedy in X is `stay`. Sweep 3: X stay $2 + 2.88 = 4.88$, go $-1 + 0.8(7.5 + 0.9) = 5.72$; Y stay $6 + 0.8 \cdot 8.4 = 12.72$, go $2.88$. $V_3 = (5.72, 12.72)$, greedy in X is `go`.
- **b2.** Let $m = 0.75 v_Y + 0.25 v_X$. Then $v_X = -1 + 0.8m$ and $v_Y = 6 + 0.8m$, so $v_Y = v_X + 7$ and $v_X = -1 + 0.8(v_X + 5.25)$, giving $v_X = 16$, $v_Y = 23$. Deviations: stay in X is worth $2 + 0.8 \cdot 16 = 14.8 < 16$; go in Y is worth $0.8 \cdot 16 = 12.8 < 23$. The values satisfy the Bellman optimality equation, so the policy is optimal.

**Explanation: one point for each**

- One sweep replaces each state's value by the best action's expected reward plus the discounted value of the next state, using the previous values (a Bellman optimality backup).
- The backup is a contraction with factor $\gamma$ in the maximum norm, so the error shrinks by at least $\gamma$ per sweep and the iterates converge to the unique fixed point $v_*$.
- It needs the model: transition probabilities and rewards.
- The greedy action can change between sweeps; early greedy policies need not be optimal.
- At the end the policy that is greedy with respect to the final values is optimal; a policy is verified optimal when no single-action deviation improves on its values.

## u03: Temporal-difference learning: TD(0), Sarsa and Q-learning

**Opening questions**

1. $\delta = r + \gamma V(s') - V(s)$. TD(0) moves $V(s)$ a fraction $\alpha$ of the way towards the target: $V(s) \leftarrow V(s) + \alpha\delta$.
2. Sarsa uses the value of the action actually taken next, $Q(s',a')$; Q-learning uses $\max_{a} Q(s',a)$ whatever is taken next. Q-learning is off-policy: it learns about the greedy policy while behaving differently.

**The steps left to you**

1. Update B using the current $V(C)$, then C using the terminal reward.
2. The true value of each state is the expected undiscounted return from it.

Answer: $V(B) = 0.25 + 0.5(0.75 - 0.25) = 0.5$ and $V(C) = 0.75 + 0.5(1 - 0.75) = 0.875$, so $V = (0.125, 0.5, 0.875)$. The true values are all 1.

**Form A**

- **a1.** Q-learning: target $-1 + 0.9 \cdot 6 = 4.4$, new value $4 + 0.2 \cdot 0.4 = 4.08$. Sarsa: target $-1 + 0.9 \cdot 2 = 0.8$, new value $4 + 0.2(-3.2) = 3.36$. Expected Sarsa: the policy picks the greedy action with probability $0.85$ and the other with $0.15$, expected next value $5.4$, target $3.86$, new value $4 + 0.2(-0.14) = 3.972$.
- **a2.** A: $\delta = 1 + 0.9 \cdot 4 - 2 = 2.6$, $V(A) = 3.3$. B: $\delta = -2 + 0.9 \cdot 1 - 4 = -5.1$, $V(B) = 1.45$. C: $\delta = 3 + 0 - 1 = 2$, $V(C) = 2.0$.

**Form B**

- **b1.** Q-learning: target $2 + 0.8 \cdot 5 = 6$, new value $1 + 0.25 \cdot 5 = 2.25$. Sarsa: target $2 + 0 = 2$, new value $1 + 0.25 \cdot 1 = 1.25$. Expected Sarsa: the policy picks the greedy action with probability $0.8$ and the other with $0.2$, expected next value $4.0$, target $5.2$, new value $1 + 0.25 \cdot 4.2 = 2.05$.
- **b2.** A: $\delta = 2 + 0.8 \cdot 2 - 1 = 2.6$, $V(A) = 1.65$. C: $\delta = 0 + 0.8 \cdot 3 - 2 = 0.4$, $V(C) = 2.1$. B: $\delta = 4 + 0 - 3 = 1$, $V(B) = 3.25$.

**Explanation: one point for each**

- TD updates a value from one sampled transition towards the target $r + \gamma V(s')$; it needs no model, unlike dynamic programming.
- It bootstraps: the target uses the current estimate of the next state, so it can learn before an episode ends, unlike Monte Carlo which waits for the full return.
- Bootstrapping lowers variance and introduces bias while the estimates are wrong.
- Sarsa is on-policy: its target uses the action actually taken next, so it learns the value of the exploring policy.
- Q-learning is off-policy: its target uses the maximum over next actions, so it learns the greedy policy's values while behaving with exploration; the maximum over noisy estimates biases it upwards.
