# Excel Modeling in Corporate Finance: Assignment Sheets

`FIN-501` · Craig W. Holden · Pearson, 2015, fifth edition, global edition · [course reading page](README.md) · [test forms](holden.tests.md) · [answer key](holden.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Cost of capital and equivalent valuation methods

`FIN-501/holden/u01` · read: Chapter 8 (estimating the cost of capital), Chapter 10 (firm and project valuation, five equivalent methods), Chapter 13 (capital structure, Modigliani-Miller with corporate taxes) · 3 hours

**Before reading, attempt these two questions.**

1. In the weighted average cost of capital the cost of debt is multiplied by one minus the tax rate, but the cost of equity is not. Why?
2. Adjusted present value and discounting free cash flow to the firm at the weighted average cost of capital should give the same firm value. Where does each method put the interest tax shield?

**Worked example.** A firm produces free cash flow to the firm of 100 a year for ever. The unlevered cost of capital is 10%. It carries permanent debt of 400 at 5% and pays tax at 30%. Value the firm by adjusted present value, then show that free cash flow to equity and the weighted average cost of capital give the same answers.

1. Unlevered value is $100 / 0.10 = 1000$.
2. The tax shield on permanent debt is worth $0.30 \times 400 = 120$, so firm value is 1120 and equity is $1120 - 400 = 720$.
3. Levered cost of equity: $r_E = r_U + (r_U - r_D)(1 - T) D/E = 0.10 + 0.05 \times 0.7 \times 400/720 = 11.944$ percent.
4. Free cash flow to equity is $100 - 400 \times 0.05 \times 0.7 = 86$, and $86 / 0.119444 = 720$.
5. Weighted average cost of capital is $(720/1120) \times 11.944 + (400/1120) \times 5 \times 0.7 = 8.929$ percent, and $100 / 0.089286 = 1120$.
6. Both reconciliation checks (firm value by two methods, equity value by two methods) read zero.

Answer: Firm value 1120, equity 720, cost of equity 11.94%, weighted average cost of capital 8.93%. All three methods agree.

**Now you, with some steps given.** Book equity today is 500. Earnings are 80 in year 1 and 90 in year 2. The firm pays a dividend of 30 in year 1 and at the end of year 2 pays out year 2 earnings plus all remaining book equity. The cost of equity is 10%. Value the equity by the dividend discount model and by residual income, to two decimals, and show the difference is zero.

1. Book equity at the end of year 1 is $500 + 80 - 30 = 550$, so the year 2 dividend is $90 + 550 = 640$.
2. Dividend discount value is $30/1.1 + 640/1.1^2$.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why several valuation methods applied to one forecast must agree, and how you use that fact as an audit check in the full integrated valuation build.

Sit it: `make sit UNIT=FIN-501/holden/u01`
