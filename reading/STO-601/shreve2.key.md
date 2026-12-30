# Stochastic Calculus for Finance II: Continuous-Time Models: Answer Key

`STO-601` · [assignment sheets](shreve2.md) · [test forms](shreve2.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Brownian motion, quadratic variation and martingales

**Opening questions**

1. $Cov(W_s, W_t) = s$, because $W_t = W_s + (W_t - W_s)$ and the increment is independent of $W_s$. The increment is normal with mean 0 and variance $t - s$.
2. $T$ for Brownian motion, with probability one. Zero for a continuously differentiable function. That difference is the whole reason Itô calculus has an extra term.

**The steps left to you**

1. Put in $W_2 = -1$.
2. Use $Cov(W_s, W_t) = s$ and divide by both standard deviations.

Answer: $E[W_5^2 | F_2] = 4$. Correlation: $2/\sqrt{2 \cdot 18} = \frac{1}{3}$.

**Form A**

- **a1.** $E[e^{2(W_t - W_s)}] = e^{2(t-s)}$, so $c = 2$. Then $E[e^{2W_3} | F_1] = e^{2W_1 + 2 \cdot 2} = e^{5} = 148.4$.
- **a2.** $P(max_{t \le 4} W_t \ge 3) = 2P(W_4 \ge 3) = 2(1 - \Phi(1.5)) = 0.1336$.

**Form B**

- **b1.** Expand $(W_s + D)^3$ with $D$ normal, mean 0, variance $t-s$: $E[W_t^3 | F_s] = W_s^3 + 3(t-s)W_s$, and subtracting $3tW_s$ leaves $W_s^3 - 3sW_s$. Hence $E[W_5^3 | F_2] = 1 + 3 \cdot 3 \cdot 1 = 10$.
- **b2.** By symmetry and reflection, $2\Phi(-6/3) = 2\Phi(-2) = 0.0455$. After time 9: $1 - 0.0455 = 0.9545$.

**Explanation: one point for each**

- Quadratic variation is the limit of the sum of squared increments as the partition is refined.
- For a smooth function each squared increment is of order the step squared, so the sum tends to zero.
- For Brownian motion each squared increment has mean equal to the step length, so the sum tends to the elapsed time.
- The variance of that sum tends to zero, so the limit is a constant and not a random quantity.
- Consequently Brownian paths are nowhere differentiable, and second-order terms survive in a Taylor expansion.

## u02: The Itô integral and Itô's formula

**Opening questions**

1. For a square-integrable adapted integrand, $E[\int_0^T H_t dW_t] = 0$ and, by Itô's isometry, the variance is $E[\int_0^T H_t^2 dt]$.
2. So that the position is chosen before the next increment is seen. That keeps the integral a martingale; in trading terms, no one trades on a price that has not happened yet.

**The steps left to you**

1. Put the three derivatives into Itô's formula.
2. Take expectations; the $dW$ part vanishes.

Answer: $d(tW_t^2) = (W_t^2 + t) dt + 2tW_t dW_t$. $E[TW_T^2] = \int_0^T 2t dt = T^2$.

**Form A**

- **a1.** $d(W^4) = 4W^3 dW + 6W^2 dt$. Taking expectations, $E[W_t^4] = 6\int_0^t s ds = 3t^2$, which is 12 at $t = 2$.
- **a2.** The integrand is deterministic, so the integral is normal with mean 0 and variance $\int_0^2 t^4 dt = 6.4$. $P = 1 - \Phi(4/2.530) = 1 - \Phi(1.581) = 0.0569$.

**Form B**

- **b1.** $d(W^3) = 3W^2 dW + 3W dt$. The integral has mean 0 and, by isometry, variance $\int_0^2 3t^2 dt = 8$.
- **b2.** Normal with mean 0 and variance $\int_0^1 (1-t)^2 dt = \frac{1}{3}$. $P = \Phi(-\sqrt{3}) = \Phi(-1.732) = 0.0416$.

**Explanation: one point for each**

- Split the interval and Taylor-expand the function over each small step to second order.
- The terms in $dt$ and $dW$ give the ordinary chain rule.
- The squared increments of $W$ add up to elapsed time, so $dW dW = dt$ and the term $\frac{1}{2} f_{xx} dt$ survives.
- The terms in $dt dt$ and $dt dW$ vanish as the partition is refined.
- Result: $df = (f_t + \frac{1}{2} f_{xx}) dt + f_x dW$; ordinary calculus stops at first order and misses the $f_{xx}$ term.

## u03: Change of measure and risk-neutral pricing

**Opening questions**

1. $Z$ must be non-negative (positive for the two measures to agree on which events are impossible) and have $E[Z] = 1$.
2. The discounted price of every traded asset, for a stock that pays no dividend $e^{-rt} S_t$. Under that measure the stock itself drifts at the risk-free rate $r$, whatever its real-world drift.

**The steps left to you**

1. Work out the two means.
2. Divide each by 0.20 and look up $\Phi$.

Answer: $\theta = 0.40$. Real world: $\Phi(0.45) = 0.674$. Risk neutral: $\Phi(0.05) = 0.520$.

**Form A**

- **a1.** Under $Q$, $E[S_T^2] = S_0^2 e^{(2r + \sigma^2)T}$. Discounting gives $S_0^2 e^{(r + \sigma^2)T} = 100 e^{0.11} = 111.63$.
- **a2.** $V(t,S) = e^{-r(T-t)}(ln(S/S_0) + (r - \sigma^2/2)(T-t))$. Today: $e^{-0.1} \cdot 0.03 \cdot 2 = 0.0543$. Hedge: $V_S = e^{-0.1}/50 = 0.0181$ shares.

**Form B**

- **b1.** Under $Q$, $E[S_T^{-1}] = S_0^{-1} e^{(-r + \sigma^2)T}$. Discounting gives $0.05 e^{-0.08 + 0.0625} = 0.05 e^{-0.0175} = 0.0491$.
- **b2.** $Z = e^{-0.3W_9 - 0.405}$. Under $Q$, $W_9$ is normal with mean $-2.7$ and standard deviation 3, so $Q(W_9 > 0) = 1 - \Phi(0.9) = 0.1841$. $E^P[Z^2] = e^{\theta^2 T} = e^{0.81} = 2.248$.

**Explanation: one point for each**

- Girsanov's theorem changes the drift of the Brownian motion and leaves its volatility alone.
- The new measure is chosen so that every discounted asset price is a martingale.
- Martingale representation says any payoff in the model can be written as a starting value plus an integral against the driving Brownian motion.
- That integral is a trading strategy, so the payoff can be replicated, and its price must be the cost of the replication.
- The discounted expectation computes that cost; the measure is a device for it and makes no forecast.

## u04: Stochastic differential equations and their partial differential equations

**Opening questions**

1. Given the present value, the past adds nothing to the forecast. A price is then a function of time and the current state alone, so it can satisfy a partial differential equation.
2. $u$ solves $u_t + a u_x + \frac{1}{2} b^2 u_{xx} = 0$ with $u(T,x) = h(x)$. Discounting at $r$ puts $ru$ on the right-hand side.

**The steps left to you**

1. Solve $e^{-0.5t} = \frac{1}{2}$.
2. Let $t$ grow without bound in the variance.

Answer: Half-life $2 ln 2 = 1.386$. Long-run standard deviation $\sqrt{0.01} = 0.1$.

**Form A**

- **a1.** $X_t = 1 + e^{-0.5t} + 0.4\int_0^t e^{-0.5(t-s)} dW_s$. Mean $1 + e^{-1} = 1.368$; variance $0.16(1 - e^{-2}) = 0.1383$. $P = \Phi(-0.3679/0.3719) = \Phi(-0.989) = 0.161$.
- **a2.** Here $\frac{1}{2}\sigma^2 = 2$, so $\sigma = 2$ and $u(t,x) = e^{-0.1(1-t)}(x^2 + 4(1-t))$. $u(0,3) = 13e^{-0.1} = 11.76$.

**Form B**

- **b1.** $X_t = e^{-t} + 0.6\int_0^t e^{-(t-s)} dW_s$. Mean $e^{-1} = 0.3679$; variance $0.18(1 - e^{-2}) = 0.1556$. $P = 1 - \Phi(0.6321/0.3945) = 1 - \Phi(1.602) = 0.0545$.
- **b2.** $u(t,x) = e^{-0.1(2-t)} E[e^{x + W_{2-t}}] = e^{x + 0.4(2-t)}$. $u(0,0) = e^{0.8} = 2.226$.

**Explanation: one point for each**

- Define the function as a conditional expectation of a payoff given the current state; the Markov property makes that a function of time and state.
- As a process in time, that conditional expectation (discounted if needed) is a martingale.
- Apply Itô's formula and set the drift to zero: what remains is the partial differential equation, with the payoff as its terminal condition.
- The equation is solved well on a grid when there are few state variables or early exercise.
- Simulation of the stochastic equation wins when there are many state variables or the payoff depends on the path.

## u05: Barriers, maxima and path-dependent claims

**Opening questions**

1. The plain call: whatever the path does, exactly one of the two is alive at expiry. So the knock-in price is the plain price minus the knock-out price.
2. Averaging damps the variation of the underlying, so the effective volatility is lower and there is less chance of a large payoff.

**The steps left to you**

1. Turn the barrier into a number of standard deviations.
2. Reflect, then discount for three months.

Answer: $|ln(0.8)|/0.20 = 1.1157$; probability $2\Phi(-1.1157) = 0.2645$; price $0.2645 e^{-0.02} = 0.259$ EUR.

**Form A**

- **a1.** $0.045 - 0.09/2 = 0$. Distance $ln(1.25)/0.30 = 0.7438$. Probability $2(1 - \Phi(0.7438)) = 0.4570$; price $0.4570 e^{-0.045} = 0.437$ EUR.
- **a2.** Down-and-in: $10.45 - 7.80 = 2.65$. Buy the plain call and sell both barrier calls: receive $3.10 + 7.80 = 10.90$, pay 10.45, keep 0.45 now. At expiry the positions cancel on every path.

**Form B**

- **b1.** $0.02 - 0.04/2 = 0$. Distance $|ln(0.75)|/0.40 = 0.7192$. Probability $2\Phi(-0.7192) = 0.4720$; price $0.4720 e^{-0.08} = 0.436$ EUR.
- **b2.** Up-and-in: $6.20 - 4.90 = 1.30$. Buy both barrier puts for $1.00 + 4.90 = 5.90$ and sell the plain put for 6.20, keeping 0.30 now. At expiry the positions cancel on every path.

**Explanation: one point for each**

- For a driftless Brownian motion, each path that crosses a level and ends below it has a mirror image that ends above it with the same probability.
- So the chance of reaching a level by a given time is twice the chance of ending above it.
- That gives the distribution of the maximum, and jointly with the end point it gives knock-out prices.
- With a drift the mirror image is no longer equally likely; Girsanov's theorem moves to a measure with no drift, and the density is carried along as a weight.
- The result assumes continuous monitoring; a barrier checked once a day is crossed less often.
