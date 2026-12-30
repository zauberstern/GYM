# Excel Modeling in Corporate Finance: Answer Key

`FIN-501` · [assignment sheets](holden.md) · [test forms](holden.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Cost of capital and equivalent valuation methods

**Opening questions**

1. Interest is deductible, so each unit of interest costs the firm only one minus the tax rate after tax. Payments to shareholders are not deductible. Free cash flow to the firm is computed as if there were no debt, so the tax saving has to enter through the discount rate.
2. Adjusted present value discounts the unlevered flows at the unlevered cost of capital and adds the present value of the tax shield as a separate term. The weighted average cost method leaves the flows unlevered and lowers the discount rate by using the after-tax cost of debt.

**The steps left to you**

1. Residual income of a year is earnings less 10% of opening book equity: compute it for both years.
2. Residual income value is book equity today plus the present value of the two residual incomes.
3. Take the difference of the two values.

Answer: Dividend discount value 556.20. Residual incomes 30 and 35; value $500 + 30/1.1 + 35/1.21 = 556.20$. Difference 0.

**Form A**

- **a1.** Equity 1000, so weights are 2/3 and 1/3. Cost of equity $3.5 + 1.1 \times 5.5 = 9.55$ percent. Weighted average cost $9.55 \times 2/3 + 6 \times 0.75 \times 1/3 = 7.8667$ percent. Enterprise value $90 / (0.078667 - 0.025) = 1677.02$ million. Equity 1177.02 million, 29.43 per share.
- **a2.** Unlevered value 1250, tax shield 125, firm value 1375, equity 875. Free cash flow to equity $150 - 30 \times 0.75 = 127.5$. Cost of equity $12 + 6 \times 0.75 \times 500/875 = 14.57$ percent. Weighted average cost $150 / 1375 = 10.91$ percent. Checks: $127.5 / 0.145714 - 875 = 0$ and $150 / 0.109091 - 1375 = 0$.

**Form B**

- **b1.** Equity 1800, so weights are 0.6 and 0.4. Cost of equity $2.5 + 1.4 \times 6 = 10.90$ percent. Weighted average cost $10.9 \times 0.6 + 5.5 \times 0.7 \times 0.4 = 8.08$ percent. Enterprise value $200 / (0.0808 - 0.03) = 3937.01$ million. Equity 2737.01 million, 18.25 per share.
- **b2.** Unlevered value 2666.67, tax shield 160, firm value 2826.67, equity 2026.67. Free cash flow to equity $240 - 40 \times 0.8 = 208$. Cost of equity $9 + 4 \times 0.8 \times 800/2026.67 = 10.26$ percent. Weighted average cost $240 / 2826.67 = 8.49$ percent. Checks: $208 / 0.102632 - 2026.67 = 0$ and $240 / 0.084906 - 2826.67 = 0$.

**Explanation: one point for each**

- All methods value the same cash flows; they differ only in which flow is discounted and at which rate.
- Adjusted present value adds the tax shield as a separate term; the weighted average cost method puts it into the discount rate through the after-tax cost of debt.
- Free cash flow to equity, dividends and residual income value the equity directly at the levered cost of equity; adding debt gives firm value.
- The levered cost of equity and the weights must be consistent with the values the model itself produces, otherwise the methods drift apart.
- In the workbook each pair of methods gets a difference cell on the audit sheet, and the build is finished only when every difference is zero within the stated tolerance.
