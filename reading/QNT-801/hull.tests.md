# Options, Futures, and Other Derivatives: Test Forms

`QNT-801` · [assignment sheets](hull.md) · [answer key](hull.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Itô's lemma, geometric Brownian motion and the Black-Scholes-Merton price

`QNT-801/hull/u01`

**Form A**

- **a1.** A stock follows $dS = \mu S dt + \sigma S dW$ with $\mu = 0.10$ and $\sigma = 0.40$. Apply Itô's lemma to $G = \sqrt{S}$, state the process $G$ follows, and compute $E[\sqrt{S_T}]/\sqrt{S_0}$ for $T = 2$.
- **a2.** Price a European call and the matching put on a stock that pays no dividend, with $S_0 = 50$, $K = 52$, $r = 0.04$, $\sigma = 0.25$ and $T = 0.5$ years. Show $d_1$, $d_2$ and both prices. A calculator with the standard normal distribution function is allowed.

**Form B**

- **b1.** A stock follows $dS = \mu S dt + \sigma S dW$ with $\mu = 0.05$ and $\sigma = 0.20$. Apply Itô's lemma to $G = S^3$, state the process $G$ follows, and compute $E[S_T^3]/S_0^3$ for $T = 1$.
- **b2.** Price a European put and the matching call on a stock that pays no dividend, with $S_0 = 80$, $K = 75$, $r = 0.03$, $\sigma = 0.30$ and $T = 0.75$ years. Show $d_1$, $d_2$ and both prices. A calculator with the standard normal distribution function is allowed.

**Explain (both forms).** Derive the Black-Scholes-Merton differential equation from Itô's lemma and a hedged portfolio, stating each assumption as you use it.

## u02: Risk-neutral valuation, change of measure and Monte Carlo

`QNT-801/hull/u02`

**Form A**

- **a1.** A stock has $S_0 = 50$, real-world drift $\mu = 0.10$, volatility $\sigma = 0.20$, and $r = 0.02$. Compute the market price of risk, the probability that $S_T > 55$ at $T = 2$ under each of the two measures, and the price of a digital call paying 100 EUR in that event. A calculator with the standard normal distribution function is allowed.
- **a2.** A Monte Carlo pricer with a fixed seed uses $n = 2500$ paths and reports a discounted payoff with sample standard deviation $15$. Give the standard error, the half-width of a 95 percent confidence interval, the number of paths needed for a half-width of $0.10$, and the standard deviation of the difference between two runs of 2500 paths with different seeds.

**Form B**

- **b1.** A stock has $S_0 = 200$, real-world drift $\mu = 0.09$, volatility $\sigma = 0.25$, and $r = 0.04$. Compute the market price of risk, the probability that $S_T > 180$ at $T = 0.5$ under each of the two measures, and the price of a digital call paying 50 EUR in that event. A calculator with the standard normal distribution function is allowed.
- **b2.** A Monte Carlo pricer with a fixed seed uses $n = 6400$ paths and reports a discounted payoff with sample standard deviation $20$. Give the standard error, the half-width of a 95 percent confidence interval, the number of paths needed for a half-width of $0.10$, and the standard deviation of the difference between two runs of 6400 paths with different seeds.

**Explain (both forms).** Explain Girsanov's change of measure for a stock under geometric Brownian motion and why it justifies pricing by a discounted risk-neutral expectation.
