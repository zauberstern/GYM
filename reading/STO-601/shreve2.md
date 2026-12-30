# Stochastic Calculus for Finance II: Continuous-Time Models: Assignment Sheets

`STO-601` · Steven E. Shreve · Springer, 2004, first edition · [course reading page](README.md) · [test forms](shreve2.tests.md) · [answer key](shreve2.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Brownian motion, quadratic variation and martingales

`STO-601/shreve2/u01` · read: Chapter 3 (Brownian motion): scaled random walks, the filtration, quadratic variation, the Markov property, first passage time and the reflection principle · 10 hours

The edition's own exercises: End-of-chapter exercises of Chapter 3

**Before reading, attempt these two questions.**

1. For a standard Brownian motion $W$ and times $s < t$, what are $Cov(W_s, W_t)$ and the distribution of $W_t - W_s$?
2. What is the quadratic variation over $[0, T]$ of a Brownian path, and of a continuously differentiable function?

**Worked example.** $W$ is a standard Brownian motion and $W_1 = 2$ has been observed. Find $E[W_3^2 | F_1]$. Then find the correlation of $W_1$ and $W_4$.

1. Write $W_3 = W_1 + (W_3 - W_1)$. The increment is independent of $F_1$, has mean 0 and variance 2.
2. So $E[W_3^2 | F_1] = W_1^2 + 2 = 6$. The same step shows that $W_t^2 - t$ is a martingale.
3. $Cov(W_1, W_4) = 1$ and the standard deviations are 1 and 2, so the correlation is $1/2$.

Answer: $E[W_3^2 | F_1] = 6$; correlation $\frac{1}{2}$.

**Now you, with some steps given.** Given $W_2 = -1$, find $E[W_5^2 | F_2]$. Then find the correlation of $W_2$ and $W_{18}$.

1. $W_t^2 - t$ is a martingale, so $E[W_5^2 | F_2] = W_2^2 + (5 - 2)$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain what quadratic variation measures and why it makes Brownian motion different from every path of ordinary calculus.

Sit it: `make sit UNIT=STO-601/shreve2/u01`

<a id="u02"></a>

## u02: The Itô integral and Itô's formula

`STO-601/shreve2/u02` · read: Chapter 4 (Stochastic calculus): the Itô integral for simple and general integrands, the Itô-Doeblin formula, multivariable calculus and the Black-Scholes-Merton equation · 10 hours

The edition's own exercises: End-of-chapter exercises of Chapter 4

**Before reading, attempt these two questions.**

1. State the two facts about an Itô integral that settle most exam questions: its mean and its variance.
2. Why is the integrand of an Itô integral taken at the left end of each interval?

**Worked example.** Evaluate $\int_0^T W_t dW_t$ and find its variance in two ways.

1. Apply Itô's formula to $f(x) = x^2$: $d(W_t^2) = 2W_t dW_t + dt$.
2. Integrate and rearrange: $\int_0^T W_t dW_t = (W_T^2 - T)/2$.
3. Isometry: the variance is $\int_0^T E[W_t^2] dt = \int_0^T t dt = T^2/2$.
4. Check: $Var(W_T^2)/4 = 2T^2/4 = T^2/2$.

Answer: $\frac{1}{2}(W_T^2 - T)$, with variance $\frac{T^2}{2}$.

**Now you, with some steps given.** Find $d(tW_t^2)$ and use it to find $E[T W_T^2]$.

1. With $f(t,x) = tx^2$: $f_t = x^2$, $f_x = 2tx$ and $f_{xx} = 2t$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Derive Itô's formula for a smooth function of time and Brownian motion, and say where ordinary calculus would have stopped.

Sit it: `make sit UNIT=STO-601/shreve2/u02`

<a id="u03"></a>

## u03: Change of measure and risk-neutral pricing

`STO-601/shreve2/u03` · read: Chapter 5 (Risk-neutral pricing): Girsanov's theorem, the risk-neutral measure, the martingale representation theorem and the fundamental theorems of asset pricing · 10 hours

The edition's own exercises: End-of-chapter exercises of Chapter 5

**Before reading, attempt these two questions.**

1. What must be true of a random variable $Z$ before it can define a new probability measure by $Q(A) = E[Z 1_A]$?
2. Which process must be a martingale under the risk-neutral measure, and what does that say about its drift?

**Worked example.** $W$ is a Brownian motion under $P$. Take $\theta = 0.5$ and $T = 4$. Write the density of the measure $Q$ under which $W_t + \theta t$ is a Brownian motion, and find $Q(W_4 > 0)$. Normal tables are allowed.

1. Girsanov: $dQ/dP = e^{-\theta W_T - \theta^2 T/2} = e^{-0.5 W_4 - 0.5}$.
2. Under $Q$, $W_4 = B_4 - 2$ with $B$ a $Q$-Brownian motion, so $W_4$ is normal with mean $-2$ and standard deviation 2.
3. $Q(W_4 > 0) = 1 - \Phi(1) = 0.1587$; under $P$ it was one half.

Answer: $dQ/dP = e^{-0.5W_4 - 0.5}$ and $Q(W_4 > 0) = 0.1587$.

**Now you, with some steps given.** A stock has real-world drift 0.11, volatility 0.20, and the risk-free rate is 0.03. Find the $\theta$ of Girsanov's theorem and the probability that the stock ends the year above its starting price under each measure. Normal tables are allowed.

1. $\theta = (\mu - r)/\sigma = 0.40$.
2. $ln(S_1/S_0)$ is normal with standard deviation 0.20 and mean equal to the drift minus 0.02.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why a derivative can be priced as a discounted expectation although nobody believes the probabilities being used.

Sit it: `make sit UNIT=STO-601/shreve2/u03`

<a id="u04"></a>

## u04: Stochastic differential equations and their partial differential equations

`STO-601/shreve2/u04` · read: Chapter 6 (Connections with partial differential equations): stochastic differential equations, the Markov property, the Feynman-Kac theorem and interest rate models · 10 hours

The edition's own exercises: End-of-chapter exercises of Chapter 6

**Before reading, attempt these two questions.**

1. What does it mean for the solution of a stochastic differential equation to be Markov, and why does pricing depend on it?
2. State the Feynman-Kac link for $dX = a dt + b dW$ and $u(t,x) = E[h(X_T) | X_t = x]$.

**Worked example.** An interest rate follows $dX = 2(0.05 - X) dt + 0.02 dW$ with $X_0 = 0.03$. Solve the equation and give the mean and the standard deviation of $X_1$.

1. Multiply by $e^{2t}$: $d(e^{2t} X) = 0.1 e^{2t} dt + 0.02 e^{2t} dW$.
2. Integrate: $X_t = 0.05 + (X_0 - 0.05)e^{-2t} + 0.02 \int_0^t e^{-2(t-s)} dW_s$.
3. Mean at 1: $0.05 - 0.02 e^{-2} = 0.0473$.
4. Variance by isometry: $0.0004 (1 - e^{-4})/4 = 0.0000982$, so the standard deviation is 0.0099.

Answer: Mean 0.0473 and standard deviation 0.0099; the distribution is normal.

**Now you, with some steps given.** For $dX = -0.5X dt + 0.1 dW$, find the time for the expected value to halve and the standard deviation in the long run.

1. $E[X_t] = X_0 e^{-0.5t}$ and $Var(X_t) = 0.01(1 - e^{-t})/1$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain the bridge between a stochastic differential equation and a partial differential equation, and when each side is the better tool.

Sit it: `make sit UNIT=STO-601/shreve2/u04`

<a id="u05"></a>

## u05: Barriers, maxima and path-dependent claims

`STO-601/shreve2/u05` · read: Chapter 7 (Exotic options): the maximum of Brownian motion with drift, knock-out barrier options, lookback options and Asian options · 10 hours

The edition's own exercises: End-of-chapter exercises of Chapter 7

**Before reading, attempt these two questions.**

1. An up-and-out call and an up-and-in call have the same strike, barrier and expiry. What is the value of holding both?
2. Why does the average price in an Asian option make it cheaper than the plain option on the same terms, as a rule?

**Worked example.** A stock at 100 has volatility 0.20 and the risk-free rate is 0.02, so the logarithm of the price has no drift under the risk-neutral measure. A contract pays 1 EUR at the end of one year if the stock has touched 120 by then. Price it. Normal tables are allowed.

1. Check the claim: the drift of $ln S$ is $r - \sigma^2/2 = 0.02 - 0.02 = 0$.
2. Touching 120 means that a Brownian motion reaches $ln(1.2)/0.20 = 0.9116$ within one year.
3. Reflection: probability $2(1 - \Phi(0.9116)) = 0.3620$.
4. Discount: $0.3620 e^{-0.02} = 0.3548$.

Answer: 0.355 EUR.

**Now you, with some steps given.** The same contract on a stock at 50 with volatility 0.40, risk-free rate 0.08, a barrier at 40 below the price and three months to run. Price it. Normal tables are allowed.

1. Again $r - \sigma^2/2 = 0$, and the standard deviation over three months is $0.40\sqrt{0.25} = 0.20$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how the reflection principle prices a claim on the maximum, and how a drift is dealt with.

Sit it: `make sit UNIT=STO-601/shreve2/u05`
