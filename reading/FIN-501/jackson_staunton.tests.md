# Advanced Modelling in Finance using Excel and VBA: Test Forms

`FIN-501` · [assignment sheets](jackson_staunton.md) · [answer key](jackson_staunton.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Portfolio mean and variance, beta and value at risk

`FIN-501/jackson_staunton/u01`

**Form A**

- **a1.** Three assets have weights 0.5, 0.3, 0.2 and expected returns 8%, 6%, 4%. The covariance matrix has variances 0.04, 0.0225, 0.01 on the diagonal and covariances 0.006 (assets 1 and 2), 0.004 (1 and 3), 0.003 (2 and 3). Give the portfolio expected return, the vector of the matrix times the weights, the variance and the volatility (percent to two decimals).
- **a2.** A share has covariance 0.027 with the market; the market variance is 0.0225. The risk-free rate is 3% and the market risk premium 5%. Give the beta and the expected return under the capital asset pricing model. Then, for a position of 2000000 EUR with annual volatility 24%, 250 trading days and zero mean, give the 10-day value at risk at 99% using `NORM.S.INV(0.99)`, to the nearest EUR.

**Form B**

- **b1.** Three assets have weights 0.2, 0.5, 0.3 and expected returns 10%, 7%, 5%. The covariance matrix has variances 0.0625, 0.0324, 0.0144 on the diagonal and covariances 0.01 (assets 1 and 2), 0.005 (1 and 3), 0.0036 (2 and 3). Give the portfolio expected return, the vector of the matrix times the weights, the variance and the volatility (percent to two decimals).
- **b2.** A share has covariance 0.018 with the market; the market variance is 0.03. The risk-free rate is 2% and the market risk premium 6%. Give the beta and the expected return under the capital asset pricing model. Then, for a position of 5000000 EUR with annual volatility 18%, 250 trading days and zero mean, give the one-day value at risk at 95% using `NORM.S.INV(0.95)`, to the nearest EUR.

**Explain (both forms).** Explain how portfolio risk is computed from weights and a covariance matrix on a worksheet, and how beta and a normal value at risk follow from the same inputs.

## u02: Binomial trees, Black-Scholes and put-call parity

`FIN-501/jackson_staunton/u02`

**Form A**

- **a1.** Price a European call and put with the Black-Scholes formula: share price 100, strike 105, continuously compounded rate 4%, volatility 25%, maturity 0.5 years, no dividend. Give $d_1$ and $d_2$ to four decimals, both prices to two decimals, the call delta, and the value of the parity check cell. Name the worksheet function used for the normal probabilities.
- **a2.** Price an American put and the matching European put by a two-step Cox, Ross and Rubinstein tree: share price 50, strike 55, volatility 30%, continuously compounded rate 5%, maturity 1 year. Give $u$, $d$, $p$ and both prices to four decimals, and say at which node early exercise happens.

**Form B**

- **b1.** Price a European call and put with the Black-Scholes formula: share price 60, strike 55, continuously compounded rate 3%, volatility 35%, maturity 0.75 years, no dividend. Give $d_1$ and $d_2$ to four decimals, both prices to two decimals, the put delta, and the value of the parity check cell. Name the worksheet function used for the normal probabilities.
- **b2.** Price an American put and the matching European put by a two-step Cox, Ross and Rubinstein tree: share price 80, strike 85, volatility 25%, continuously compounded rate 6%, maturity 0.5 years. Give $u$, $d$, $p$ and both prices to four decimals, and say at which node early exercise happens.

**Explain (both forms).** Explain how a binomial tree prices an option and how it relates to the Black-Scholes formula, including the checks you would show at the end of the options build.
