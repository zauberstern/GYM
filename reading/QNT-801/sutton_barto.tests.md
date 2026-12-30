# Reinforcement Learning: An Introduction: Test Forms

`QNT-801` · [assignment sheets](sutton_barto.md) · [answer key](sutton_barto.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Bandits: action values, exploration and upper confidence bounds

`QNT-801/sutton_barto/u01`

**Form A**

- **a1.** At step $t = 31$ a three-armed bandit agent has estimates $Q = (1.2, 1.0, 0.4)$ after $N = (20, 8, 2)$ pulls. With the rule $Q_t(a) + c\sqrt{\ln t / N_t(a)}$ and $c = 1$, give the three indices and the chosen arm. The chosen arm then pays reward 1.0: give its new sample-average estimate.
- **a2.** An arm's value is tracked with a constant step size $\alpha = 0.1$ from $Q_1 = 0$, and the rewards 1, 0, 1 arrive in that order. Give the estimate after the three rewards and the weight still carried by $Q_1$. Separately, an $\epsilon$-greedy agent with $\epsilon = 0.1$ and 4 arms picks the greedy arm with what probability?

**Form B**

- **b1.** At step $t = 25$ a three-armed bandit agent has estimates $Q = (2.0, 1.5, 1.8)$ after $N = (12, 4, 8)$ pulls. With the rule $Q_t(a) + c\sqrt{\ln t / N_t(a)}$ and $c = 1.5$, give the three indices and the chosen arm. The chosen arm then pays reward 3.5: give its new sample-average estimate.
- **b2.** An arm's value is tracked with a constant step size $\alpha = 0.2$ from $Q_1 = 5$, and the rewards 1, 3, 2 arrive in that order. Give the estimate after the three rewards and the weight still carried by $Q_1$. Separately, an $\epsilon$-greedy agent with $\epsilon = 0.2$ and 5 arms picks the greedy arm with what probability?

**Explain (both forms).** Explain the trade-off between exploration and exploitation in a bandit problem and how the upper-confidence-bound rule resolves it.

## u02: Markov decision processes, Bellman equations and dynamic programming

`QNT-801/sutton_barto/u02`

**Form A**

- **a1.** A two-state MDP has states X and Y and discount $\gamma = 0.8$. In X: `stay` gives reward 1 and remains in X; `go` gives reward 0 and moves to Y with probability 0.5, otherwise remains in X. In Y: `stay` gives reward 4 and remains in Y with probability 0.5, otherwise moves to X; `go` gives reward 1 and moves to X. Starting from $V_0 = 0$, perform three sweeps of value iteration (each sweep uses the values of the previous sweep). Give $V_1$, $V_2$, $V_3$ and the greedy action in X in sweeps 2 and 3.
- **a2.** A two-state MDP has states X and Y and discount $\gamma = 0.8$. In X: `stay` gives reward 1 and remains in X; `go` gives reward 0 and moves to Y with probability 0.5, otherwise remains in X. In Y: `stay` gives reward 4 and remains in Y with probability 0.5, otherwise moves to X; `go` gives reward 1 and moves to X. Compute exactly the values of the policy that plays `go` in X and `stay` in Y by solving the Bellman equations, and prove from those values that the policy is optimal.

**Form B**

- **b1.** A two-state MDP has states X and Y and discount $\gamma = 0.8$. In X: `stay` gives reward 2 and remains in X; `go` gives reward -1 and moves to Y with probability 0.75, otherwise remains in X. In Y: `stay` gives reward 6 and remains in Y with probability 0.75, otherwise moves to X; `go` gives reward 0 and moves to X. Starting from $V_0 = 0$, perform three sweeps of value iteration (each sweep uses the values of the previous sweep). Give $V_1$, $V_2$, $V_3$ and the greedy action in X in sweeps 2 and 3.
- **b2.** A two-state MDP has states X and Y and discount $\gamma = 0.8$. In X: `stay` gives reward 2 and remains in X; `go` gives reward -1 and moves to Y with probability 0.75, otherwise remains in X. In Y: `stay` gives reward 6 and remains in Y with probability 0.75, otherwise moves to X; `go` gives reward 0 and moves to X. Compute exactly the values of the policy that plays `go` in X and `stay` in Y by solving the Bellman equations, and prove from those values that the policy is optimal.

**Explain (both forms).** Explain value iteration: what one sweep computes, why it converges, and how a policy is read off at the end.

## u03: Temporal-difference learning: TD(0), Sarsa and Q-learning

`QNT-801/sutton_barto/u03`

**Form A**

- **a1.** In state $s$ the agent takes action $a$ with $Q(s,a) = 4$, receives $r = -1$ and lands in $s'$ where $Q(s',\cdot) = (6, 2)$; its next action is the second one. With $\alpha = 0.2$ and $\gamma = 0.9$ give the updated $Q(s,a)$ under Q-learning, under Sarsa, and under Expected Sarsa for an $\epsilon$-greedy policy with $\epsilon = 0.3$.
- **a2.** Values are $V(A) = 2$, $V(B) = 4$, $V(C) = 1$ and the terminal value is 0. One episode goes A to B with reward 1, B to C with reward -2, C to terminal with reward 3. Apply TD(0) online with $\alpha = 0.5$ and $\gamma = 0.9$; give each TD error and the three values afterwards.

**Form B**

- **b1.** In state $s$ the agent takes action $a$ with $Q(s,a) = 1$, receives $r = 2$ and lands in $s'$ where $Q(s',\cdot) = (5, 0)$; its next action is the second one. With $\alpha = 0.25$ and $\gamma = 0.8$ give the updated $Q(s,a)$ under Q-learning, under Sarsa, and under Expected Sarsa for an $\epsilon$-greedy policy with $\epsilon = 0.4$.
- **b2.** Values are $V(A) = 1$, $V(B) = 3$, $V(C) = 2$ and the terminal value is 0. One episode goes A to C with reward 2, C to B with reward 0, B to terminal with reward 4. Apply TD(0) online with $\alpha = 0.25$ and $\gamma = 0.8$; give each TD error and the three values afterwards.

**Explain (both forms).** Explain how temporal-difference learning differs from Monte Carlo estimation and from dynamic programming, and what distinguishes Sarsa from Q-learning.
