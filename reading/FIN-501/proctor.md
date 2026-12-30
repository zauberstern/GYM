# Building Financial Models with Microsoft Excel: A Guide for Business Professionals: Assignment Sheets

`FIN-501` · K. Scott Proctor · John Wiley and Sons, 2010, second edition · [course reading page](README.md) · [test forms](proctor.tests.md) · [answer key](proctor.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: From the operating budget to three linked statements

`FIN-501/proctor/u01` · read: Chapters 2 to 8: sales and collections, cost of goods sold and purchases, operating expenses, income statement, capital and cash budget, balance sheet, consolidated statements · 3 hours

**Before reading, attempt these two questions.**

1. Accounts receivable rise by 30 during a year. Why does the cash flow statement subtract 30 from net income, and which balance sheet line moves with it?
2. Name the three links between the statements that must exist before a balance sheet check can read zero.

**Worked example.** Build a two-year debt schedule. Opening debt is 500. Interest is 8% of the opening balance of each year. The scheduled repayment is 100 per year. A cash sweep then repays a further 50% of the cash left after interest and the scheduled repayment. Cash flow before debt service is 220 in year 1 and 180 in year 2. Give interest, sweep and closing debt for both years.

1. Year 1 interest is $0.08 \times 500 = 40$.
2. Cash left after interest and scheduled repayment is $220 - 40 - 100 = 80$, so the sweep is $0.5 \times 80 = 40$.
3. Closing debt of year 1 is $500 - 100 - 40 = 360$.
4. Year 2 interest is $0.08 \times 360 = 28.8$.
5. Cash left is $180 - 28.8 - 100 = 51.2$, so the sweep is 25.6.
6. Closing debt of year 2 is $360 - 100 - 25.6 = 234.4$. Interest on the opening balance keeps the schedule free of a circular reference.

Answer: Year 1: interest 40, sweep 40, closing debt 360. Year 2: interest 28.8, sweep 25.6, closing debt 234.4.

**Now you, with some steps given.** Sales are 200, 240 and 300 in months 1 to 3. 60% of each month's sales is collected in the month of sale and 40% in the following month. Opening receivables of 50 are collected in month 1. Build the collections row and the closing receivables of month 3, and state the control that proves the row.

1. Month 1 collections are $0.6 \times 200 + 50 = 170$.

4 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain aloud, as you would while typing in a recorded build, how the cash flow statement ties the income statement to the balance sheet and what the two audit checks at the end prove and do not prove.

Sit it: `make sit UNIT=FIN-501/proctor/u01`

<a id="u02"></a>

## u02: Free cash flow, discounting and sensitivity

`FIN-501/proctor/u02` · read: Chapter 9 (free cash flows and dashboard), Chapter 10 (sensitivity analysis), Chapter 13 (valuation) · 3 hours

**Before reading, attempt these two questions.**

1. Free cash flow to the firm starts from operating profit after tax, not from net income. What is left out on purpose, and why?
2. A two-input data table is to show enterprise value for five discount rates and five growth rates. What must sit in the top-left corner of the table, and where must the two input cells be?

**Worked example.** Operating profit (EBIT) is 200, the tax rate is 25%, depreciation is 50, capex is 70 and net working capital rises by 20. Compute free cash flow to the firm.

1. Operating profit after tax is $200 \times (1 - 0.25) = 150$.
2. Add back depreciation, a non-cash cost: $150 + 50 = 200$.
3. Subtract capex: $200 - 70 = 130$.
4. Subtract the increase in net working capital: $130 - 20 = 110$.

Answer: Free cash flow to the firm is 110.

**Now you, with some steps given.** Free cash flows are 110, 120 and 130 at the ends of years 1 to 3. After year 3 the flow grows 2% a year for ever. The discount rate is 10%. Net debt is 300 and there are 100 shares. Compute the terminal value at year 3, enterprise value, equity value and value per share, each to two decimals.

1. Terminal value at year 3 is $130 \times 1.02 / (0.10 - 0.02) = 1657.50$.
2. Present value of the three flows is $110/1.1 + 120/1.1^2 + 130/1.1^3 = 296.84$.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how you get from operating profit to a value per share in a discounted cash flow build, and where a timed build most often goes wrong on the way.

Sit it: `make sit UNIT=FIN-501/proctor/u02`
