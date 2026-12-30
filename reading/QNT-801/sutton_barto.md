# Reinforcement Learning: An Introduction: Assignment Sheets

`QNT-801` · Richard S. Sutton and Andrew G. Barto · MIT Press, 2018, second edition · [course reading page](README.md) · [test forms](sutton_barto.tests.md) · [answer key](sutton_barto.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Bandits: action values, exploration and upper confidence bounds

`QNT-801/sutton_barto/u01` · read: Chapter 2 (multi-armed bandits): action-value methods, incremental updates, nonstationary problems, upper-confidence-bound action selection · 5 hours

The edition's own exercises: Exercises of Chapter 2, including the programming exercise on a nonstationary testbed

**Before reading, attempt these two questions.**

1. Why does a purely greedy bandit agent with sample-average estimates often lock on to a worse arm, and what is the simplest repair?
2. An upper-confidence-bound rule adds a bonus to each estimated value. On which two quantities does the bonus depend, and in which direction?

**Worked example.** At step $t = 20$ a three-armed bandit agent has estimates $Q = (0.50, 0.60, 0.30)$ after $N = (10, 6, 3)$ pulls. With the rule $Q_t(a) + c\sqrt{\ln t / N_t(a)}$ and $c = 2$, which arm is chosen? If it then pays reward 1.5, what is its new sample-average estimate?

1. $\ln 20 = 2.996$.
2. Bonuses: $2\sqrt{2.996/10} = 1.095$, $2\sqrt{2.996/6} = 1.413$, $2\sqrt{2.996/3} = 1.999$.
3. Indices: $1.595$, $2.013$, $2.299$. Arm 3 is chosen although its estimate is the lowest, because it has been tried least.
4. Update: $Q \leftarrow Q + (R - Q)/n$ with $n = 4$: $0.30 + (1.5 - 0.30)/4 = 0.60$.

Answer: Arm 3 (index 2.299); its estimate becomes 0.60.

**Now you, with some steps given.** An arm's value is tracked with a constant step size $\alpha = 0.5$ from the initial estimate $Q_1 = 2$. The rewards 4, 0, 2 arrive in that order. Give the estimate after the three rewards and the weight the initial estimate still carries.

1. Update rule: $Q \leftarrow Q + \alpha(R - Q)$. After the first reward: $2 + 0.5(4 - 2) = 3$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain the trade-off between exploration and exploitation in a bandit problem and how the upper-confidence-bound rule resolves it.

Sit it: `make sit UNIT=QNT-801/sutton_barto/u01`

<a id="u02"></a>

## u02: Markov decision processes, Bellman equations and dynamic programming

`QNT-801/sutton_barto/u02` · read: Chapter 3 (finite Markov decision processes) and Chapter 4 (dynamic programming: policy evaluation, policy improvement, value iteration) · 5 hours

The edition's own exercises: Exercises of Chapters 3 and 4

**Before reading, attempt these two questions.**

1. State the Bellman optimality equation for the state-value function of a finite MDP with known dynamics.
2. Policy evaluation for a fixed policy can be done by iteration or by solving a linear system. Why is the system linear, and why is there no such shortcut for the optimal value function?

**Worked example.** A two-state MDP has states X and Y and discount $\gamma = 0.9$. In X: `stay` gives reward 1 and remains in X; `go` gives reward 0 and moves to Y with probability 0.8, otherwise remains in X. In Y: `stay` gives reward 2 and remains in Y with probability 0.9, otherwise moves to X; `go` gives reward 0 and moves to X. Starting from $V_0 = 0$, perform two sweeps of value iteration (each sweep uses the values of the previous sweep). Then compute exactly the values of the policy that plays `go` in X and `stay` in Y.

1. Sweep 1: $V_1(X) = \max(1, 0) = 1$, $V_1(Y) = \max(2, 0) = 2$.
2. Sweep 2 in X: stay $1 + 0.9 \cdot 1 = 1.9$; go $0.9(0.8 \cdot 2 + 0.2 \cdot 1) = 1.62$. So $V_2(X) = 1.9$.
3. Sweep 2 in Y: stay $2 + 0.9(0.9 \cdot 2 + 0.1 \cdot 1) = 3.71$; go $0.9 \cdot 1 = 0.9$. So $V_2(Y) = 3.71$.
4. Policy (go, stay): $v_X = 0.9(0.8 v_Y + 0.2 v_X)$ gives $0.82 v_X = 0.72 v_Y$; $v_Y = 2 + 0.9(0.9 v_Y + 0.1 v_X)$ gives $0.19 v_Y = 2 + 0.09 v_X$.
5. Solve: $v_Y = 1640/91 = 18.02$ and $v_X = 1440/91 = 15.82$.

Answer: $V_1 = (1, 2)$, $V_2 = (1.9, 3.71)$; the policy (go, stay) has $v_X = 15.82$ and $v_Y = 18.02$.

**Now you, with some steps given.** A two-state MDP has states X and Y and discount $\gamma = 0.9$. In X: `stay` gives reward 1 and remains in X; `go` gives reward 0 and moves to Y with probability 0.8, otherwise remains in X. In Y: `stay` gives reward 2 and remains in Y with probability 0.9, otherwise moves to X; `go` gives reward 0 and moves to X. From $V_2 = (1.9, 3.71)$ perform the third sweep of value iteration, and say which action is now greedy in X. Then check whether the policy (go, stay), with values $v_X = 15.82$ and $v_Y = 18.02$, is optimal.

1. In X: stay gives $1 + 0.9 \cdot 1.9 = 2.71$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain value iteration: what one sweep computes, why it converges, and how a policy is read off at the end.

Sit it: `make sit UNIT=QNT-801/sutton_barto/u02`

<a id="u03"></a>

## u03: Temporal-difference learning: TD(0), Sarsa and Q-learning

`QNT-801/sutton_barto/u03` · read: Chapter 6 (temporal-difference learning): TD prediction, Sarsa, Q-learning, Expected Sarsa · 5 hours

The edition's own exercises: Exercises of Chapter 6

**Before reading, attempt these two questions.**

1. What is the TD error of a transition from $s$ to $s'$ with reward $r$, and what does a TD(0) update do with it?
2. Sarsa and Q-learning differ only in the target they use for the next state. What is the difference, and which one is called off-policy?

**Worked example.** An episodic chain runs A to B to C to the terminal state, with reward 0 on the first two transitions and 1 on the last. All values start at 0, $\alpha = 0.5$, $\gamma = 1$. Apply TD(0) online over two episodes and give the values afterwards.

1. Episode 1: A: $\delta = 0 + V(B) - V(A) = 0$. B: $\delta = 0$. C: $\delta = 1 + 0 - 0 = 1$, so $V(C) = 0.5$.
2. Episode 2: A: $\delta = V(B) - V(A) = 0$, no change.
3. B: $\delta = V(C) - V(B) = 0.5$, so $V(B) = 0.25$.
4. C: $\delta = 1 - 0.5 = 0.5$, so $V(C) = 0.75$.

Answer: $V(A) = 0$, $V(B) = 0.25$, $V(C) = 0.75$. Information moves back one state per episode.

**Now you, with some steps given.** Continue the worked chain for a third episode from $V = (0, 0.25, 0.75)$ with the same $\alpha = 0.5$ and $\gamma = 1$. Give the values afterwards and the true values the method is converging to.

1. A: $\delta = V(B) - V(A) = 0.25$, so $V(A) = 0.125$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how temporal-difference learning differs from Monte Carlo estimation and from dynamic programming, and what distinguishes Sarsa from Q-learning.

Sit it: `make sit UNIT=QNT-801/sutton_barto/u03`
