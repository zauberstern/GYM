# Options, Futures, and Other Derivatives: Assignment Sheets

`QNT-801` · John C. Hull · Pearson, 2018, tenth edition · [course reading page](README.md) · [test forms](hull.tests.md) · [answer key](hull.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Itô's lemma, geometric Brownian motion and the Black-Scholes-Merton price

`QNT-801/hull/u01` · read: Chapter 14 (Wiener processes and Itô's lemma) and Chapter 15 (the Black-Scholes-Merton model) · 5 hours

The edition's own exercises: End-of-chapter practice questions of Chapters 14 and 15

**Before reading, attempt these two questions.**

1. Why does the chain rule of ordinary calculus fail for a function of Brownian motion, and what extra term does Itô's lemma add?
2. In the Black-Scholes-Merton formula for a call, what do $N(d_2)$ and $S_0 N(d_1)$ stand for?

**Worked example.** A stock follows $dS = \mu S dt + \sigma S dW$ with $\mu = 0.08$ and $\sigma = 0.30$. Apply Itô's lemma to $G = S^2$, state the process $G$ follows, and compute $E[S_T^2]/S_0^2$ for $T = 0.5$.

1. Itô: $dG = (G_S \mu S + \frac{1}{2} G_{SS} \sigma^2 S^2) dt + G_S \sigma S dW$ with $G_S = 2S$ and $G_{SS} = 2$.
2. Substitute: $dG = (2\mu S^2 + \sigma^2 S^2) dt + 2\sigma S^2 dW = (2\mu + \sigma^2) G dt + 2\sigma G dW$.
3. So $G$ is a geometric Brownian motion with drift $2\mu + \sigma^2 = 0.16 + 0.09 = 0.25$, and $E[G_T] = G_0 e^{0.25 T}$.
4. For $T = 0.5$: $e^{0.125} = 1.133$.

Answer: $dG = (2\mu + \sigma^2) G dt + 2\sigma G dW$; $E[S_T^2]/S_0^2 = e^{0.125} = 1.133$.

**Now you, with some steps given.** Price a European call and the matching put on a stock that pays no dividend, with $S_0 = 40$, $K = 42$, $r = 0.02$, $\sigma = 0.30$ and $T = 0.25$ years. A calculator with the standard normal distribution function is allowed.

1. $d_1 = (\ln(S_0/K) + (r + \sigma^2/2)T)/(\sigma\sqrt{T}) = (-0.04879 + 0.01625)/0.15 = -0.2169$ and $d_2 = d_1 - 0.15 = -0.3669$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Derive the Black-Scholes-Merton differential equation from Itô's lemma and a hedged portfolio, stating each assumption as you use it.

Sit it: `make sit UNIT=QNT-801/hull/u01`

<a id="u02"></a>

## u02: Risk-neutral valuation, change of measure and Monte Carlo

`QNT-801/hull/u02` · read: Chapter 28 (martingales and measures: market price of risk, change of numeraire) with the Monte Carlo sections of Chapter 21 (basic numerical procedures) · 5 hours

The edition's own exercises: End-of-chapter practice questions of Chapters 21 and 28

**Before reading, attempt these two questions.**

1. Under the real-world measure a stock has drift $\mu$; under the risk-neutral measure it has drift $r$. What changes about the Brownian motion, and what stays the same?
2. A Monte Carlo price uses $n$ independent paths. By what factor must $n$ grow to halve the standard error, and does fixing the random seed change the standard error?

**Worked example.** A stock has $S_0 = 100$, real-world drift $\mu = 0.12$, volatility $\sigma = 0.30$, and the risk-free rate is $r = 0.03$. Compute the market price of risk and the probability that $S_T > 110$ at $T = 1$ under the real-world measure and under the risk-neutral measure. A calculator with the standard normal distribution function is allowed.

1. Market price of risk: $\lambda = (\mu - r)/\sigma = 0.09/0.30 = 0.30$.
2. Under a measure with drift $m$, $\ln S_T$ is normal with mean $\ln S_0 + (m - \sigma^2/2)T$ and standard deviation $\sigma\sqrt{T}$, so $P(S_T > K) = \Phi((\ln(S_0/K) + (m - \sigma^2/2)T)/(\sigma\sqrt{T}))$.
3. Real world: $(-0.09531 + 0.075)/0.30 = -0.0677$, $\Phi = 0.473$.
4. Risk neutral: $(-0.09531 - 0.015)/0.30 = -0.3677$, $\Phi = 0.357$. The two arguments differ by exactly $\lambda\sqrt{T} = 0.30$.

Answer: $\lambda = 0.30$; probability $0.473$ under the real-world measure and $0.357$ under the risk-neutral measure.

**Now you, with some steps given.** For the stock of the worked example, price a cash-or-nothing digital call that pays 10 EUR at $T = 1$ if $S_T > 110$. Say which of the two probabilities enters and why.

1. The price of any payoff is its expected value under the risk-neutral measure, discounted at $r$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain Girsanov's change of measure for a stock under geometric Brownian motion and why it justifies pricing by a discounted risk-neutral expectation.

Sit it: `make sit UNIT=QNT-801/hull/u02`
