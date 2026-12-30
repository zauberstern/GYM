# CFA Program Level I Curriculum: Answer Key

`FIN-502` · [assignment sheets](cfa_l1_curriculum.md) · [test forms](cfa_l1_curriculum.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Rates, returns and the time value of money

**Opening questions**

1. The annuity due. Every payment arrives one period earlier, so its present value is the ordinary annuity's present value times (1 + r).
2. The arithmetic mean is larger (they are equal only if every return is the same). The geometric mean is the compound rate actually earned.

**The steps left to you**

1. Find the ordinary annuity factor for six payments at the effective annual rate.
2. Multiply by (1 + rate) because the payments come at the start of each year, then by 2,500.

Answer: Ordinary annuity factor 4.5890; annuity due value EUR 12,418.12.

**Form A**

- **a1.** Monthly rate 0.40%. Balance after 120 deposits: 300 x ((1 + 0.0040)^120 - 1) / 0.0040 = USD 46,089.59. Left for 60 more months: USD 58,563.31. Marks: 1 for the monthly rate and period count, 2 for the annuity future value, 2 for the final balance.
- **a2.** Arithmetic mean 5.00%. Geometric: (1.20 x 0.90 x 1.05)^(1/3) - 1 = 4.28%. End value EUR 207.90. Money-weighted return is the rate r that solves 100 + 100/(1+r)^1 = 207.90/(1+r)^3, which is r = 1.56%. Marks: 1 arithmetic, 1 geometric, 1 end value, 2 money-weighted return.

**Form B**

- **b1.** Monthly rate 0.50%. Balance after 96 deposits: 450 x ((1 + 0.0050)^96 - 1) / 0.0050 = USD 55,272.84. Left for 84 more months: USD 84,035.15. Marks: 1 for the monthly rate and period count, 2 for the annuity future value, 2 for the final balance.
- **b2.** Arithmetic mean 6.67%. Geometric: (0.85 x 1.25 x 1.10)^(1/3) - 1 = 5.34%. End value EUR 563.75. Money-weighted return is the rate r that solves 200 + 300/(1+r)^2 = 563.75/(1+r)^3, which is r = 6.77%. Marks: 1 arithmetic, 1 geometric, 1 end value, 2 money-weighted return.

**Explanation: one point for each**

- The time-weighted return chains the sub-period returns, so the size and timing of deposits and withdrawals do not affect it.
- The money-weighted return is the internal rate of return of the investor's own cash flows, so periods with more money invested count for more.
- Adding money before a good period lifts the money-weighted return above the time-weighted one; adding before a bad period pulls it below.
- The manager does not control client cash flows, so the manager is judged on the time-weighted return.
- The money-weighted return answers a different question: what this investor earned on the money actually put in.

## u02: Estimation, hypothesis tests and simple regression

**Opening questions**

1. At 5% only. The null is rejected when the p-value is below the significance level; 0.03 is below 0.05 and above 0.01.
2. Type I: rejecting a true null. Type II: failing to reject a false null. Power is one minus the probability of a Type II error. A lower significance level makes rejection harder, so power falls.

**The steps left to you**

1. Compute the test statistic.
2. Compare its absolute value with 2.064 and state the decision.

Answer: t = -2.667; its absolute value exceeds 2.064, so reject H0.

**Form A**

- **a1.** Standard error 5.6/sqrt(49) = 0.8000. t = (8.4 - 10)/0.8000 = -2.000. At 1% the critical value is -2.407: do not reject H0. At 5% it is -1.677: reject H0. 95% interval: 8.4 +/- 2.011 x 0.8000 = 6.79% to 10.01%. Marks: 1 standard error, 1 statistic, 2 decisions, 1 interval.
- **a2.** t = (1.25 - 1)/0.20 = 1.250; |t| < 2.048, so do not reject the hypothesis that the slope is 1. R squared = 180/300 = 0.60. Mean squared error = 120/28 = 4.2857; F = 180/4.2857 = 42.00. Standard error of estimate = sqrt(4.2857) = 2.070. Marks: 2 slope test, 1 each for the other three.

**Form B**

- **b1.** Standard error 3.2/sqrt(64) = 0.4000. t = (0.9 - 0)/0.4000 = 2.250. At 1% the critical value is 2.387: do not reject H0. At 5% it is 1.669: reject H0. 95% interval: 0.9 +/- 1.998 x 0.4000 = 0.10% to 1.70%. Marks: 1 standard error, 1 statistic, 2 decisions, 1 interval.
- **b2.** t = (0.70 - 1)/0.12 = -2.500; |t| > 2.021, so reject the hypothesis that the slope is 1. R squared = 90/250 = 0.36. Mean squared error = 160/40 = 4.0000; F = 90/4.0000 = 22.50. Standard error of estimate = sqrt(4.0000) = 2.000. Marks: 2 slope test, 1 each for the other three.

**Explanation: one point for each**

- It is the probability of a result at least this extreme if the null hypothesis (zero alpha) were true.
- It is not the probability that the null hypothesis is true.
- It leads to rejection at the 5% level and not at the 1% level.
- Statistical significance is not economic significance: the alpha may be too small to survive fees, costs and taxes.
- If many managers or many strategies were tested, some low p-values appear by chance, so the result needs out-of-sample support.

## u03: Firms, market structures, the business cycle and policy

**Opening questions**

1. Where demand is inelastic, marginal revenue is negative. Cutting output would raise revenue and lower cost, so profit could not be at its maximum there.
2. Raise the policy rate, sell securities in open market operations, and raise the reserve requirement.

**The steps left to you**

1. Find the competitive outcome where price equals marginal cost.
2. The deadweight loss is the triangle between demand and marginal cost over the lost units: half of (monopoly price minus marginal cost at the monopoly output) times the lost output.

Answer: Competitive: Q = 30, P = 50. Marginal cost at Q = 20 is 40, so deadweight loss = 0.5 x (60 - 40) x (30 - 20) = 100.

**Form A**

- **a1.** Before: four-firm ratio 90%, index 2400. After: shares 35, 30, 25, 5, 5; four-firm ratio 95%, index 2800, a rise of 400 (twice the product of the merging shares). The concentration ratio moves by 5 points; the index moves much more because it squares shares and uses every firm. Marks: 2 before, 2 after, 1 comparison.
- **a2.** Multiplier = 1/(1 - 0.8 x (1 - 0.25)) = 2.500. Output changes by +100.0 billion. Quantity theory: M x V = P x Y, so inflation = 1.06/1.02 - 1 = 3.92% (about 4% by the growth-rate approximation). Marks: 2 multiplier, 1 output change, 2 inflation.

**Form B**

- **b1.** Before: four-firm ratio 90%, index 2550. After: shares 40, 30, 20, 10; four-firm ratio 100%, index 3000, a rise of 450 (twice the product of the merging shares). The concentration ratio moves by 10 points; the index moves much more because it squares shares and uses every firm. Marks: 2 before, 2 after, 1 comparison.
- **b2.** Multiplier = 1/(1 - 0.6 x (1 - 0.25)) = 1.818. Output changes by -40.0 billion. Quantity theory: M x V = P x Y, so inflation = 1.09/1.03 - 1 = 5.83% (about 6% by the growth-rate approximation). Marks: 2 multiplier, 1 output change, 2 inflation.

**Explanation: one point for each**

- Lower policy rate pulls down short-term market rates and, through expectations, longer rates.
- Cheaper credit and higher asset prices raise consumption and investment.
- A lower rate tends to weaken the currency, which raises net exports and import prices.
- Higher aggregate demand closes the output gap and pushes inflation up, with a lag.
- It can fail: banks may not lend, households may not borrow, long rates may not follow, or rates may already be near zero (a liquidity trap).

## u04: International trade, capital flows and exchange rates

**Opening questions**

1. The euro (the base currency): 1.20/1.10 - 1 = 9.09%. The dollar has depreciated by 1 - 1.10/1.20 = 8.33% against the euro.
2. Otherwise an investor could borrow the low-rate currency, invest in the high-rate one and lock in the exchange rate for a riskless profit. The forward discount offsets the interest advantage.

**The steps left to you**

1. Evaluate the two interest factors and the forward rate.
2. Forward points are forward minus spot; state the sign and which currency is at a discount.

Answer: Forward 148.33; forward points -1.67 yen, so the dollar (higher rate) trades at a forward discount.

**Form A**

- **a1.** Implied JPY/EUR = 1.1000 x 150.0000 = 165.0000. The dealer's quote is higher: the dealer prices EUR too high in JPY, so sell EUR for JPY at the dealer. Route: USD to EUR at 1.1000 gives EUR 909,090.91; EUR to JPY at the dealer's 166.00 gives JPY 150,909,090.91; JPY to USD at 150.00 gives USD 1,006,060.61. Profit USD 6,060.61. Marks: 2 cross rate, 1 direction, 2 profit.
- **a2.** Fair forward = 0.9000 x (1 + 0.02 x 180/360) / (1 + 0.04 x 180/360) = 0.8912. The quoted forward is above fair value, so USD is too dear forward: sell USD forward. Borrow CHF 900,000.00, buy USD 1,000,000.00 spot, invest to USD 1,020,000.00, sell that forward for CHF 912,900.00, repay CHF 909,000.00. Profit CHF 3,900.00. Marks: 2 fair forward, 1 direction, 2 profit.

**Form B**

- **b1.** Implied CHF/GBP = 1.2500 x 0.8800 = 1.1000. The dealer's quote is lower: the dealer prices GBP too low in CHF, so buy GBP with CHF at the dealer. Route: USD to CHF at 0.8800 gives CHF 880,000.00; CHF to GBP at the dealer's 1.0900 gives GBP 807,339.45; GBP to USD at 1.2500 gives USD 1,009,174.31. Profit USD 9,174.31. Marks: 2 cross rate, 1 direction, 2 profit.
- **b2.** Fair forward = 1.0500 x (1 + 0.06 x 90/360) / (1 + 0.02 x 90/360) = 1.0604. The quoted forward is below fair value, so EUR is too cheap forward: buy EUR forward. Borrow EUR 1,000,000.00, sell it spot for USD 1,050,000.00, invest to USD 1,065,750.00, convert forward into EUR 1,010,189.57, repay EUR 1,005,000.00. Profit EUR 5,189.57. Marks: 2 fair forward, 1 direction, 2 profit.

**Explanation: one point for each**

- The balance of payments must balance: every payment abroad is matched by a receipt from abroad.
- A current account deficit means the country spends more on foreign goods, services and income payments than it earns.
- The gap is paid for by selling assets to foreigners or borrowing from them, which is a capital and financial account surplus.
- Equivalently, domestic saving falls short of domestic investment plus the government deficit, and foreign saving fills the gap.
- Whether this is a problem depends on what the inflows finance (productive investment or consumption) and on whether foreigners stay willing to hold the claims.

## u05: Corporate issuers: governance, working capital, capital allocation and capital structure

**Opening questions**

1. NPV. It measures the value added at the opportunity cost of capital; IRR implicitly assumes cash flows are reinvested at the IRR and takes no account of project size.
2. Interest is tax deductible and debt is cheaper than equity, so the tax shield lowers the average cost. At high leverage the expected costs of financial distress and the rising costs of both debt and equity outweigh the shield.

**The steps left to you**

1. Find the after-tax cost of debt.
2. Weight the two costs by market values.

Answer: After-tax cost of debt 4.5%; WACC = 0.4 x 4.5% + 0.6 x 9% = 7.2%.

**Form A**

- **a1.** Days of inventory 50.0, days of sales outstanding 30.0, days of payables 30.0; cash conversion cycle = 50.0 + 30.0 - 30.0 = 50.0 days. Cost of trade credit = (1 + 2/98)^(365/30) - 1 = 27.86%. Marks: 3 for the cycle, 2 for the cost of trade credit.
- **a2.** NPV of X = 222.37, IRR of X = 21.48%. NPV of Y = 262.70, IRR of Y = 18.01%. The rankings conflict. Accept Y: NPV measures the value added at the firm's actual cost of capital, while IRR assumes reinvestment at the IRR and ignores scale and timing. Marks: 2 NPVs, 2 IRRs, 1 decision with reason.

**Form B**

- **b1.** Days of inventory 60.0, days of sales outstanding 20.0, days of payables 40.0; cash conversion cycle = 60.0 + 20.0 - 40.0 = 40.0 days. Cost of trade credit = (1 + 1/99)^(365/30) - 1 = 13.01%. Marks: 3 for the cycle, 2 for the cost of trade credit.
- **b2.** NPV of X = 139.11, IRR of X = 18.21%. NPV of Y = 199.76, IRR of Y = 16.30%. The rankings conflict. Accept Y: NPV measures the value added at the firm's actual cost of capital, while IRR assumes reinvestment at the IRR and ignores scale and timing. Marks: 2 NPVs, 2 IRRs, 1 decision with reason.

**Explanation: one point for each**

- Without taxes or frictions, firm value does not depend on the mix of debt and equity.
- As leverage rises, the cost of equity rises in line with the debt-to-equity ratio, which leaves the weighted average cost unchanged in that world.
- With corporate taxes, interest is deductible, so debt adds a tax shield and value rises with leverage.
- Costs of financial distress and agency costs of debt grow with leverage and offset the tax shield.
- The static trade-off theory puts the optimum where the marginal tax benefit equals the marginal distress cost; in practice managers also follow a pecking order and target credit ratings.

## u06: Income statements, balance sheets and cash flow statements

**Opening questions**

1. Revenue is recognised before cash arrives. Growth in receivables and inventory, or a fall in payables, absorbs cash that net income does not show.
2. It is antidilutive and is left out. Diluted earnings per share can never be higher than basic.

**The steps left to you**

1. Add back the after-tax interest saved on conversion to the numerator.
2. Add the conversion shares to the denominator and check that the result is below basic.

Answer: Diluted = (500 + 50 x 0.7)/(200 + 40) = 2.229, below 2.50, so the bonds are dilutive.

**Form A**

- **a1.** CFO = 310 + 95 + 12 - 40 - 22 - 18 = 337. FCFF = CFO + interest x (1 - tax rate) - capital expenditure = 337 + 22.5 - 140 = 219.5. FCFE = CFO - capital expenditure + net borrowing = 337 - 140 + 45 = 242. Marks: 3 CFO, 1 FCFF, 1 FCFE.
- **a2.** Basic = (800 - 50)/300 = 2.500. Treasury stock method: exercise raises 60 x 20 = 1200, which buys back 40.00 million shares at 30; net new shares 20.00 million. Diluted = 750/320.00 = 2.344. Marks: 1 basic, 2 net new shares, 2 diluted.

**Form B**

- **b1.** CFO = 84 + 36 - 9 + 14 - 20 + 11 = 116. FCFF = CFO + interest x (1 - tax rate) - capital expenditure = 116 + 12.8 - 70 = 58.8. FCFE = CFO - capital expenditure + net borrowing = 116 - 70 - 5 = 41. Marks: 3 CFO, 1 FCFF, 1 FCFE.
- **b2.** Basic = (450 - 30)/150 = 2.800. Treasury stock method: exercise raises 40 x 24 = 960, which buys back 30.00 million shares at 32; net new shares 10.00 million. Diluted = 420/160.00 = 2.625. Marks: 1 basic, 2 net new shares, 2 diluted.

**Explanation: one point for each**

- Cash collected from customers is revenue minus the increase in receivables (plus any increase in unearned revenue).
- Purchases are cost of goods sold plus the increase in inventory.
- Cash paid to suppliers is purchases minus the increase in payables.
- Non-cash items such as depreciation are left out; gains and losses on disposals belong to investing.
- The direct and indirect methods give the same cash flow from operations; only the presentation differs.

## u07: Inventories and long-term assets

**Opening questions**

1. Higher cost of goods sold, lower taxable income and taxes, lower ending inventory and a lower current ratio.
2. The capitalising company shows higher net income and higher cash flow from operations, and a larger investing outflow. Total cash flow is the same.

**The steps left to you**

1. The double-declining rate is twice the straight-line rate, applied to the opening carrying amount without deducting salvage.
2. Compute year 1, reduce the carrying amount, and compute year 2.

Answer: Double-declining rate 40%: year 1 is 400, year 2 is 0.40 x 600 = 240. Reported income is lower in the early years under the accelerated method.

**Form A**

- **a1.** Goods available: 600 units costing 7,600; revenue 9,000. FIFO: cost of goods sold 5,500, ending inventory 2,100, gross profit 3,500. LIFO: 6,000, 1,600, 3,000. Weighted average: unit cost 12.6667, cost of goods sold 5,700.00, ending inventory 1,900.00, gross profit 3,300.00. With rising costs FIFO shows the highest profit and inventory. Marks: 2 FIFO, 2 LIFO, 1 weighted average.
- **a2.** IFRS: recoverable amount is the higher of fair value less costs to sell (750) and value in use (800), which is 800; loss = 900 - 800 = 100. US GAAP: recoverability test compares the carrying amount with undiscounted cash flows; 950 is above 900, so the asset is not impaired and no loss is recorded. Marks: 3 IFRS, 2 US GAAP.

**Form B**

- **b1.** Goods available: 600 units costing 13,500; revenue 18,000. FIFO: cost of goods sold 11,000, ending inventory 2,500, gross profit 7,000. LIFO: 11,500, 2,000, 6,500. Weighted average: unit cost 22.5000, cost of goods sold 11,250.00, ending inventory 2,250.00, gross profit 6,750.00. With rising costs FIFO shows the highest profit and inventory. Marks: 2 FIFO, 2 LIFO, 1 weighted average.
- **b2.** IFRS: recoverable amount is the higher of fair value less costs to sell (480) and value in use (520), which is 520; loss = 600 - 520 = 80. US GAAP: recoverability test compares the carrying amount with undiscounted cash flows; 560 is below 600, so the asset is impaired and written down to fair value: loss = 600 - 500 = 100. Marks: 3 IFRS, 2 US GAAP.

**Explanation: one point for each**

- In the first year profit is higher because only the depreciation, not the whole outlay, is charged.
- In later years profit is lower because depreciation continues; over the asset's life total profit is the same.
- The outlay is shown in investing, not operating, cash flow, so cash flow from operations is higher.
- Assets and equity are higher at first, so leverage ratios look better; return on assets and on equity are higher in year one and lower afterwards.
- An analyst comparing companies should adjust both to the same treatment, for example by treating capitalised interest or development costs as expenses.

## u08: Long-term liabilities, income taxes, reporting quality and ratio analysis

**Opening questions**

1. Accelerated depreciation for tax with straight-line depreciation in the accounts. Taxable income is lower than accounting profit now and higher later, so tax is postponed.
2. The liability is remeasured at the lower rate and falls; the fall reduces income tax expense and raises net income.

**The steps left to you**

1. Compute taxes payable.
2. The 50 will be deductible later: decide whether that is a deferred tax asset or liability, size it, and combine it with taxes payable.

Answer: Taxes payable 135; deferred tax asset 15; income tax expense 135 - 15 = 120, which is 30% of 400.

**Form A**

- **a1.** Temporary difference 300, measured at the rate expected on reversal: 300 x 0.25 = 75 closing liability. Taxes payable = 400 x 0.3 = 120. The deferred tax liability moves from 60 to 75, a change of +15; income tax expense = 120 + 15 = 135. Marks: 2 closing balance, 1 payable, 2 expense.
- **a2.** Proceeds = present value of the coupons and face at 6% = 946.54. Year 1 interest expense = 946.54 x 0.06 = 56.79; carrying amount 963.33. Year 2 interest expense = 57.80; carrying amount 981.13. The bond was issued at a discount, so interest expense is above the coupon of 40 and the carrying amount moves towards face value. Marks: 2 proceeds, 2 interest expenses, 1 carrying amount.

**Form B**

- **b1.** Temporary difference 300, measured at the rate expected on reversal: 300 x 0.3 = 90 closing asset. Taxes payable = 600 x 0.25 = 150. The deferred tax asset moves from 100 to 90, a change of -10; income tax expense = 150 + 10 = 160. Marks: 2 closing balance, 1 payable, 2 expense.
- **b2.** Proceeds = present value of the coupons and face at 5% = 1,054.46. Year 1 interest expense = 1,054.46 x 0.05 = 52.72; carrying amount 1,037.19. Year 2 interest expense = 51.86; carrying amount 1,019.05. The bond was issued at a premium, so interest expense is below the coupon of 70 and the carrying amount moves towards face value. Marks: 2 proceeds, 2 interest expenses, 1 carrying amount.

**Explanation: one point for each**

- A deferred tax liability arises when tax has been postponed by temporary differences, typically accelerated tax depreciation.
- If the differences are expected to reverse and the tax to be paid, it is a liability.
- If the company keeps investing so that new differences replace reversing ones, the tax may never be paid in aggregate, and the balance is closer to equity.
- Treating it as equity lowers debt-to-equity and other leverage ratios; treating it as debt raises them.
- The same judgement applies in reverse to deferred tax assets: without likely future taxable profit they need a valuation allowance.

## u09: Market organisation, security market indexes and market efficiency

**Opening questions**

1. In a price-weighted index the effect depends on the share price; in a market-capitalisation-weighted index it depends on the company's market value.
2. Neither technical analysis nor analysis of public fundamental information earns abnormal returns on average after costs; only private information could.

**The steps left to you**

1. Compute each company's market value at the start and at the end.
2. Divide total end value by total start value.

Answer: Market values go from 10,000 + 4,000 + 10,000 = 24,000 to 12,000 + 4,000 + 9,000 = 25,000: 4.17%. The two indexes disagree in sign because the highest-priced stock fell while the lowest-priced stock, which has a large market value, rose.

**Form A**

- **a1.** Margin call price = 80 x (1 - 0.5)/(1 - 0.3) = 57.14. Own money in: 500 x 80 x 0.5 + commission 50 = 20,050. Loan 20,000. Out: sale 36,000 - commission 50 + dividends 1,000 - loan 20,000 - interest 1,200 = 15,750. Return = 15,750/20,050 - 1 = -21.45%. Marks: 2 margin call price, 3 return.
- **a2.** Price-weighted: 179/170 - 1 = 5.29%. Capitalisation-weighted: 26,500/25,000 - 1 = 6.00%. Equal-weighted: average of 20.0%, -10.0%, 10.0% = 6.67%. Index level before the split 179/3 = 59.6667; prices after the split sum to 124; new divisor = 124/59.6667 = 2.0782. Marks: 1 each for the three returns, 2 for the divisor.

**Form B**

- **b1.** Margin call price = 60 x (1 - 0.6)/(1 - 0.35) = 36.92. Own money in: 400 x 60 x 0.6 + commission 20 = 14,420. Loan 9,600. Out: sale 27,600 - commission 20 + dividends 600 - loan 9,600 - interest 480 = 18,100. Return = 18,100/14,420 - 1 = 25.52%. Marks: 2 margin call price, 3 return.
- **b2.** Price-weighted: 192/180 - 1 = 6.67%. Capitalisation-weighted: 30,600/30,000 - 1 = 2.00%. Equal-weighted: average of -10.0%, 10.0%, 10.0% = 3.33%. Index level before the split 192/3 = 64.0000; prices after the split sum to 126; new divisor = 126/64.0000 = 1.9688. Marks: 1 each for the three returns, 2 for the divisor.

**Explanation: one point for each**

- Weak form: prices reflect all past price and volume data, so technical analysis does not earn abnormal returns.
- Semi-strong form: prices reflect all public information, so fundamental analysis of public data does not earn abnormal returns either.
- Strong form: prices reflect private information too; evidence rejects this, which is why insider trading rules exist.
- If a market is at least semi-strong efficient, active managers on average fail to beat the market after fees, which favours passive management.
- Reported anomalies do not settle the matter: many vanish after costs, risk adjustment or publication, and some are data mining.

## u10: Company analysis and equity valuation

**Opening questions**

1. The value grows without limit. The model only works for a stable company whose perpetual growth rate is clearly below the required return.
2. No. Retained earnings earn exactly the required return, so growth adds no value; the justified forward P/E stays at 1/r whatever the payout.

**The steps left to you**

1. Forward P/E is the payout ratio divided by (required return minus growth).
2. The trailing P/E uses last year's earnings, which are lower by the growth factor.

Answer: Forward P/E = 0.5/(0.10 - 0.06) = 12.5; trailing P/E = 12.5 x 1.06 = 13.25.

**Form A**

- **a1.** Dividends: 1.6500, 1.8150; the next one is 1.8695. Terminal value at year 2 = 1.8695/(0.08 - 0.03) = 37.39. Present values of dividends 1.5278, 1.5561; of the terminal value 32.06. Value = EUR 35.14. The price of 36.00 is above value, so the share looks overvalued. Marks: 1 dividends, 2 terminal value, 1 total, 1 verdict.
- **a2.** Growth = 0.14 x (1 - 0.3) = 9.80%. Justified forward P/E = 0.3/(0.12 - 0.0980) = 13.64. Justified P/B = (0.14 - 0.0980)/(0.12 - 0.0980) = 1.909. Justified price = 13.64 x 5.00 = 68.18 (the same as 1.909 x 35.71 = 68.18). The market price of 60.00 is a P/E of 12.00, below the justified multiple: undervalued. Marks: 1 growth, 2 P/E, 1 P/B, 1 comparison.

**Form B**

- **b1.** Dividends: 3.4500, 3.9675, 4.5626; the next one is 4.7908. Terminal value at year 3 = 4.7908/(0.11 - 0.05) = 79.85. Present values of dividends 3.1081, 3.2201, 3.3362; of the terminal value 58.38. Value = EUR 68.05. The price of 60.00 is below value, so the share looks undervalued. Marks: 1 dividends, 2 terminal value, 1 total, 1 verdict.
- **b2.** Growth = 0.16 x (1 - 0.5) = 8.00%. Justified forward P/E = 0.5/(0.11 - 0.0800) = 16.67. Justified P/B = (0.16 - 0.0800)/(0.11 - 0.0800) = 2.667. Justified price = 16.67 x 4.00 = 66.67 (the same as 2.667 x 25.00 = 66.67). The market price of 72.00 is a P/E of 18.00, above the justified multiple: overvalued. Marks: 1 growth, 2 P/E, 1 P/B, 1 comparison.

**Explanation: one point for each**

- Dividend discount models suit mature companies whose dividends track earnings; they fail for companies that pay no or arbitrary dividends.
- Free cash flow to equity suits companies whose dividends differ from what they could pay, or when valuing control; it is sensitive to forecasts of investment and borrowing.
- Both present value models depend heavily on the terminal growth rate and the required return.
- Multiples are quick and reflect current market pricing of comparable companies, but they import the market's errors and depend on truly comparable peers and accounting.
- A justified multiple derived from fundamentals (payout, growth, required return) links the two approaches and shows which assumption a market multiple implies.

## u11: Bond features, valuation, yield measures and the term structure

**Opening questions**

1. It rises towards par (pull to par), because fewer below-market coupons remain to be discounted and the face value is nearer.
2. Above. A longer spot rate is an average of the shorter spot rate and the forward rates; for the average to rise, the forward rates must exceed it.

**The steps left to you**

1. Set up the same no-arbitrage equation between the two-year and three-year spot rates.
2. Solve for the forward rate.

Answer: One-year rate two years forward: 1.035^3/1.03^2 - 1 = 4.507%.

**Form A**

- **a1.** Price at the last coupon date: 6 periods, 2.5 per period, 3.0% per period: 97.2914. Full price = 97.2914 x (1 + 0.03)^(60/180) = 98.2547. Accrued interest = 2.5 x 60/180 = 0.8333. Flat price = 97.4214. Marks: 2 price at the coupon date, 1 full price, 1 accrued interest, 1 flat price.
- **a2.** Price = 4/1.020 + 4/1.025^2 + 104/1.030^3 = 102.9036. Yield to maturity (single rate that gives this price) = 2.974%, a little below the three-year spot rate because the earlier coupons are discounted at lower rates. Two-year rate one year forward = ((1 + 0.03)^3/(1 + 0.02))^(1/2) - 1 = 3.504%. Marks: 2 price, 1 yield, 2 forward rate.

**Form B**

- **b1.** Price at the last coupon date: 8 periods, 3.5 per period, 2.5% per period: 107.1701. Full price = 107.1701 x (1 + 0.025)^(120/180) = 108.9489. Accrued interest = 3.5 x 120/180 = 2.3333. Flat price = 106.6156. Marks: 2 price at the coupon date, 1 full price, 1 accrued interest, 1 flat price.
- **b2.** Price = 6/1.030 + 6/1.035^2 + 106/1.045^3 = 104.3137. Yield to maturity (single rate that gives this price) = 4.433%, a little below the three-year spot rate because the earlier coupons are discounted at lower rates. Two-year rate one year forward = ((1 + 0.045)^3/(1 + 0.03))^(1/2) - 1 = 5.258%. Marks: 2 price, 1 yield, 2 forward rate.

**Explanation: one point for each**

- The yield to maturity is realised only if the bond is held to maturity, the issuer pays in full and on time, and every coupon is reinvested at that same yield.
- If rates rise, coupons are reinvested at higher rates (a gain) but the price falls if the bond is sold before maturity (a loss).
- If rates fall, the opposite: reinvestment income falls and the sale price rises.
- For a short horizon price risk dominates; for a long horizon reinvestment risk dominates.
- The two offset when the investment horizon equals the bond's Macaulay duration (for a single parallel shift in yields).

## u12: Interest rate risk, credit risk and securitisation

**Opening questions**

1. The lower-coupon bond. More of its value sits in the final payment, so the weighted average time to its cash flows is longer.
2. Expected loss = probability of default x loss given default. Collateral and seniority mainly reduce loss given default (they raise recovery).

**The steps left to you**

1. Approximate convexity = (price down-yield + price up-yield - 2 x initial price)/(yield change squared x initial price).
2. Percentage change = -duration x change + 0.5 x convexity x change squared, with the change equal to 0.01.

Answer: Convexity 80.76; estimated change -7.708% (duration alone gives -8.112%; the exact change is -7.722%).

**Form A**

- **a1.** Price 96.3701. Macaulay duration 3.8250 years; modified duration 3.8250/1.04 = 3.6779. Market value 9.6370 million, money duration 35.443 million per 100% change in yield. Estimate: 96.3701 x (1 - 3.6779 x 0.0060) = 94.2435. Exact price at 4.60%: 94.2734. The exact price is higher by 0.0299 because of convexity. Marks: 1 price, 2 durations, 1 money duration, 1 estimate and comparison.
- **a2.** Loss given default = 1 - 0.4 = 0.60. Expected loss = 0.025 x 0.60 = 1.50% a year. The spread of 2.2% exceeds it by 0.70%, which pays for liquidity, taxes and the risk that losses turn out worse than expected. Price change = -6.2 x 0.008 + 0.5 x 48 x 0.008^2 = -4.806%. Marks: 2 expected loss, 1 comparison, 2 price change.

**Form B**

- **b1.** Price 108.4247. Macaulay duration 4.3422 years; modified duration 4.3422/1.06 = 4.0964. Market value 27.1062 million, money duration 111.039 million per 100% change in yield. Estimate: 108.4247 x (1 + 4.0964 x 0.0040) = 110.2013. Exact price at 5.60%: 110.2206. The exact price is higher by 0.0193 because of convexity. Marks: 1 price, 2 durations, 1 money duration, 1 estimate and comparison.
- **b2.** Loss given default = 1 - 0.35 = 0.65. Expected loss = 0.04 x 0.65 = 2.60% a year. The spread of 3.4% exceeds it by 0.80%, which pays for liquidity, taxes and the risk that losses turn out worse than expected. Price change = -4.5 x 0.012 + 0.5 x 26 x 0.012^2 = -5.213%. Marks: 2 expected loss, 1 comparison, 2 price change.

**Explanation: one point for each**

- The pool's cash flows are passed to a special purpose entity that is separate from the originator, so investors bear the pool's risk and not the originator's.
- Credit tranching: losses hit the subordinated tranches first, so the senior tranche has a higher rating and a lower yield.
- Total risk is not removed, only redistributed; the junior tranches earn a higher yield for absorbing more of it.
- Time tranching: prepayments are directed so that some classes get more stable cash flows and others absorb the variability.
- Contraction risk (rates fall, prepayments speed up, money returns when reinvestment rates are low) and extension risk (rates rise, prepayments slow) are thereby shifted towards the support or later classes.

## u13: Forward commitments: forwards, futures and swaps

**Opening questions**

1. The forward price is set so that the present value of what each side gives equals the present value of what it receives. Any other price would let one side lock in a riskless profit.
2. Daily settlement. If futures prices are positively correlated with interest rates, gains arrive when rates are high and can be reinvested, so the futures price is higher than the forward price.

**The steps left to you**

1. The fixed rate makes the fixed leg worth par: rate x sum of discount factors + last discount factor = 1.
2. Solve for the rate.

Answer: Swap rate = (1 - 0.888996)/2.793381 = 3.974%.

**Form A**

- **a1.** Forward price = (64.00 - 1.60/1.05^0.5) x 1.05^1 = 65.5605. Value of the long = spot - present value of the forward price over the remaining 0.5 years = 70.00 - 65.5605/1.05^0.5 = +6.0195 per share (a gain to the long, the opposite for the short). Marks: 3 forward price, 2 value.
- **a2.** Fair forward = (80.00 + 2.00) x 1.05 = 86.10. The quote of 88.00 is too high: sell the forward, borrow 82.00, buy the commodity and pay storage. In one year deliver for 88.00 and repay 82.00 x 1.05 = 86.10. Profit 1.90 a unit at delivery with no outlay. Marks: 2 fair price, 2 the trades, 1 profit.

**Form B**

- **b1.** Forward price = (120.00 - 3.00/1.03^0.5) x 1.03^1 = 120.5553. Value of the long = spot - present value of the forward price over the remaining 0.5 years = 110.00 - 120.5553/1.03^0.5 = -8.7867 per share (a loss to the long, the opposite for the short). Marks: 3 forward price, 2 value.
- **b2.** Fair forward = 40.00 x 1.06^0.5 = 41.1825. The quote of 40.50 is too low: buy the forward, sell the share short and lend the 40.00. In six months the loan pays 41.1825; buy the share through the forward for 40.50 and return it. Profit 0.6825 a share at delivery with no outlay. Marks: 2 fair price, 2 the trades, 1 profit.

**Explanation: one point for each**

- Each swap payment exchanges a fixed amount for a floating amount on one date, which is what a forward rate agreement does.
- A series of forward rate agreements priced at market would each have a different fixed rate, the forward rate for its period.
- A swap uses one fixed rate for every period, chosen so that the swap is worth zero at the start.
- So the individual implied forwards are off-market: some have positive value and some negative, and they sum to zero.
- After the start the swap's value moves with rates: the fixed-rate payer gains when rates rise.

## u14: Contingent claims: option values, put-call parity and the binomial model

**Opening questions**

1. Exercising gives up the remaining time value and pays the exercise price sooner than needed. Selling the call, or holding it, is worth at least as much as exercising.
2. The larger of zero and the present value of the exercise price minus the share price.

**The steps left to you**

1. Find the call's payoff in each state.
2. Take the risk-neutral expected payoff and discount at 3%; the hedge ratio is the spread of payoffs over the spread of share prices.

Answer: Payoffs 20 and 0; call value 0.5143 x 20/1.03 = 9.9861; hedge ratio 20/35 = 0.5714.

**Form A**

- **a1.** Present value of 75: 71.4286. Call + present value of exercise price = 82.4286; put + share = 82.0000. Parity fails by 0.4286. The call side is dear. Sell the call and borrow 71.4286 (receive 82.4286); buy the put and the share (pay 82.0000). At expiry, if the share is above 75 the call is exercised against you and you deliver the share for 75; if it is below, you exercise the put and sell the share for 75. Either way you receive 75, which repays the loan: net zero in every state. Profit today 0.4286 a share. Marks: 2 both sides of parity, 2 trades, 1 profit.
- **a2.** Share prices 75 or 48; put payoffs 0 and 12. Risk-neutral probability of the up move = (1 + 0.04 - 0.8)/(1.25 - 0.8) = 0.5333. Put value = (0.5333 x 0 + 0.4667 x 12)/1.04 = 5.3846. Hedge ratio = change in option payoff / change in share price = -0.4444. Parity: call - put = 60 - 60/1.04 = 2.3077, so the call is worth 7.6923. Marks: 1 probability, 2 option value, 1 hedge ratio, 1 parity value.

**Form B**

- **b1.** Present value of 50: 48.5643. Call + present value of exercise price = 50.0643; put + share = 50.6000. Parity fails by 0.5357. The put side is dear. Sell the put and sell the share short (receive 50.6000); buy the call and lend 48.5643 (pay 50.0643). At expiry the loan returns 50. If the share is above 50 you exercise the call; if it is below, the put is exercised against you. Either way you pay 50 for one share and return it to close the short: net zero in every state. Profit today 0.5357 a share. Marks: 2 both sides of parity, 2 trades, 1 profit.
- **b2.** Share prices 52 or 30; call payoffs 8 and 0. Risk-neutral probability of the up move = (1 + 0.05 - 0.75)/(1.3 - 0.75) = 0.5455. Call value = (0.5455 x 8 + 0.4545 x 0)/1.05 = 4.1558. Hedge ratio = change in option payoff / change in share price = 0.3636. Parity: call - put = 40 - 44/1.05 = -1.9048, so the put is worth 6.0606. Marks: 1 probability, 2 option value, 1 hedge ratio, 1 parity value.

**Explanation: one point for each**

- A higher share price raises the call and lowers the put.
- A higher exercise price lowers the call and raises the put.
- Higher volatility raises both, because losses are capped and gains are not.
- A higher risk-free rate raises the call and lowers the put, through the present value of the exercise price.
- More time usually raises both, with one exception: a deep in-the-money European put can lose value with more time, because the exercise price is received later.

## u15: Alternative investments: structures, fees and performance

**Opening questions**

1. The highest value after fees on which an incentive fee has been paid. The manager earns no further incentive fee until the value exceeds it, which protects investors from paying twice for the same gain.
2. With a hard hurdle the incentive fee is charged only on the return above the hurdle. With a soft hurdle, once the hurdle is cleared the fee is charged on the whole return.

**The steps left to you**

1. Decide what amount the 20% is charged on once a soft hurdle is cleared.
2. Subtract both fees from 120 and compute the net return.

Answer: Incentive fee 20% of 17.6 = 3.52; total fee 5.92; net return 14.08%.

**Form A**

- **a1.** Year 1: value before fees 230.000, management fee 3.450, incentive fee 6.000, value after fees 220.550. Year 2: value before fees 202.906, management fee 3.044, incentive fee 0.000, value after fees 199.862. Year 3: value before fees 223.846, management fee 3.358, incentive fee 0.659, value after fees 219.829. No incentive fee is earned in the loss year, and in year 3 only the gain above the year 1 mark of 220.550 is charged. Annualised net return = (219.829/200)^(1/3) - 1 = 3.20%. Marks: 1 for each year, 1 for the high-water mark logic, 1 for the net return.
- **a2.** Profit 30; hurdle amount 8. (a) Hard hurdle: 0.2 x (30 - 8) = 4.4. (b) Step 1: limited partners take the first 8. Step 2: the general partner takes 100% of the next amounts until it holds 20% of profit paid so far, which needs 2; available 22, so it takes 2. Step 3: the remaining 20 is split 80/20, giving the general partner 4. Total carried interest 6, which is 20.0% of profit (the full carry on all profit). Marks: 2 for (a), 3 for (b).

**Form B**

- **b1.** Year 1: value before fees 165.000, management fee 3.300, incentive fee 2.250, value after fees 159.450. Year 2: value before fees 140.316, management fee 2.806, incentive fee 0.000, value after fees 137.510. Year 3: value before fees 171.887, management fee 3.438, incentive fee 1.866, value after fees 166.584. No incentive fee is earned in the loss year, and in year 3 only the gain above the year 1 mark of 159.450 is charged. Annualised net return = (166.584/150)^(1/3) - 1 = 3.56%. Marks: 1 for each year, 1 for the high-water mark logic, 1 for the net return.
- **b2.** Profit 18; hurdle amount 16. (a) Hard hurdle: 0.2 x (18 - 16) = 0.4. (b) Step 1: limited partners take the first 16. Step 2: the general partner takes 100% of the next amounts until it holds 20% of profit paid so far, which needs 4; available 2, so it takes 2. Step 3: the remaining 0 is split 80/20, giving the general partner 0. Total carried interest 2, which is 11.1% of profit (the catch-up was not completed). Marks: 2 for (a), 3 for (b).

**Explanation: one point for each**

- Deal-by-deal (American): the general partner takes carried interest as each profitable deal is realised.
- Whole-of-fund (European): carried interest is paid only after limited partners have received back their capital, and any hurdle, on the fund as a whole.
- Deal-by-deal pays the general partner earlier and can overpay it if later deals lose money.
- A clawback obliges the general partner to return carried interest already received if, over the fund's life, it has taken more than its agreed share of total profit.
- Example: two deals of 50 each, the first returns 90 and the second 30 with 20% carry and no hurdle. Deal-by-deal pays 8 on the first deal; total profit is 20, so the entitlement is 4 and 4 is clawed back.

## u16: Private capital, real assets, hedge funds and digital assets

**Opening questions**

1. Net returns are negative in the early years and turn positive later. Fees and set-up costs are charged on committed capital from the start, while gains on investments are realised only years later.
2. Appraisals are infrequent and anchored on earlier values, which smooths the return series. The smoothing understates true risk and correlation.

**The steps left to you**

1. Coverage is net operating income over debt service; the cash yield is income after interest over equity.
2. Revalue at 7%, keep the loan at 12 million, and compare the new equity with 8 million.

Answer: Coverage 2.0; cash yield on equity 0.6/8 = 7.5%; new value 17.14 million, equity 5.14 million, a fall of 35.7% for a 14.3% fall in property value.

**Form A**

- **a1.** Paid-in capital 100. DPI = 110/100 = 1.100. RVPI = 50/100 = 0.500. TVPI = 1.600. Cash flows by year: -60, -40, +10, +30, +120; internal rate of return 15.41%. Only the DPI part is realised; the rest depends on the valuation of 50. Marks: 1 each for the three multiples, 2 for the internal rate of return.
- **a2.** The futures price was above spot: contango. Futures price return = 71.00/72.00 - 1 = -1.389%. Spot return = 71.00/70.00 - 1 = 1.429%. Roll return = the difference = -2.817% (negative in contango). Collateral return = 4% x 3/12 = 1.000%. Total = -0.389%. Marks: 1 curve shape, 1 spot, 2 roll, 1 total.

**Form B**

- **b1.** Paid-in capital 50. DPI = 55/50 = 1.100. RVPI = 20/50 = 0.400. TVPI = 1.500. Cash flows by year: -25, 0, -25, +15, 0, +60; internal rate of return 11.86%. Only the DPI part is realised; the rest depends on the valuation of 20. Marks: 1 each for the three multiples, 2 for the internal rate of return.
- **b2.** The futures price was below spot: backwardation. Futures price return = 91.00/87.00 - 1 = 4.598%. Spot return = 91.00/90.00 - 1 = 1.111%. Roll return = the difference = 3.487% (positive in backwardation). Collateral return = 6% x 2/12 = 1.000%. Total = 5.598%. Marks: 1 curve shape, 1 spot, 2 roll, 1 total.

**Explanation: one point for each**

- Survivorship bias: funds that fail or stop reporting drop out, leaving the better ones in the record.
- Backfill and selection bias: funds choose whether and when to report, and add their earlier good history when they join.
- Stale or appraisal-based pricing smooths returns, which lowers measured volatility and correlation with listed markets.
- Illiquidity, leverage and option-like strategies create tail risk that standard deviation and a short history do not capture.
- Returns are reported after fees that differ by investor, and interim private-fund returns depend on the manager's own valuations.

## u17: Portfolio risk and return and the capital asset pricing model

**Opening questions**

1. Company-specific risk can be removed at no cost by diversifying, so no one needs to be paid to bear it. Systematic risk remains in every diversified portfolio.
2. The extra expected return per unit of total risk of the risky portfolio: its Sharpe ratio.

**The steps left to you**

1. Apply the capital asset pricing model to get the required return.
2. Compare the forecast with the required return and interpret the difference.

Answer: Required return 3% + 1.2 x 6% = 10.2%. The forecast is 1.3% higher, so the share plots above the line and looks undervalued.

**Form A**

- **a1.** Expected return 9.00%. Variance = 0.5^2 x 0.25^2 + 0.5^2 x 0.08^2 + 2 x 0.5 x 0.5 x 0.2 x 0.25 x 0.08 = 0.019225; standard deviation 13.87%. Sharpe ratio = (0.0900 - 0.03)/0.1387 = 0.4327. Weight = 0.09/0.1387 = 0.6491 (lending 35.1% at the risk-free rate); expected return = 0.03 + 0.6491 x (0.0900 - 0.03) = 6.89%. Marks: 1 return, 2 standard deviation, 1 Sharpe ratio, 1 mix.
- **a2.** Sharpe = (0.12 - 0.03)/0.18 = 0.5000, against the market's 0.4667. Treynor = (0.12 - 0.03)/1.1 = 0.0818, against the market's 0.0700. Jensen's alpha = 0.12 - (0.03 + 1.1 x 0.07) = 1.30%. M-squared = 0.03 + 0.5000 x 0.15 = 10.50%, which is 0.50% relative to the market. Total-risk measures (Sharpe, M-squared): beat the market. Systematic-risk measures (Treynor, alpha): beat the market. Marks: 1 for each of the four measures, 1 for the verdicts.

**Form B**

- **b1.** Expected return 7.50%. Variance = 0.7^2 x 0.18^2 + 0.3^2 x 0.06^2 + 2 x 0.7 x 0.3 x (-0.1) x 0.18 x 0.06 = 0.015746; standard deviation 12.55%. Sharpe ratio = (0.0750 - 0.02)/0.1255 = 0.4383. Weight = 0.16/0.1255 = 1.2751 (borrowing 27.5% at the risk-free rate); expected return = 0.02 + 1.2751 x (0.0750 - 0.02) = 9.01%. Marks: 1 return, 2 standard deviation, 1 Sharpe ratio, 1 mix.
- **b2.** Sharpe = (0.11 - 0.02)/0.24 = 0.3750, against the market's 0.4375. Treynor = (0.11 - 0.02)/0.8 = 0.1125, against the market's 0.0700. Jensen's alpha = 0.11 - (0.02 + 0.8 x 0.07) = 3.40%. M-squared = 0.02 + 0.3750 x 0.16 = 8.00%, which is -1.00% relative to the market. Total-risk measures (Sharpe, M-squared): lagged the market. Systematic-risk measures (Treynor, alpha): beat the market. Marks: 1 for each of the four measures, 1 for the verdicts.

**Explanation: one point for each**

- Portfolio variance depends on the covariances between holdings; with correlations below 1 the portfolio's risk is less than the weighted average of the holdings' risks.
- As the number of holdings grows, company-specific risk averages out and risk approaches the average covariance, which is systematic risk.
- Systematic risk cannot be diversified away and is measured by beta.
- The capital market line plots expected return against total risk and holds only for efficient portfolios, which mix the market portfolio with the risk-free asset.
- The security market line plots expected return against beta and holds for every security and portfolio; a point above it signals a positive alpha.

## u18: Portfolio planning, behavioural biases and risk management

**Opening questions**

1. The lower of the two: here the limited ability to take risk. Willingness above ability is not acted on; the adviser explains the gap to the client.
2. Cognitive errors come from faulty reasoning or information processing and can often be corrected with education and better information. Emotional biases come from feelings and are harder to correct, so the adviser more often has to adapt to them.

**The steps left to you**

1. Compute the new share weight and compare it with the band of 55% to 65%.
2. Find the share holding that is 60% of the new total and the trade needed to reach it.

Answer: Share weight 65.45%, outside the band. Target shares 660,000: sell 60,000 of shares and buy bonds.

**Form A**

- **a1.** Spending rate 4.00%. Required return: 4.00% + 2.5% + 0.4% = 6.90% by adding; 1.0400 x 1.025 x 1.004 - 1 = 7.03% by compounding. Shares 28,000,000, bonds 15,600,000, total 43,600,000; share weight 64.22%, which is outside the band of 65% to 75%. Buy USD 2,520,000 of shares and sell bonds to return to 70%. Marks: 2 required return, 2 weight and band test, 1 trade.
- **a2.** First: mental accounting, a cognitive error (information processing); the money is treated differently by label and not as one portfolio. Response: show the combined allocation and its risk against the policy limit. Second: loss aversion, shown as the disposition effect (holding losers, selling winners), an emotional bias. Response: it is hard to remove, so agree rules in advance such as a sell discipline, and judge each holding on its prospects and not on its purchase price. Marks: 1 for each bias named, 1 for each classification, 1 for two fitting responses.

**Form B**

- **b1.** Spending rate 4.50%. Required return: 4.50% + 2.0% + 0.5% = 7.00% by adding; 1.0450 x 1.020 x 1.005 - 1 = 7.12% by compounding. Shares 52,000,000, bonds 38,400,000, total 90,400,000; share weight 57.52%, which is outside the band of 45% to 55%. Sell USD 6,800,000 of shares and buy bonds to return to 50%. Marks: 2 required return, 2 weight and band test, 1 trade.
- **b2.** First: overconfidence (with illusion of control), an emotional bias; she overrates her skill on a small sample and underrates risk. Response: keep a record of every trade and compare results with a benchmark after costs, and set concentration limits. Second: framing bias, a cognitive error (information processing); the same facts lead to different choices depending on wording. Response: restate the choices in neutral, identical terms and look at outcomes, not descriptions. Marks: 1 for each bias named, 1 for each classification, 1 for two fitting responses.

**Explanation: one point for each**

- Risk governance: the board sets the organisation's goals and its risk tolerance, top down.
- Risk identification and measurement: financial risks (market, credit, liquidity) and non-financial risks (operational, legal, model, settlement), with measures such as standard deviation, beta, duration and value at risk.
- Risk budgeting: the tolerated total is allocated across activities or managers.
- Risks are then modified: avoided, accepted (self-insured, with diversification), transferred (insurance) or shifted (derivatives).
- Monitoring, reporting and review close the loop; the aim is to take the risks the organisation is paid for and suited to, not to minimise risk.

## u19: Ethics: the Code and Standards I to III

**Opening questions**

1. The stricter of the two, here the Code and Standards. Standard I(A) Knowledge of the Law.
2. Material: disclosing it would probably move the security's price, or a reasonable investor would want to know it before deciding. Nonpublic: it has not been made available to the market in general.

**The steps left to you**

1. Decide whether a conclusion built from public information and nonmaterial nonpublic details is itself forbidden.
2. Name the Standard that covers the case and the record she should keep.

Answer: No violation of Standard II(A) Material Nonpublic Information: this is the mosaic theory. She should keep the records that support the conclusion, as Standard V(C) Record Retention requires.

**Form A**

- **a1.** Chiefly Standard III(B) Fair Dealing: suitable clients must be treated fairly, and favouring accounts by size or fee is not fair. Also Standard VI(B) Priority of Transactions: her own account took shares ahead of clients. Correct: allocate pro rata by order size among all accounts for which the issue is suitable, under a written allocation policy disclosed to clients, and take nothing for her own account while client demand is unfilled. Marks: 2 for III(B) with reason, 1 for VI(B), 2 for the correct allocation.
- **a2.** Standard I(B) Independence and Objectivity. The charter flight to a site with no commercial service is acceptable (best practice is still for his own firm to pay where it can). The resort stay, the golf and the spouse's costs are gifts that could reasonably be expected to compromise his objectivity, so accepting them is a violation. He should have declined or paid for them himself and told his employer about the arrangements. Marks: 2 Standard, 2 the split between acceptable and not, 1 remedy.

**Form B**

- **b1.** Standard III(C) Suitability is violated. The investment must be judged against the client's written objectives and constraints and in the context of the whole portfolio; a leveraged, concentrated position does not fit income and capital preservation with low risk tolerance. Verbal consent does not cure it. He should have reviewed the client's circumstances, updated the policy statement only if they had truly changed, and otherwise not made the investment. Marks: 2 Standard, 1 consent does not cure, 2 correct conduct.
- **b2.** Standard I(C) Misrepresentation, twice. First, plagiarism: copying another's work without acknowledgement; remedy: name the author and source or write original text. Second, guaranteeing the return on an investment that is inherently risky; remedy: remove the guarantee and describe expected returns and risks accurately. Marks: 1 Standard, 2 for each violation with its remedy.

**Explanation: one point for each**

- An analyst may reach a material conclusion by combining public information with nonmaterial nonpublic information.
- Acting on such a conclusion does not violate Standard II(A) Material Nonpublic Information, even though the conclusion itself would be material if the company announced it.
- The protection ends as soon as any single input is both material and nonpublic.
- Information is not public merely because it was told to a group of analysts; selective disclosure leaves it nonpublic.
- The analyst should keep records of the sources and reasoning, to show how the conclusion was reached.

## u20: Ethics: Standards IV to VII

**Opening questions**

1. Tell her employer the nature, duration and pay of the work and get its consent before starting. Standard IV(A) Loyalty; the pay itself also falls under Standard IV(B) Additional Compensation Arrangements, which requires written consent.
2. As a Level II candidate in the CFA Program, and she may state that she passed Level I. She may not use a partial designation or imply a credential. Standard VII(B) Reference to CFA Institute, the CFA Designation, and the CFA Program.

**The steps left to you**

1. Decide whether accepting the trader's assurance is a reasonable response to a suspected violation.
2. List what the supervisor should do at once.

Answer: No: Standard IV(C) Responsibilities of Supervisors is violated. He should investigate promptly, restrict or monitor the trader's activity until the inquiry ends, and report under the firm's procedures. The trader's conduct itself falls under Standard VI(B) Priority of Transactions.

**Form A**

- **a1.** Standard V(A) Diligence and Reasonable Basis: one management conversation and an unexamined third-party model are not adequate research; he must understand a model's assumptions and limits before relying on it. Standard V(B) Communication with Clients and Prospective Clients: approval is his opinion and is presented as fact, and the report omits a significant risk. Marks: 1 for each Standard, 1 for each reason, 1 for stating what a compliant report would contain (opinion labelled as such and the main risks).
- **a2.** Standard VI(C) Referral Fees. He must disclose to his employer and to each client or prospective client, before they act on the referral, that he is paid for it, and the nature and estimated value of the payment, so that they can judge his objectivity and the full cost of the service. Marks: 2 Standard, 1 to whom, 1 when, 1 what.

**Form B**

- **b1.** No. Under Standard V(A) Diligence and Reasonable Basis a member need not agree with a group conclusion; she may keep her name on the report if she believes the process was sound and the recommendation has a reasonable and adequate basis. She should document her difference of opinion with the team, and may ask for her name to be removed if she does not accept the basis. Marks: 2 for no violation, 2 for the reason under V(A), 1 for documenting the dissent.
- **b2.** Standard VI(B) Priority of Transactions. Client transactions take priority over trades in which a member has beneficial ownership, and an account of a spouse in which he has an interest counts as his own; trading ahead of the client orders is front-running. He should have waited until the client orders were complete and followed the firm's pre-clearance and reporting rules for personal trading. Marks: 2 Standard, 1 beneficial ownership, 2 correct conduct.

**Explanation: one point for each**

- Standard VII(A) Conduct as Participants in CFA Institute Programs forbids anything that compromises the integrity of the exams, including cheating and disclosing exam content.
- A candidate may not reveal specific questions or the topics that were or were not tested, in any forum.
- A candidate or member may still express opinions about CFA Institute and the programme; disagreement is not a violation.
- Standard VII(B) Reference to CFA Institute, the CFA Designation, and the CFA Program forbids misrepresenting or exaggerating what membership, the designation or candidacy means, such as implying superior performance.
- The designation may be used only by a charterholder in good standing (dues paid and the annual professional conduct statement filed); candidacy may be stated only while registered for an exam, and no partial designation exists.

## u21: Ethics: the Global Investment Performance Standards and applying the Standards

**Opening questions**

1. Only a firm (or asset owner), and only for the firm as a whole. A single composite, product or person cannot claim compliance.
2. No, it is voluntary. An independent third party tests, for the whole firm, whether composite and fund policies meet the requirements and whether calculation and presentation procedures are designed and implemented to comply. It does not vouch for any single composite's numbers.

**The steps left to you**

1. Decide whether a closed portfolio's past returns stay in the composite's history.
2. Decide whether a portfolio whose client dictates the trades is discretionary.

Answer: Removing the closed portfolios is not acceptable: their returns must stay in the history up to the last full period they were managed, or the record suffers from survivorship bias. Leaving out the client-directed portfolio is acceptable, because it is non-discretionary.

**Form A**

- **a1.** Composite return = (50 x 4.0 + 30 x 6.0 + 20 x -1.0)/100 = 3.60%. Sub-period 1: 78.4/80.0 - 1 = -2.00%. Sub-period 2 starts at 98.4: 101.35/98.4 - 1 = 3.00%. Time-weighted return = 0.9800 x 1.0300 - 1 = 0.94%. Marks: 2 composite return, 1 each sub-period, 1 linked return.
- **a2.** The compliance claim is invalid: compliance is claimed by a firm for the whole firm, never for one composite, and partial compliance cannot be claimed. The illustration violates Standard III(D) Performance Presentation, which requires performance information to be fair, accurate and complete; hand-picked best accounts are not representative. The false compliance claim is also a misrepresentation under Standard I(C) Misrepresentation. A fair presentation would show the composite of all similar accounts, including closed ones. Marks: 2 firm-wide claim, 2 Standard III(D) with reason, 1 remedy or I(C).

**Form B**

- **b1.** Composite return = (40 x -2.0 + 35 x 3.0 + 25 x 5.0)/100 = 1.50%. Sub-period 1: 63.0/60.0 - 1 = 5.00%. Sub-period 2 starts at 48.0: 47.04/48.0 - 1 = -2.00%. Time-weighted return = 1.0500 x 0.9800 - 1 = 2.90%. Marks: 2 composite return, 1 each sub-period, 1 linked return.
- **b2.** An individual cannot claim GIPS compliance; only a firm can. Showing the record as his own violates Standard III(D) Performance Presentation (and is a misrepresentation under Standard I(C) Misrepresentation): he must state that it was earned at the former firm and describe his actual role. Taking the performance files without the employer's permission violates Standard IV(A) Loyalty, because the records are the employer's property. Marks: 1 individual cannot claim, 2 Standard III(D) with the required disclosures, 2 Standard IV(A) with reason.

**Explanation: one point for each**

- They exist so that prospective clients can compare managers' records, which requires fair representation and full disclosure and removes cherry-picking of accounts and periods.
- Compliance is voluntary and is claimed for the whole firm as held out to clients, not for a product or person.
- All actual, fee-paying, discretionary portfolios must be placed in at least one composite defined by strategy, with membership rules set in advance.
- Returns are time-weighted for most portfolios, and the record builds to at least ten years.
- Verification by an independent third party is recommended and not required; where local law conflicts with the standards, the firm follows the law and discloses the conflict.
