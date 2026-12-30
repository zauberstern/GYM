# Building Financial Models with Microsoft Excel: A Guide for Business Professionals: Answer Key

`FIN-501` · [assignment sheets](proctor.md) · [test forms](proctor.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: From the operating budget to three linked statements

**Opening questions**

1. Revenue of 30 was booked in net income but not collected, so cash from operations is 30 lower than net income. The receivables line on the balance sheet rises by the same 30, which keeps assets equal to liabilities plus equity.
2. Net income less dividends flows into retained earnings; the closing cash of the cash flow statement is the cash line of the balance sheet; every non-cash balance sheet line rolls forward from its opening value by flows that also appear in the cash flow statement or the income statement (depreciation and capex for fixed assets, borrowing and repayment for debt, working capital changes).

**The steps left to you**

1. Compute month 2 collections from 60% of month 2 sales and 40% of month 1 sales.
2. Compute month 3 collections the same way.
3. Closing receivables are 40% of month 3 sales.
4. Control: opening receivables plus total sales less total collections must equal closing receivables.

Answer: Collections 170, 224, 276. Closing receivables 120. Control: $50 + 740 - 670 = 120$, difference zero.

**Form A**

- **a1.** Pre-tax profit $500 - 350 - 40 - 16 = 94$, tax 23.5, net income 70.5. Cash from operations $70.5 + 40 - 30 = 80.5$; change in cash $80.5 - 60 - 50 = -29.5$; closing cash 70.5. Assets $70.5 + 30 + 420 = 520.5$; debt 150 plus equity 370.5 is 520.5; check 0. With the receivables change left out, cash is 100.5, assets are 550.5 and the check (assets less liabilities and equity) reads 30.
- **a2.** Cost of goods sold 180, 216, 240, 270; closing inventory 108, 120, 135. Purchases are cost of goods sold plus closing inventory less opening inventory: 198, 228, 255. Cash paid: 188.6, 219.0, 246.9. Closing payables $0.3 \times 255 = 76.5$. Control: $50 + 681 - 654.5 = 76.5$.

**Form B**

- **b1.** Pre-tax profit $420 - 250 - 60 - 30 - 15 = 65$, tax 13, net income 52. Cash from operations $52 + 30 - 20 + 10 = 72$; investing $-45$; financing $-30 - 12 = -42$; change in cash $-15$; closing cash 65. Assets $65 + 80 + 315 = 460$; payables 50, debt 120, equity $250 + 52 - 12 = 290$, total 460; check 0. With the dividend missing from retained earnings, equity is 302 and the check (assets less liabilities and equity) reads $-12$.
- **b2.** Cost of goods sold 110, 143, 165, 187; closing inventory 57.2, 66.0, 74.8. Purchases: 123.2, 151.8, 173.8. Cash paid: 103.92, 140.36, 165.00. Closing payables $0.4 \times 173.8 = 69.52$. Control: $30 + 448.8 - 409.28 = 69.52$.

**Explanation: one point for each**

- The cash flow statement starts from net income and adds back non-cash charges such as depreciation.
- It subtracts increases in operating assets and adds increases in operating liabilities, because these are the gaps between booked profit and cash.
- Investing and financing flows (capex, borrowing, repayment, dividends) are the same numbers that roll the fixed asset, debt and equity lines forward.
- Check one: assets less liabilities and equity is zero in every period. Check two: closing cash on the cash flow statement less cash on the balance sheet is zero.
- Zero checks prove the links are complete and consistent; they do not prove that the inputs or the driver formulas are right, and two offsetting errors can still pass.

## u02: Free cash flow, discounting and sensitivity

**Opening questions**

1. Interest and its tax saving are left out. The flow belongs to all providers of capital, and the cost and tax benefit of debt are captured in the discount rate (or valued separately), so including interest in the flow would count financing twice.
2. The corner cell holds a formula that points to the enterprise value output. The row input cell and the column input cell are the single model cells for the discount rate and the growth rate, and they must be on the same sheet as the table. The values along the top and down the side are typed numbers, not links to those input cells.

**The steps left to you**

1. Discount the terminal value three years, not four.
2. Add the two present values to get enterprise value.
3. Subtract net debt and divide by the share count.

Answer: Terminal value 1657.50, present value of it 1245.30, enterprise value 1542.15, equity value 1242.15, value per share 12.42.

**Form A**

- **a1.** Year 1: $150 + 50 - 80 - 10 = 110.00$. Year 2: revenue 1100, $165 + 55 - 88 - 10 = 122.00$. Terminal value $122 \times 1.03 / 0.06 = 2094.33$. Enterprise value $110/1.09 + (122 + 2094.33)/1.09^2 = 1966.36$.
- **a2.** Net present value 139.68. Internal rate of return 15.32%. The mistaken formula treats the outlay as arriving in one year and returns $139.68 / 1.09 = 128.15$. Correct: `NPV` over the four later flows only, plus the outlay cell. `IRR` takes all five cells.

**Form B**

- **b1.** Year 1: revenue 920, $115.92 + 36.80 - 55.20 - 14.40 = 83.12$. Year 2: revenue 1012, $127.51 + 40.48 - 60.72 - 11.04 = 96.23$. Terminal value $96.232 \times 1.02 / 0.08 = 1226.96$. Enterprise value $83.12/1.1 + (96.232 + 1226.958)/1.1^2 = 1169.11$.
- **b2.** Net present value 146.88. Internal rate of return 15.69%. The value 132.32 is $146.88 / 1.11$: the outlay was included inside `NPV`, which discounts its first argument by one period. Repair: `NPV` over the four later flows only, plus the outlay cell.

**Explanation: one point for each**

- Tax the operating profit, add back depreciation, subtract capex and the increase in net working capital: that is free cash flow to the firm.
- Discount each year's flow at the weighted average cost of capital; the terminal value is next year's flow divided by the discount rate less the growth rate.
- The terminal value sits at the last forecast year and is discounted by that year's factor, not one year more.
- Enterprise value less net debt is equity value; divide by the share count.
- Common faults: the outlay placed inside the `NPV` function, the sign of the working capital change reversed, a growth rate at or above the discount rate, a hard-coded number inside a formula row.
