# CFA Program Level I Curriculum: Assignment Sheets

`FIN-502` · CFA Institute · The curriculum year of the registered exam window · [course reading page](README.md) · [test forms](cfa_l1_curriculum.tests.md) · [answer key](cfa_l1_curriculum.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Rates, returns and the time value of money

`FIN-502/cfa_l1_curriculum/u01` · read: Quantitative Methods: the learning modules on rates and returns and on the time value of money in finance · 6 hours

The edition's own exercises: The practice problems at the end of each learning module named in the pointer.

**Before reading, attempt these two questions.**

1. Two annuities pay the same amount for the same number of periods, but one pays at the start of each period. Which is worth more today, and by what factor?
2. A fund's yearly returns vary. Which is larger, the arithmetic or the geometric mean return, and which one tells you what a buy-and-hold investor earned per year?

**Worked example.** An account quotes 6% a year compounded monthly. Find the effective annual rate, then use it to value five payments of EUR 4,000 made at the end of each of the next five years.

1. Effective annual rate: (1 + 0.06/12)^12 - 1 = 6.1678%.
2. The payments are annual, so discount at the effective annual rate, not at 6%.
3. Ordinary annuity factor: (1 - (1 + 0.061678)^-5) / 0.061678 = 4.1932.
4. Present value: 4,000 x 4.1932 = EUR 16,772.83.

Answer: Effective annual rate 6.1678%; present value EUR 16,772.83.

**Now you, with some steps given.** An account quotes 8% a year compounded quarterly. Value six annual payments of EUR 2,500, the first paid today.

1. Effective annual rate: (1 + 0.08/4)^4 - 1 = 8.2432%.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain to a client why the time-weighted and the money-weighted return on the same account can differ, and which one should be used to judge the manager.

Sit it: `make sit UNIT=FIN-502/cfa_l1_curriculum/u01`

<a id="u02"></a>

## u02: Estimation, hypothesis tests and simple regression

`FIN-502/cfa_l1_curriculum/u02` · read: Quantitative Methods: the learning modules on estimation and inference, hypothesis testing, tests of independence and simple linear regression · 5 hours

The edition's own exercises: The practice problems at the end of each learning module named in the pointer.

**Before reading, attempt these two questions.**

1. A test returns a p-value of 0.03. At which of the 5% and 1% significance levels is the null hypothesis rejected, and why?
2. Define a Type I error, a Type II error and the power of a test, and say what happens to power if the significance level is lowered from 5% to 1% with the same sample.

**Worked example.** Over 36 months a strategy's mean monthly return is 1.1% with sample standard deviation 2.4%. Test H0: mean <= 0.5% against Ha: mean > 0.5% at the 5% level. The one-tailed critical t value with 35 degrees of freedom is 1.690.

1. Standard error of the mean: 2.4 / sqrt(36) = 0.40.
2. Test statistic: (1.1 - 0.5) / 0.40 = 1.50.
3. The alternative is one-sided to the right, so reject only if t exceeds 1.690.
4. 1.50 is below 1.690.

Answer: t = 1.50; do not reject H0. The sample does not show a mean above 0.5% at the 5% level.

**Now you, with some steps given.** A sample of 25 quarterly tracking differences has mean 0.2% and sample standard deviation 1.5%. Test H0: mean = 1.0% against Ha: mean not equal to 1.0% at the 5% level. The two-tailed critical t value with 24 degrees of freedom is 2.064.

1. Standard error: 1.5 / sqrt(25) = 0.30.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain what a p-value of 0.03 on a test of a manager's alpha does and does not tell an investor.

Sit it: `make sit UNIT=FIN-502/cfa_l1_curriculum/u02`

<a id="u03"></a>

## u03: Firms, market structures, the business cycle and policy

`FIN-502/cfa_l1_curriculum/u03` · read: Economics: the learning modules on the firm and market structures, understanding business cycles, fiscal policy and monetary policy · 5 hours

The edition's own exercises: The practice problems at the end of each learning module named in the pointer.

**Before reading, attempt these two questions.**

1. Why does a profit-maximising monopolist never choose an output where demand is inelastic?
2. A central bank wants to tighten policy. Name its three classic tools and the direction each moves.

**Worked example.** A monopolist faces demand P = 100 - 2Q and has constant marginal cost of 20. Find the profit-maximising output and price, and the price elasticity of demand at that point.

1. Total revenue is 100Q - 2Q^2, so marginal revenue is 100 - 4Q.
2. Set marginal revenue equal to marginal cost: 100 - 4Q = 20, so Q = 20.
3. Price from the demand curve: 100 - 2 x 20 = 60.
4. Elasticity: (dQ/dP) x P/Q = (-0.5) x 60/20 = -1.5.
5. Check: marginal revenue = P x (1 + 1/elasticity) = 60 x (1 - 1/1.5) = 20, equal to marginal cost.

Answer: Q = 20, P = 60, elasticity -1.5 (elastic, as it must be).

**Now you, with some steps given.** A monopolist faces demand P = 80 - Q and has marginal cost 20 + Q. Find its output and price, the output and price a competitive industry with the same costs would reach, and the deadweight loss from monopoly.

1. Marginal revenue is 80 - 2Q. Setting 80 - 2Q = 20 + Q gives Q = 20 and P = 60.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how a cut in the central bank's policy rate is meant to reach inflation, and why it can fail to do so.

Sit it: `make sit UNIT=FIN-502/cfa_l1_curriculum/u03`

<a id="u04"></a>

## u04: International trade, capital flows and exchange rates

`FIN-502/cfa_l1_curriculum/u04` · read: Economics: the learning modules on international trade, capital flows and the foreign exchange market, and exchange rate calculations · 6 hours

The edition's own exercises: The practice problems at the end of each learning module named in the pointer.

**Before reading, attempt these two questions.**

1. The quote USD/EUR moves from 1.10 to 1.20. Which currency has appreciated, and by what percentage against the other?
2. Why does the currency with the higher interest rate trade at a forward discount?

**Worked example.** Spot USD/EUR is 1.0800. One-year interest rates are 5% in USD and 3% in EUR. Find the one-year forward rate and say whether the euro trades at a forward premium or discount.

1. USD is the price currency and EUR the base currency.
2. Forward = spot x (1 + price-currency rate) / (1 + base-currency rate).
3. 1.0800 x 1.05 / 1.03 = 1.1010.
4. The forward is above spot by 210 points, so the euro (lower rate) trades at a forward premium.

Answer: Forward USD/EUR 1.1010; euro at a premium of about 1.94%.

**Now you, with some steps given.** Spot JPY/USD is 150.00. The 90-day rates are 0.5% a year in JPY and 5.0% a year in USD (simple interest, 360-day year). Find the 90-day forward rate and the forward points.

1. Forward = 150.00 x (1 + 0.005 x 90/360) / (1 + 0.05 x 90/360).

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why a country that runs a current account deficit must run a capital and financial account surplus, and what that means for who is financing whom.

Sit it: `make sit UNIT=FIN-502/cfa_l1_curriculum/u04`

<a id="u05"></a>

## u05: Corporate issuers: governance, working capital, capital allocation and capital structure

`FIN-502/cfa_l1_curriculum/u05` · read: Corporate Issuers: all learning modules, from organisational forms and stakeholders through working capital and liquidity, capital investments and capital allocation, capital structure and business models · 11 hours

The edition's own exercises: The practice problems at the end of each learning module named in the pointer.

**Before reading, attempt these two questions.**

1. Two mutually exclusive projects rank differently by NPV and by IRR. Which rule decides, and what is the underlying reason?
2. Why can adding some debt lower a company's weighted average cost of capital, and why does the effect reverse at high leverage?

**Worked example.** A project costs 500 today and returns 150, 200, 250 and 100 at the end of years 1 to 4. The required return is 10%. Find the NPV and the IRR and decide.

1. Present values at 10%: 136.36, 165.29, 187.83, 68.30.
2. NPV = 557.78 - 500 = 57.78.
3. IRR: the rate that makes NPV zero, found with the cash flow keys or by trial: 15.32%.
4. NPV is positive and the IRR is above 10%, so both rules agree.

Answer: NPV = 57.78; IRR = 15.32%; accept.

**Now you, with some steps given.** A company has debt with a market value of 400 and equity with a market value of 600. Its pre-tax cost of debt is 6%, the tax rate is 25%, its equity beta is 1.2, the risk-free rate is 3% and the equity risk premium is 5%. Find the weighted average cost of capital.

1. Cost of equity by CAPM: 3% + 1.2 x 5% = 9%.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain the Modigliani-Miller view of capital structure with and without corporate taxes, and why real companies do not finance themselves almost entirely with debt.

Sit it: `make sit UNIT=FIN-502/cfa_l1_curriculum/u05`

<a id="u06"></a>

## u06: Income statements, balance sheets and cash flow statements

`FIN-502/cfa_l1_curriculum/u06` · read: Financial Statement Analysis: the learning modules introducing financial statement analysis and analysing income statements, balance sheets and statements of cash flows · 6 hours

The edition's own exercises: The practice problems at the end of each learning module named in the pointer.

**Before reading, attempt these two questions.**

1. How can a company report rising net income and negative cash flow from operations in the same year?
2. A convertible bond would raise earnings per share if converted. How is it treated in diluted earnings per share?

**Worked example.** A company reports net income of 120, depreciation of 40, a gain on the sale of equipment of 10, an increase in receivables of 25, a decrease in inventory of 15 and an increase in payables of 5. Interest expense was 20 (in operating cash flow), the tax rate is 30%, capital expenditure was 60 and net borrowing was 10. Find CFO, FCFF and FCFE.

1. Start from net income and add back depreciation, a non-cash charge: 120 + 40 = 160.
2. Subtract the gain on sale: it belongs in investing cash flow. 160 - 10 = 150.
3. Working capital: receivables up uses cash (-25), inventory down frees cash (+15), payables up frees cash (+5). CFO = 145.
4. FCFF = CFO + interest x (1 - tax rate) - capital expenditure = 145 + 14 - 60 = 99.
5. FCFE = CFO - capital expenditure + net borrowing = 145 - 60 + 10 = 95.

Answer: CFO 145, FCFF 99, FCFE 95.

**Now you, with some steps given.** A company earns net income of 500 million with 200 million ordinary shares outstanding. It has convertible bonds with a par value of 1,000 million and a 5% coupon, convertible into 40 million shares; the tax rate is 30%. Find basic and diluted earnings per share.

1. Basic earnings per share = 500/200 = 2.50.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how to build cash collected from customers and cash paid to suppliers (the direct method) from an income statement and two balance sheets.

Sit it: `make sit UNIT=FIN-502/cfa_l1_curriculum/u06`

<a id="u07"></a>

## u07: Inventories and long-term assets

`FIN-502/cfa_l1_curriculum/u07` · read: Financial Statement Analysis: the learning modules on analysis of inventories and analysis of long-term assets · 6 hours

The edition's own exercises: The practice problems at the end of each learning module named in the pointer.

**Before reading, attempt these two questions.**

1. Prices are rising and inventory quantities are stable. Compared with FIFO, what does LIFO do to cost of goods sold, taxes, ending inventory and the current ratio?
2. A company capitalises a cost that a competitor expenses. In the year of the outlay, how do their net income, cash flow from operations and cash flow from investing compare?

**Worked example.** A US company using LIFO reports inventory of 400, cost of goods sold of 2,000 and net income of 150. Its LIFO reserve rose from 80 to 110 during the year and the tax rate is 30%. Restate inventory, cost of goods sold and net income to FIFO, and state the effect on retained earnings.

1. FIFO inventory = LIFO inventory + LIFO reserve = 400 + 110 = 510.
2. FIFO cost of goods sold = LIFO cost of goods sold - change in the reserve = 2,000 - 30 = 1,970.
3. Pre-tax income rises by 30, so net income rises by 30 x (1 - 0.30) = 21, to 171.
4. Cumulative effect: retained earnings are higher by the reserve after tax, 110 x 0.70 = 77.

Answer: FIFO inventory 510, cost of goods sold 1,970, net income 171; retained earnings higher by 77.

**Now you, with some steps given.** An asset costs 1,000, has a salvage value of 100 and a five-year life. Find depreciation in years 1 and 2 under the straight-line method and under the double-declining-balance method.

1. Straight line: (1,000 - 100)/5 = 180 in each year.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how capitalising an outlay instead of expensing it changes reported profit over time, the cash flow statement and the main ratios.

Sit it: `make sit UNIT=FIN-502/cfa_l1_curriculum/u07`

<a id="u08"></a>

## u08: Long-term liabilities, income taxes, reporting quality and ratio analysis

`FIN-502/cfa_l1_curriculum/u08` · read: Financial Statement Analysis: the learning modules on long-term liabilities and equity, income taxes, financial reporting quality and financial analysis techniques · 6 hours

The edition's own exercises: The practice problems at the end of each learning module named in the pointer.

**Before reading, attempt these two questions.**

1. Give one common transaction that creates a deferred tax liability and say why.
2. A company has a large deferred tax liability and the enacted tax rate is cut. What happens to the liability and to income tax expense in that year?

**Worked example.** Equipment costing 600 is depreciated straight-line over three years in the accounts and at 300, 200 and 100 for tax. Profit before depreciation and tax is 500 and the tax rate is 25%. For year 1 find taxable income, taxes payable, the deferred tax liability and income tax expense.

1. Accounting profit before tax: 500 - 200 = 300. Taxable income: 500 - 300 = 200.
2. Taxes payable: 200 x 0.25 = 50.
3. Carrying amount 400 and tax base 300 at year end: a taxable temporary difference of 100.
4. Deferred tax liability: 100 x 0.25 = 25, up from zero.
5. Income tax expense = taxes payable + increase in the liability = 50 + 25 = 75, which is 25% of 300.

Answer: Taxable income 200, taxes payable 50, deferred tax liability 25, income tax expense 75.

**Now you, with some steps given.** A company accrues warranty expense of 80 in its accounts but may deduct only the 30 actually paid this year. Accounting profit before tax is 400 and the tax rate is 30%. Find taxable income, taxes payable, the deferred tax item created and income tax expense.

1. Taxable income adds back the 50 of warranty expense not yet deductible: 400 + 50 = 450.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain when an analyst should treat a deferred tax liability as debt, when as equity, and what difference the choice makes.

Sit it: `make sit UNIT=FIN-502/cfa_l1_curriculum/u08`

<a id="u09"></a>

## u09: Market organisation, security market indexes and market efficiency

`FIN-502/cfa_l1_curriculum/u09` · read: Equity Investments: the learning modules on market organisation and structure, security market indexes, market efficiency and the overview of equity securities · 9 hours

The edition's own exercises: The practice problems at the end of each learning module named in the pointer.

**Before reading, attempt these two questions.**

1. One stock in an index doubles while the others are flat. In which kind of index does the effect depend on that stock's share price, and in which on its market value?
2. If a market is semi-strong-form efficient, what can and cannot be expected to earn abnormal returns?

**Worked example.** An investor buys 1,000 shares at 50 with an initial margin of 40% and a maintenance margin of 25%. The loan costs 4% a year and the stock pays a dividend of 1.00. Ignore commissions. Find the margin call price, and the return on equity if the shares are sold at 56 after one year.

1. Equity put in: 1,000 x 50 x 0.40 = 20,000. Loan: 30,000.
2. Margin call when (P - 30)/P = 0.25, so P = 50 x (1 - 0.40)/(1 - 0.25) = 40.
3. Sale 56,000 + dividends 1,000 - loan 30,000 - interest 1,200 = 25,800.
4. Return on equity: 25,800/20,000 - 1 = 29.0%, against 14% for an unleveraged holder (6 gain plus 1 dividend on 50).

Answer: Margin call at 40; leveraged return 29.0%.

**Now you, with some steps given.** Three stocks start at prices of 10, 40 and 50 with 1,000, 100 and 200 shares outstanding. They end at 12, 40 and 45. Find the return on a price-weighted and on a market-capitalisation-weighted index.

1. Price-weighted: sum of prices goes from 100 to 97, a return of -3.0%.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain the three forms of market efficiency and what each implies for an investor choosing between active and passive management.

Sit it: `make sit UNIT=FIN-502/cfa_l1_curriculum/u09`

<a id="u10"></a>

## u10: Company analysis and equity valuation

`FIN-502/cfa_l1_curriculum/u10` · read: Equity Investments: the learning modules on company analysis (past and present, and forecasting), industry and competitive analysis, and equity valuation concepts and basic tools · 9 hours

The edition's own exercises: The practice problems at the end of each learning module named in the pointer.

**Before reading, attempt these two questions.**

1. In the constant-growth dividend model, what happens to the value of a share as the growth rate approaches the required return, and what does that tell you about using the model?
2. A company's return on equity equals its required return. Does retaining more earnings raise its justified P/E?

**Worked example.** A company has just paid a dividend of 2.00. Dividends are expected to grow 12% a year for three years and 4% a year after that. The required return is 9%. Value the share.

1. Dividends for years 1 to 3: 2.2400, 2.5088, 2.8099.
2. Year 4 dividend: 2.8099 x 1.04 = 2.9223.
3. Terminal value at year 3: 2.9223/(0.09 - 0.04) = 58.45.
4. Present values at 9%: dividends 2.0550, 2.1116, 2.1697; terminal value 45.13.
5. Sum: 51.47.

Answer: Value 51.47 a share; about 88% of it comes from the terminal value.

**Now you, with some steps given.** A company has a return on equity of 12%, pays out half of its earnings and has a required return of 10%. Find the justified forward P/E and the justified trailing P/E.

1. Sustainable growth = return on equity x retention rate = 0.12 x 0.5 = 6%.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain when an analyst would value a share with a dividend discount model, with free cash flow to equity, and with price multiples, and the main weakness of each.

Sit it: `make sit UNIT=FIN-502/cfa_l1_curriculum/u10`

<a id="u11"></a>

## u11: Bond features, valuation, yield measures and the term structure

`FIN-502/cfa_l1_curriculum/u11` · read: Fixed Income: the learning modules on instrument features, cash flows and types, issuance and markets, bond valuation (prices and yields), yield and yield spread measures, and the term structure (spot, par and forward rates) · 9 hours

The edition's own exercises: The practice problems at the end of each learning module named in the pointer.

**Before reading, attempt these two questions.**

1. A bond trades at a discount and its yield does not change. What happens to its price as maturity approaches, and why?
2. The spot curve slopes upward. Are forward rates above or below the spot rates of the same maturity, and why?

**Worked example.** Annual spot rates for one, two and three years are 3%, 4% and 5%. Price a three-year bond with a 5% annual coupon per 100 of par and find its yield to maturity.

1. Discount each cash flow at its own spot rate: 5/1.03 = 4.8544, 5/1.04^2 = 4.6228, 105/1.05^3 = 90.7029.
2. Price = 100.1801.
3. The yield to maturity is the single rate that discounts the three cash flows to this price; solve with the calculator (N = 3, PMT = 5, FV = 100, PV = minus the price).
4. Yield to maturity = 4.934%.

Answer: Price 100.1801; yield to maturity 4.934%, slightly below the three-year spot rate.

**Now you, with some steps given.** Annual spot rates are 2.0% for one year, 3.0% for two years and 3.5% for three years. Find the one-year rate one year forward and the one-year rate two years forward.

1. One year forward: 1.03^2/1.02 - 1 = 4.010%.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain under what conditions an investor who buys a coupon bond actually earns its yield to maturity, and what happens to the realised return if rates move after purchase.

Sit it: `make sit UNIT=FIN-502/cfa_l1_curriculum/u11`

<a id="u12"></a>

## u12: Interest rate risk, credit risk and securitisation

`FIN-502/cfa_l1_curriculum/u12` · read: Fixed Income: the learning modules on interest rate risk and return, yield-based and curve-based duration and convexity, credit risk, credit analysis for government and corporate issuers, and asset-backed and mortgage-backed securities · 9 hours

The edition's own exercises: The practice problems at the end of each learning module named in the pointer.

**Before reading, attempt these two questions.**

1. Two bonds have the same maturity and yield, but one has a lower coupon. Which has the higher duration, and why?
2. Write expected credit loss in terms of two quantities, and say which one collateral and seniority mainly change.

**Worked example.** A three-year bond pays a 6% annual coupon and yields 5%. Find its price, Macaulay duration and modified duration per 100 of par, and estimate the percentage price change for a 50 basis point rise in yield.

1. Present values of 6, 6 and 106 at 5%: 5.7143, 5.4422, 91.5668; price 102.7232.
2. Weight each time by its share of the price: (1 x 5.7143 + 2 x 5.4422 + 3 x 91.5668)/102.7232 = 2.8358 years.
3. Modified duration = 2.8358/1.05 = 2.7007.
4. Price change for +0.50%: -2.7007 x 0.005 = -1.350%.

Answer: Price 102.7232; Macaulay duration 2.8358; modified duration 2.7007; about -1.35% for +50 basis points.

**Now you, with some steps given.** A 10-year 4% annual coupon bond is priced at 100.0000 at a yield of 4%. Its price is 102.0532 at 3.75% and 97.9973 at 4.25%. Find the approximate modified duration and approximate convexity, and estimate the percentage price change for a 100 basis point rise in yield.

1. Approximate modified duration = (102.0532 - 97.9973)/(2 x 0.0025 x 100) = 8.112.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how a securitisation with senior and subordinated tranches, and a mortgage structure with sequential or planned amortisation classes, redistributes risk among investors.

Sit it: `make sit UNIT=FIN-502/cfa_l1_curriculum/u12`

<a id="u13"></a>

## u13: Forward commitments: forwards, futures and swaps

`FIN-502/cfa_l1_curriculum/u13` · read: Derivatives: the learning modules on derivative instrument and market features, forward commitment features, arbitrage, replication and the cost of carry, and the pricing and valuation of forwards, futures and swaps · 5 hours

The edition's own exercises: The practice problems at the end of each learning module named in the pointer.

**Before reading, attempt these two questions.**

1. Why is the value of a forward contract zero to both sides when it is agreed, even though the forward price is not zero?
2. A futures contract and a forward contract on the same asset and date can have different prices. What feature causes this, and when is the futures price higher?

**Worked example.** A share trades at 50.00 and will pay a dividend of 1.00 in three months. The risk-free rate is 4% a year with annual compounding. Find the no-arbitrage price of a nine-month forward.

1. Carrying the share means paying 50 now and collecting the dividend on the way, so remove the dividend's present value from the spot price.
2. Present value of the dividend: 1/1.04^0.25 = 0.9902.
3. Adjusted spot: 49.0098.
4. Grow at the risk-free rate for nine months: 49.0098 x 1.04^0.75 = 50.4728.

Answer: Forward price 50.47.

**Now you, with some steps given.** Annual spot rates are 3.0%, 3.5% and 4.0% for one, two and three years. Find the fixed rate on a three-year interest rate swap with annual payments.

1. Discount factors: 0.970874, 0.933511, 0.888996.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why an interest rate swap can be seen as a series of forward contracts, and why its fixed rate is one number even though forward rates differ by period.

Sit it: `make sit UNIT=FIN-502/cfa_l1_curriculum/u13`

<a id="u14"></a>

## u14: Contingent claims: option values, put-call parity and the binomial model

`FIN-502/cfa_l1_curriculum/u14` · read: Derivatives: the learning modules on contingent claim features, the pricing and valuation of options, option replication using put-call parity, and valuing a derivative using a one-period binomial model · 5 hours

The edition's own exercises: The practice problems at the end of each learning module named in the pointer.

**Before reading, attempt these two questions.**

1. Why is it never worth exercising an American call early on a share that pays no dividend?
2. State the lowest value a European put can have before expiry on a non-dividend share, in terms of the share price and the exercise price.

**Worked example.** A share trades at 52.00. A European call with exercise price 50 and six months to expiry costs 5.10. The risk-free rate is 4% a year with annual compounding and there is no dividend. Find the no-arbitrage price of the European put with the same terms.

1. Put-call parity: call + present value of the exercise price = put + share.
2. Present value of 50 for half a year: 50/1.04^0.5 = 49.0290.
3. Put = 5.10 + 49.0290 - 52.00 = 2.1290.

Answer: Put price 2.13.

**Now you, with some steps given.** A share trades at 100. In one period it will be 120 or 85, and the risk-free rate for the period is 3%. Value a one-period European call with exercise price 100 and give the hedge ratio.

1. Risk-neutral probability of the up move: (1.03 - 0.85)/(1.20 - 0.85) = 0.5143.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how each of five inputs moves the value of a European call and a European put: the share price, the exercise price, volatility, the risk-free rate and time to expiry.

Sit it: `make sit UNIT=FIN-502/cfa_l1_curriculum/u14`

<a id="u15"></a>

## u15: Alternative investments: structures, fees and performance

`FIN-502/cfa_l1_curriculum/u15` · read: Alternative Investments: the learning modules on alternative investment features, methods and structures, and on alternative investment performance and returns · 6 hours

The edition's own exercises: The practice problems at the end of each learning module named in the pointer.

**Before reading, attempt these two questions.**

1. What is a high-water mark, and whose interest does it protect?
2. What is the difference between a hard and a soft hurdle rate?

**Worked example.** A hedge fund starts the year with 100 million and earns 20% before fees. It charges a 2% management fee on year-end assets and a 20% incentive fee on the gain net of the management fee above a 5% hard hurdle. Find the total fee and the investors' net return.

1. Year-end value before fees: 120. Management fee: 2% of 120 = 2.4.
2. Gain net of the management fee: 120 - 2.4 - 100 = 17.6.
3. Hard hurdle of 5% on 100 is 5, so the incentive fee is 20% of (17.6 - 5) = 2.52.
4. Total fee 4.92; value to investors 115.08.

Answer: Total fee 4.92 million; net return 15.08%.

**Now you, with some steps given.** Take the same fund and year, but with a soft hurdle of 5%. Find the incentive fee and the investors' net return.

1. The management fee is unchanged at 2.4 and the gain net of it is 17.6, which is above the hurdle amount of 5.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain the difference between a deal-by-deal and a whole-of-fund distribution waterfall, and what a clawback provision does.

Sit it: `make sit UNIT=FIN-502/cfa_l1_curriculum/u15`

<a id="u16"></a>

## u16: Private capital, real assets, hedge funds and digital assets

`FIN-502/cfa_l1_curriculum/u16` · read: Alternative Investments: the learning modules on investments in private capital (equity and debt), real estate and infrastructure, natural resources, hedge funds, and the introduction to digital assets · 6 hours

The edition's own exercises: The practice problems at the end of each learning module named in the pointer.

**Before reading, attempt these two questions.**

1. What is the J-curve of a private equity fund, and what causes it?
2. Why do appraisal-based real estate indexes show lower volatility and lower correlation with shares than listed property shares do?

**Worked example.** A limited partner pays capital calls of 40 million today and 30 million at the end of year 1, and receives 20 million at the end of year 3 and 50 million at the end of year 4. At the end of year 4 the remaining holdings are valued at 45 million. Find DPI, RVPI, TVPI and the internal rate of return, treating the residual value as a final cash flow.

1. Paid-in capital: 40 + 30 = 70. Distributions: 20 + 50 = 70.
2. DPI = 70/70 = 1.000; RVPI = 45/70 = 0.643; TVPI = 1.643.
3. Cash flows by year: -40, -30, 0, +20, +95 (the 50 distribution plus the 45 residual value).
4. Solve for the rate that sets their present value to zero: 15.70%.

Answer: DPI 1.000, RVPI 0.643, TVPI 1.643, internal rate of return 15.70%.

**Now you, with some steps given.** A property produces net operating income of 1.2 million a year and is valued at a capitalisation rate of 6%. It is financed with a 60% loan at 5%, interest only. Find the value, the debt service coverage ratio, the cash yield on equity, and the fall in equity value if the capitalisation rate rises to 7%.

1. Value = 1.2/0.06 = 20 million; loan 12 million; equity 8 million; interest 0.6 million.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why index returns for hedge funds and private assets tend to overstate performance and understate risk.

Sit it: `make sit UNIT=FIN-502/cfa_l1_curriculum/u16`

<a id="u17"></a>

## u17: Portfolio risk and return and the capital asset pricing model

`FIN-502/cfa_l1_curriculum/u17` · read: Portfolio Management: the two learning modules on portfolio risk and return · 8 hours

The edition's own exercises: The practice problems at the end of each learning module named in the pointer.

**Before reading, attempt these two questions.**

1. Why does the market pay a risk premium for systematic risk and not for the risk specific to one company?
2. What does the slope of the capital allocation line measure?

**Worked example.** A portfolio puts 60% in a share fund (expected return 10%, standard deviation 20%) and 40% in a bond fund (expected return 5%, standard deviation 10%); the correlation is 0.3 and the risk-free rate is 2%. Find the expected return, standard deviation and Sharpe ratio.

1. Expected return: 0.6 x 10% + 0.4 x 5% = 8%.
2. Variance: 0.36 x 0.04 + 0.16 x 0.01 + 2 x 0.6 x 0.4 x 0.3 x 0.20 x 0.10 = 0.01888.
3. Standard deviation: square root = 13.74%, below the weighted average of 16% because the correlation is less than 1.
4. Sharpe ratio: (8% - 2%)/13.74% = 0.4367.

Answer: Expected return 8%, standard deviation 13.74%, Sharpe ratio 0.437.

**Now you, with some steps given.** A share has a covariance with the market of 0.027; the market's variance is 0.0225. The risk-free rate is 3% and the expected market return is 9%. An analyst forecasts a return of 11.5% for the share. Find its beta and required return, and say whether it plots above or below the security market line.

1. Beta = covariance with the market / variance of the market = 0.027/0.0225 = 1.2.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why adding shares to a portfolio lowers its risk only up to a point, and how the capital market line and the security market line differ.

Sit it: `make sit UNIT=FIN-502/cfa_l1_curriculum/u17`

<a id="u18"></a>

## u18: Portfolio planning, behavioural biases and risk management

`FIN-502/cfa_l1_curriculum/u18` · read: Portfolio Management: the learning modules on the portfolio management overview, basics of portfolio planning and construction, the behavioural biases of individuals, and the introduction to risk management · 7 hours

The edition's own exercises: The practice problems at the end of each learning module named in the pointer.

**Before reading, attempt these two questions.**

1. A client is willing to take high risk but has a short horizon and large fixed spending needs. Which governs the risk tolerance written into the investment policy statement?
2. How do cognitive errors and emotional biases differ in how an adviser should respond to them?

**Worked example.** An investor has a portfolio of EUR 2,000,000 and needs EUR 70,000 a year in today's money, after costs of 0.5% a year, with expected inflation of 2%. Find the required nominal return, by adding and by compounding.

1. Real spending rate: 70,000/2,000,000 = 3.5%.
2. Adding: 3.5% + 2.0% + 0.5% = 6.0%.
3. Compounding: 1.035 x 1.02 x 1.005 - 1 = 6.10%.
4. The compounded figure is the more exact; the gap grows with the size of the components.

Answer: About 6.0% by adding and 6.10% by compounding.

**Now you, with some steps given.** A portfolio of 1,000,000 has a policy of 60% shares and 40% bonds with a band of plus or minus 5 percentage points. Shares then return +20% and bonds -5%. Is the band breached, and what trade restores the policy weights?

1. Shares 600,000 x 1.20 = 720,000; bonds 400,000 x 0.95 = 380,000; total 1,100,000.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain the main parts of a risk management framework for an investment organisation and the ways a risk can be handled once it is measured.

Sit it: `make sit UNIT=FIN-502/cfa_l1_curriculum/u18`

<a id="u19"></a>

## u19: Ethics: the Code and Standards I to III

`FIN-502/cfa_l1_curriculum/u19` · read: Ethical and Professional Standards: the learning modules on ethics and trust in the investment profession, the Code of Ethics and Standards of Professional Conduct, and the guidance for Standards I (Professionalism), II (Integrity of Capital Markets) and III (Duties to Clients) · 9 hours

The edition's own exercises: The practice problems at the end of each learning module named in the pointer.

**Before reading, attempt these two questions.**

1. A member works in a country whose securities law is less strict than the Code and Standards. Which must she follow, and under which Standard?
2. What makes information material, and what makes it nonpublic?

**Worked example.** In an airport lounge an analyst overhears the finance chief of a company he covers say on the phone that quarterly earnings, to be announced next week, will fall 30% short of guidance. He cuts his rating to sell and phones his clients. Which Standard applies, is it violated, and what should he have done?

1. Is the information material? Yes: a large earnings shortfall would move the price.
2. Is it nonpublic? Yes: it will not be announced until next week.
3. How he came by it does not matter; possessing it is enough.
4. He acted on it and caused others to act, which Standard II(A) Material Nonpublic Information forbids.
5. Correct conduct: do not trade or change the rating on that basis, tell the firm's compliance function, and if possible urge the company to disclose.

Answer: Standard II(A) Material Nonpublic Information is violated. He should have held the rating, informed compliance and encouraged public disclosure.

**Now you, with some steps given.** An analyst studies a retailer's public filings, counts cars in its parking lots, and talks to several suppliers, each of whom gives a small, individually unimportant detail about orders. She concludes that sales will fall and issues a sell recommendation before results. Has she violated a Standard?

1. None of the supplier details is material on its own, and the filings and car counts are public or her own observation.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain the mosaic theory and where its protection ends.

Sit it: `make sit UNIT=FIN-502/cfa_l1_curriculum/u19`

<a id="u20"></a>

## u20: Ethics: Standards IV to VII

`FIN-502/cfa_l1_curriculum/u20` · read: Ethical and Professional Standards: the guidance for Standards IV (Duties to Employers), V (Investment Analysis, Recommendations, and Actions), VI (Conflicts of Interest) and VII (Responsibilities as a CFA Institute Member or CFA Candidate) · 9 hours

The edition's own exercises: The practice problems at the end of each learning module named in the pointer.

**Before reading, attempt these two questions.**

1. A member wants to do paid consulting in her spare time for a company that competes with her employer. What must she do first, and which Standard says so?
2. A person has passed the Level I exam and is registered for Level II. How may she describe herself, and which Standard governs this?

**Worked example.** A portfolio manager plans to start her own firm. While still employed she registers the new company in the evenings, copies her employer's client list with contact details to a private drive, and emails her largest clients to ask them to follow her. Which Standard applies and which of the three acts violate it?

1. The Standard is IV(A) Loyalty: while employed she must act for the benefit of her employer.
2. Preparing to leave in her own time, such as registering a company, is allowed provided it does not conflict with her duties.
3. The client list is the employer's property; copying it is misappropriation and a violation.
4. Soliciting the employer's clients before leaving is a violation.
5. After she leaves, and absent a non-compete agreement, she may contact former clients using public sources, not the copied list.

Answer: Standard IV(A) Loyalty. Registering the company is permitted; copying the client list and soliciting clients before leaving both violate it.

**Now you, with some steps given.** A desk head is told that one of his traders may be buying for a personal account just before large client orders. He speaks to the trader, who promises it will not happen again, and takes no further step. Has the desk head met his duties?

1. The Standard is IV(C) Responsibilities of Supervisors: a supervisor must make reasonable efforts to see that those under his supervision comply.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain what Standard VII(A) and Standard VII(B) allow and forbid for a candidate who has just sat an exam and for a charterholder describing the designation.

Sit it: `make sit UNIT=FIN-502/cfa_l1_curriculum/u20`

<a id="u21"></a>

## u21: Ethics: the Global Investment Performance Standards and applying the Standards

`FIN-502/cfa_l1_curriculum/u21` · read: Ethical and Professional Standards: the learning modules introducing the Global Investment Performance Standards (GIPS) and on ethics application · 8 hours

The edition's own exercises: The practice problems at the end of each learning module named in the pointer.

**Before reading, attempt these two questions.**

1. Who can claim compliance with the GIPS standards: a firm, a composite, a fund or an individual manager?
2. Is verification required for a firm to claim GIPS compliance, and what does verification cover?

**Worked example.** A portfolio is worth 100 million at the start of a month. On day 10 it is worth 104 million just before a client adds 20 million. At month end it is worth 127.1 million. Find the time-weighted return and say why performance standards ask for this measure.

1. Split the month at the external cash flow.
2. Sub-period 1: 104/100 - 1 = 4.0%.
3. Sub-period 2 starts at 104 + 20 = 124: 127.1/124 - 1 = 2.5%.
4. Link the sub-periods: 1.04 x 1.025 - 1 = 6.60%.
5. The client, not the manager, decided the size and timing of the contribution, so it should not affect the measured result.

Answer: Time-weighted return 6.60%.

**Now you, with some steps given.** A firm that claims GIPS compliance builds its balanced composite as follows: it removes two portfolios that performed badly and were closed last year from the composite's history, and it leaves out a portfolio whose client dictates every trade. Which of the two choices is acceptable?

1. A composite must include all actual, fee-paying, discretionary portfolios managed to the composite's strategy.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why the GIPS standards exist and name their main requirements for a firm that wants to claim compliance.

Sit it: `make sit UNIT=FIN-502/cfa_l1_curriculum/u21`
