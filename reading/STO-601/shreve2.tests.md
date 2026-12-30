# Stochastic Calculus for Finance II: Continuous-Time Models: Test Forms

`STO-601` · [assignment sheets](shreve2.md) · [answer key](shreve2.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Brownian motion, quadratic variation and martingales

`STO-601/shreve2/u01`

**Form A**

- **a1.** Find the constant $c$ that makes $e^{2W_t - ct}$ a martingale. Use it to find $E[e^{2W_3} | F_1]$ when $W_1 = 0.5$.
- **a2.** Use the reflection principle to find the probability that a standard Brownian motion reaches the level 3 at some time in $[0, 4]$. Normal tables are allowed.

**Form B**

- **b1.** Show that $W_t^3 - 3tW_t$ is a martingale and use it to find $E[W_5^3 | F_2]$ when $W_2 = 1$.
- **b2.** Find the probability that a standard Brownian motion falls to the level $-6$ at some time in $[0, 9]$, and the probability that it first does so after time 9. Normal tables are allowed.

**Explain (both forms).** Explain what quadratic variation measures and why it makes Brownian motion different from every path of ordinary calculus.

## u02: The Itô integral and Itô's formula

`STO-601/shreve2/u02`

**Form A**

- **a1.** Use Itô's formula on $W_t^4$ to find $E[W_t^4]$ for every $t$, and give its value at $t = 2$.
- **a2.** What is the distribution of $\int_0^2 t^2 dW_t$? Find the probability that it exceeds 4. Normal tables are allowed.

**Form B**

- **b1.** Find $d(W_t^3)$, and find the mean and the variance of $\int_0^2 W_t^2 dW_t$.
- **b2.** What is the distribution of $\int_0^1 (1-t) dW_t$? Find the probability that it is below $-1$. Normal tables are allowed.

**Explain (both forms).** Derive Itô's formula for a smooth function of time and Brownian motion, and say where ordinary calculus would have stopped.

## u03: Change of measure and risk-neutral pricing

`STO-601/shreve2/u03`

**Form A**

- **a1.** A stock follows geometric Brownian motion with $S_0 = 10$ and $\sigma = 0.30$; $r = 0.02$. Price the payoff $S_T^2$ at $T = 1$ by risk-neutral expectation.
- **a2.** With $S_0 = 50$, $\sigma = 0.20$ and $r = 0.05$, a contract pays $ln(S_T/S_0)$ at $T = 2$. Find its price today and the number of shares that hedge it today.

**Form B**

- **b1.** A stock follows geometric Brownian motion with $S_0 = 20$ and $\sigma = 0.25$; $r = 0.04$. Price the payoff $1/S_T$ at $T = 1$ by risk-neutral expectation.
- **b2.** Take $\theta = 0.3$ and $T = 9$. Write the density $Z = dQ/dP$ under which $W_t + \theta t$ is a Brownian motion, find $Q(W_9 > 0)$, and find $E^P[Z^2]$. Normal tables are allowed.

**Explain (both forms).** Explain why a derivative can be priced as a discounted expectation although nobody believes the probabilities being used.

## u04: Stochastic differential equations and their partial differential equations

`STO-601/shreve2/u04`

**Form A**

- **a1.** Solve $dX = 0.5(1 - X) dt + 0.4 dW$ with $X_0 = 2$. Give the mean and the variance of $X_2$ and the probability that $X_2 < 1$. Normal tables are allowed.
- **a2.** Use Feynman-Kac to solve $u_t + 2u_{xx} - 0.1u = 0$ with $u(1,x) = x^2$. Give $u(0,3)$.

**Form B**

- **b1.** Solve $dX = -X dt + 0.6 dW$ with $X_0 = 1$. Give the mean and the variance of $X_1$ and the probability that $X_1 > 1$. Normal tables are allowed.
- **b2.** Use Feynman-Kac to solve $u_t + \frac{1}{2}u_{xx} - 0.1u = 0$ with $u(2,x) = e^x$. Give $u(0,0)$.

**Explain (both forms).** Explain the bridge between a stochastic differential equation and a partial differential equation, and when each side is the better tool.

## u05: Barriers, maxima and path-dependent claims

`STO-601/shreve2/u05`

**Form A**

- **a1.** A stock at 80 has volatility 0.30 and $r = 0.045$. A contract pays 1 EUR at the end of one year if the stock has touched 100 by then. Show that the logarithm of the price has no risk-neutral drift, and price the contract. Normal tables are allowed.
- **a2.** A plain call costs 10.45 and the down-and-out call on the same terms costs 7.80. Find the arbitrage-free price of the down-and-in call. The market quotes it at 3.10: state the trade that locks in a profit and its size.

**Form B**

- **b1.** A stock at 60 has volatility 0.20 and $r = 0.02$. A contract pays 1 EUR at the end of four years if the stock has touched 45 by then. Show that the logarithm of the price has no risk-neutral drift, and price the contract. Normal tables are allowed.
- **b2.** A plain put costs 6.20 and the up-and-out put on the same terms costs 4.90. Find the arbitrage-free price of the up-and-in put. The market quotes it at 1.00: state the trade that locks in a profit and its size.

**Explain (both forms).** Explain how the reflection principle prices a claim on the maximum, and how a drift is dealt with.
