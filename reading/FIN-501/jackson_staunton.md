# Advanced Modelling in Finance using Excel and VBA: Assignment Sheets

`FIN-501` · Mary Jackson and Mike Staunton · John Wiley and Sons, 2001, first edition · [course reading page](README.md) · [test forms](jackson_staunton.tests.md) · [answer key](jackson_staunton.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Portfolio mean and variance, beta and value at risk

`FIN-501/jackson_staunton/u01` · read: Section 2.13 (matrix algebra and related functions), Chapter 6 (portfolio optimisation, sections 6.1 to 6.3 and 6.6 to 6.9), Chapter 7 (asset pricing, sections 7.1 to 7.5) · 3 hours

**Before reading, attempt these two questions.**

1. Two assets have the same volatility of 20%. For which correlations is a 50/50 portfolio of the two less volatile than 20%, and why?
2. Weights are in a column of three cells and the covariance matrix is a three by three block. Which worksheet functions give the portfolio variance in one cell, and in what order are they applied?

**Worked example.** A portfolio holds 60% in asset 1 (volatility 20%) and 40% in asset 2 (volatility 30%). The correlation is 0.25. Compute the portfolio variance and volatility.

1. Covariance is $0.25 \times 0.20 \times 0.30 = 0.015$.
2. Variance is $w_1^2 \sigma_1^2 + w_2^2 \sigma_2^2 + 2 w_1 w_2 \sigma_{12}$.
3. That is $0.36 \times 0.04 + 0.16 \times 0.09 + 2 \times 0.6 \times 0.4 \times 0.015 = 0.0144 + 0.0144 + 0.0072 = 0.036$.
4. Volatility is $\sqrt{0.036} = 0.1897$.

Answer: Variance 0.036, volatility 18.97%.

**Now you, with some steps given.** For the same two assets (volatilities 20% and 30%, correlation 0.25) find the weights of the minimum variance portfolio and its volatility.

1. The weight of asset 1 is $w_1 = (\sigma_2^2 - \sigma_{12}) / (\sigma_1^2 + \sigma_2^2 - 2 \sigma_{12})$ with $\sigma_{12} = 0.015$.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how portfolio risk is computed from weights and a covariance matrix on a worksheet, and how beta and a normal value at risk follow from the same inputs.

Sit it: `make sit UNIT=FIN-501/jackson_staunton/u01`

<a id="u02"></a>

## u02: Binomial trees, Black-Scholes and put-call parity

`FIN-501/jackson_staunton/u02` · read: Chapter 9 (sections 9.4 to 9.6 and 9.8), Chapter 10 (binomial trees, sections 10.4 and 10.9), Chapter 11 (Black-Scholes formula, sections 11.1, 11.2 and 11.4) · 3 hours

**Before reading, attempt these two questions.**

1. The probability that the share actually goes up does not appear in a binomial option price. What takes its place, and what argument justifies it?
2. State put-call parity for European options on a share that pays no dividend, with continuous compounding, and say how it becomes an audit check.

**Worked example.** A share costs 100 and moves in one year to 120 or 80. The continuously compounded risk-free rate is 5%. Price a one-year European call with strike 100 by risk-neutral valuation and confirm it with the hedge portfolio.

1. The risk-neutral probability is $p = (e^{0.05} - 0.8)/(1.2 - 0.8) = 0.6282$.
2. Payoffs are 20 in the up state and 0 in the down state.
3. The call is $e^{-0.05} \times 0.6282 \times 20 = 11.95$.
4. Hedge check: delta is $(20 - 0)/(120 - 80) = 0.5$. Half a share is worth 60 or 40; borrowing $40 e^{-0.05} = 38.05$ leaves 20 or 0.
5. The hedge costs $50 - 38.05 = 11.95$, the same price.

Answer: Call price 11.95, with risk-neutral probability 0.6282 and delta 0.5.

**Now you, with some steps given.** Price a European put by a two-step Cox, Ross and Rubinstein tree: share price 50, strike 52, volatility 30%, continuously compounded rate 4%, maturity 0.5 years. Give $u$, $d$, $p$ and the price to four decimals.

1. With $\Delta t = 0.25$: $u = e^{0.3 \sqrt{0.25}} = 1.1618$, $d = 1/u = 0.8607$, $p = (e^{0.01} - d)/(u - d) = 0.4959$.
2. Terminal share prices are 67.4929, 50 and 37.0409, so the put pays 0, 2 and 14.9591.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how a binomial tree prices an option and how it relates to the Black-Scholes formula, including the checks you would show at the end of the options build.

Sit it: `make sit UNIT=FIN-501/jackson_staunton/u02`
