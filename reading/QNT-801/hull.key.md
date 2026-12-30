# Options, Futures, and Other Derivatives: Answer Key

`QNT-801` · [assignment sheets](hull.md) · [test forms](hull.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Itô's lemma, geometric Brownian motion and the Black-Scholes-Merton price

**Opening questions**

1. Over a short time $dt$ the squared increment $(dW)^2$ is of order $dt$, not smaller, so the second-order term of the Taylor expansion survives. Itô's lemma adds $\frac{1}{2} b^2 \frac{\partial^2 G}{\partial x^2} dt$ for a process with diffusion coefficient $b$.
2. $N(d_2)$ is the risk-neutral probability that the option finishes in the money. $S_0 N(d_1)$ is the present value of receiving the stock if it finishes in the money; $N(d_1)$ is also the delta of the call.

**The steps left to you**

1. Look up $N(d_1)$ and $N(d_2)$ and evaluate $c = S_0 N(d_1) - K e^{-rT} N(d_2)$.
2. Get the put from put-call parity, $p = c - S_0 + K e^{-rT}$.

Answer: $N(d_1) = 0.4141$, $N(d_2) = 0.3568$, $K e^{-rT} = 41.791$. Call $= 16.565 - 14.912 = 1.653$. Put $= 1.653 - 40 + 41.791 = 3.443$.

**Form A**

- **a1.** $G_S = \frac{1}{2}S^{-1/2}$, $G_{SS} = -\frac{1}{4}S^{-3/2}$. $dG = (\frac{\mu}{2} - \frac{\sigma^2}{8}) G dt + \frac{\sigma}{2} G dW$. Drift: $0.05 - 0.02 = 0.03$. $E[G_T]/G_0 = e^{0.03 \cdot 2} = e^{0.06} = 1.062$.
- **a2.** $d_1 = (\ln(50/52) + (0.04 + 0.03125)0.5)/(0.25\sqrt{0.5}) = -0.0203$, $d_2 = -0.1971$. $N(d_1) = 0.4919$, $N(d_2) = 0.4219$, $K e^{-rT} = 50.970$. Call $= 24.594 - 21.503 = 3.092$. Put $= 3.092 - 50 + 50.970 = 4.062$.

**Form B**

- **b1.** $G_S = 3S^2$, $G_{SS} = 6S$. $dG = (3\mu + 3\sigma^2) G dt + 3\sigma G dW$. Drift: $0.15 + 0.12 = 0.27$. $E[G_T]/G_0 = e^{0.27} = 1.310$.
- **b2.** $d_1 = (\ln(80/75) + (0.03 + 0.045)0.75)/(0.30\sqrt{0.75}) = 0.4649$, $d_2 = 0.2051$. $N(d_1) = 0.6790$, $N(d_2) = 0.5813$, $K e^{-rT} = 73.331$. Call $= 54.320 - 42.624 = 11.696$. Put $= 11.696 - 80 + 73.331 = 5.027$.

**Explanation: one point for each**

- The stock follows geometric Brownian motion; Itô's lemma gives $df = (f_t + \mu S f_S + \frac{1}{2}\sigma^2 S^2 f_{SS}) dt + \sigma S f_S dW$ for a derivative $f(S,t)$.
- A portfolio short one derivative and long $f_S$ shares has no $dW$ term, so it is riskless over $dt$.
- With no arbitrage a riskless portfolio earns the risk-free rate $r$ (continuous trading, no costs, constant $r$ and $\sigma$).
- Equating the two gives $f_t + r S f_S + \frac{1}{2}\sigma^2 S^2 f_{SS} = r f$.
- The drift $\mu$ has dropped out, so the price does not depend on risk preferences and can be computed as a discounted expectation with drift $r$.

## u02: Risk-neutral valuation, change of measure and Monte Carlo

**Opening questions**

1. The Brownian motion gains a drift: $W^Q_t = W_t + \lambda t$ with $\lambda = (\mu - r)/\sigma$ is a Brownian motion under the new measure (Girsanov). The volatility and the set of possible paths stay the same; only their probabilities change.
2. By a factor of 4, since the standard error is the sample standard deviation divided by $\sqrt{n}$. Fixing the seed makes the run repeat exactly; it does not make the estimate more accurate.

**The steps left to you**

1. Pick the risk-neutral probability $0.3565$.
2. Multiply by the payoff and by $e^{-rT}$.

Answer: $10 \cdot e^{-0.03} \cdot 0.3565 = 3.46$ EUR. The real-world probability $0.473$ would overprice it, because discounting at $r$ is only correct together with the risk-neutral probabilities.

**Form A**

- **a1.** $\lambda = 0.08/0.20 = 0.40$. Real world: $(\ln(50/55) + (0.10 - 0.02)2)/(0.20\sqrt{2}) = 0.2287$, probability $0.590$. Risk neutral: $(\ln(50/55) + (0.02 - 0.02)2)/(0.20\sqrt{2}) = -0.3370$, probability $0.368$. Price: $100 e^{-0.04} \cdot 0.3681 = 35.36$ EUR.
- **a2.** Standard error $15/\sqrt{2500} = 0.30$. Half-width $1.96 \cdot 0.30 = 0.588$. Paths for $0.10$: $(1.96 \cdot 15/0.10)^2 = 86436$. Two independent runs differ with standard deviation $\sqrt{2} \cdot 0.30 = 0.424$, which is the scale a tolerance across seeds must be set against; with the same seed the difference is zero.

**Form B**

- **b1.** $\lambda = 0.05/0.25 = 0.20$. Real world: $(\ln(200/180) + (0.09 - 0.03125)0.5)/(0.25\sqrt{0.5}) = 0.7622$, probability $0.777$. Risk neutral: $(\ln(200/180) + (0.04 - 0.03125)0.5)/(0.25\sqrt{0.5}) = 0.6208$, probability $0.733$. Price: $50 e^{-0.02} \cdot 0.7326 = 35.91$ EUR.
- **b2.** Standard error $20/\sqrt{6400} = 0.25$. Half-width $1.96 \cdot 0.25 = 0.49$. Paths for $0.10$: $(1.96 \cdot 20/0.10)^2 = 153664$. Two independent runs differ with standard deviation $\sqrt{2} \cdot 0.25 = 0.354$; with the same seed the difference is zero.

**Explanation: one point for each**

- Under the real-world measure $dS = \mu S dt + \sigma S dW$; define $\lambda = (\mu - r)/\sigma$, the market price of risk.
- Girsanov: under the measure $Q$ with density $dQ/dP = \exp(-\lambda W_T - \frac{1}{2}\lambda^2 T)$, the process $W^Q_t = W_t + \lambda t$ is a Brownian motion.
- Rewriting gives $dS = r S dt + \sigma S dW^Q$: the drift becomes $r$, the volatility is unchanged.
- Under $Q$ the discounted stock price $e^{-rt}S_t$ is a martingale, and so is the discounted value of any self-financing hedge.
- Hence the price of a replicable payoff is $e^{-rT}E^Q[payoff]$; real-world probabilities and $\mu$ do not enter.
