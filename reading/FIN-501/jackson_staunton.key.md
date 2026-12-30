# Advanced Modelling in Finance using Excel and VBA: Answer Key

`FIN-501` · [assignment sheets](jackson_staunton.md) · [test forms](jackson_staunton.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Portfolio mean and variance, beta and value at risk

**Opening questions**

1. For every correlation below 1. Portfolio variance is $0.25 \sigma^2 + 0.25 \sigma^2 + 0.5 \rho \sigma^2 = 0.5 \sigma^2 (1 + \rho)$, which is below $\sigma^2$ whenever $\rho < 1$.
2. `MMULT` and `TRANSPOSE`: the transposed weight vector times the matrix times the weight vector, written as `MMULT(TRANSPOSE(w), MMULT(V, w))`. `SUMPRODUCT` of the weights with `MMULT(V, w)` gives the same number.

**The steps left to you**

1. Evaluate the weight of asset 1 and take the rest in asset 2.
2. Put the weights into the two-asset variance formula.
3. Take the square root.

Answer: Weights 75% and 25%. Variance 0.03375, volatility 18.37%.

**Form A**

- **a1.** Expected return 6.60%. Matrix times weights: 0.0226, 0.01035, 0.0049. Variance $0.5 \times 0.0226 + 0.3 \times 0.01035 + 0.2 \times 0.0049 = 0.015385$. Volatility 12.40%.
- **a2.** Beta $0.027 / 0.0225 = 1.2$. Expected return $3 + 1.2 \times 5 = 9$ percent. Ten-day volatility $0.24 \times \sqrt{10/250} = 0.048$, or 96000 EUR. The quantile is 2.3263, so value at risk is 223329 EUR.

**Form B**

- **b1.** Expected return 7.00%. Matrix times weights: 0.019, 0.01928, 0.00712. Variance $0.2 \times 0.019 + 0.5 \times 0.01928 + 0.3 \times 0.00712 = 0.015576$. Volatility 12.48%.
- **b2.** Beta $0.018 / 0.03 = 0.6$. Expected return $2 + 0.6 \times 6 = 5.6$ percent. One-day volatility $0.18 / \sqrt{250} = 0.011384$, or 56921 EUR. The quantile is 1.6449, so value at risk is 93627 EUR.

**Explanation: one point for each**

- Portfolio expected return is the weighted sum of asset returns; variance is the weights times the covariance matrix times the weights.
- Off-diagonal covariances count twice, which is why diversification depends on correlation and not only on the single volatilities.
- On the sheet this is `MMULT` with `TRANSPOSE` over a weights column and a matrix block, with weights checked to sum to one.
- Beta is the covariance of the asset with the market divided by the market variance; the capital asset pricing model prices only that part of the risk.
- Normal value at risk is position value times volatility scaled by the square root of time times the normal quantile for the confidence level.

## u02: Binomial trees, Black-Scholes and put-call parity

**Opening questions**

1. The risk-neutral probability $p = (e^{r \Delta t} - d)/(u - d)$. The option can be replicated by a position in the share and cash, so its price is the cost of that hedge whatever the true probability is; pricing with $p$ and discounting at the risk-free rate gives the same number.
2. $C - P = S - K e^{-rT}$. The audit cell is call less put less share price plus the discounted strike, and it must read zero.

**The steps left to you**

1. Discount the expected payoff at each of the two middle nodes with the factor $e^{-0.01}$.
2. Discount the expectation of those two values once more to today.
3. No early exercise test is needed for a European option.

Answer: Middle nodes 0.9981 (up) and 8.4472 (down). Put price 4.7055.

**Form A**

- **a1.** $d_1 = -0.0745$, $d_2 = -0.2513$. With `NORM.S.DIST(x, TRUE)`: $N(d_1) = 0.4703$, $N(d_2) = 0.4008$. Call 5.78, put 8.70. Call delta 0.4703. Parity: $5.7799 - 8.7008 - 100 + 105 e^{-0.02} = 0$.
- **a2.** $u = 1.2363$, $d = 0.8089$, $p = 0.5064$, discount factor per step 0.9753. Terminal payoffs 0, 5, 22.2874. Up node 2.4071. Down node (share at 40.4429): continuation 13.1992, exercise 14.5571. European put 7.5432. American put 8.1970, with early exercise at the down node after one step.

**Form B**

- **b1.** $d_1 = 0.5128$, $d_2 = 0.2097$. With `NORM.S.DIST(x, TRUE)`: $N(d_1) = 0.6960$, $N(d_2) = 0.5831$. Call 10.40, put 4.18. Put delta $N(d_1) - 1 = -0.3040$. Parity: $10.4032 - 4.1795 - 60 + 55 e^{-0.0225} = 0$.
- **b2.** $u = 1.1331$, $d = 0.8825$, $p = 0.5291$, discount factor per step 0.9851. Terminal payoffs 0, 5, 22.6959. Up node 2.3195. Down node (share at 70.5998): continuation 13.1348, exercise 14.4002. European put 7.3022. American put 7.8893, with early exercise at the down node after one step.

**Explanation: one point for each**

- Each step the share moves up by $u = e^{\sigma \sqrt{\Delta t}}$ or down by $d = 1/u$; the risk-neutral probability makes the share earn the risk-free rate.
- The option is valued backwards from the payoffs: discounted risk-neutral expectation at each node.
- An American option takes the larger of continuation value and immediate exercise at every node; a European option does not test.
- As the number of steps grows the European tree price converges to the Black-Scholes price, which uses the normal distribution function at $d_1$ and $d_2$.
- Audit checks: put-call parity residual is zero, the tree price is within tolerance of the closed form, and the American price is not below the European price.
