# FIN-501: Reading and Problem Sets

Generated from [`literature/FIN-501.json`](../../literature/FIN-501.json). Course page: [`excel-portfolio/README.md`](../../excel-portfolio/README.md). How a unit is worked: [`reading/README.md`](../README.md).

The reading supplies the mechanics the four timed builds need: linked statements and free cash flow, cost of capital and reconciling valuation methods, portfolio mathematics, and option pricing. Every problem is a small build or calculation with exact check values, so that the practice builds start from formulas already known by hand.

3 core source(s), 5 units, 15 of the course's 60 hours. A sitting is 15 points; 12 passes.

## Sources

| Source | Authors | Kind | Tier | Why it is listed | Reading guide |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [Building Financial Models with Microsoft Excel: A Guide for Business Professionals](proctor.md) | K. Scott Proctor | book | Core | The structural template for the three-statement engine and the free cash flow bridge that the first and fourth build tiers start from. | [guide](../../excel-portfolio/docs/resources/proctor-financial-models.md) |
| [Excel Modeling in Corporate Finance](holden.md) | Craig W. Holden | book | Core | Cost of capital and the five valuation methods that must reconcile on the audit sheet of the integrated valuation build. | [guide](../../excel-portfolio/docs/resources/holden-corporate-finance.md) |
| [Advanced Modelling in Finance using Excel and VBA](jackson_staunton.md) | Mary Jackson and Mike Staunton | book | Core | Portfolio mean and variance on a worksheet, binomial trees and Black-Scholes with Greeks: the numerical content of the options build. | [guide](../../excel-portfolio/docs/resources/jackson-staunton.md) |
| Option Pricing Models and Volatility Using Excel-VBA | Fabrice Douglas Rouah and Gregory Vainberg | book | Reference | Consulted for implied volatility and model-free volatility in the options workbook; none of it is needed for a timed tier. | [guide](../../excel-portfolio/docs/resources/rouah-vainberg-options-vol.md) |
| Dynamic Hedging: Managing Vanilla and Exotic Options | Nassim Nicholas Taleb | book | Reference | Background on discrete hedging for the hedging sheet of the options workbook; not part of any timed tier. | [guide](../../excel-portfolio/docs/resources/taleb-dynamic-hedging.md) |
| Reverse Engineering Deals on Wall Street with Microsoft Excel | Keith A. Allman | book | Reference | Consulted for liability waterfalls when the debt waterfall of the leveraged buyout tier needs a second treatment. | [guide](../../excel-portfolio/docs/resources/allman-reverse-engineering.md) |
| Excel Cookbook: Recipes for Mastering Microsoft Excel | Dawn Griffiths | book | Reference | Looked up for current Excel functions (dynamic arrays, LET, LAMBDA, XLOOKUP) while practising keyboard-only builds. | [guide](../../excel-portfolio/docs/resources/griffiths-excel-cookbook.md) |
| Modern Data Analytics in Excel | George Mount | book | Reference | Consulted for Power Query and the data model in the analytics workbook, which is not one of the four timed tiers. | [guide](../../excel-portfolio/docs/resources/mount-modern-data-analytics.md) |
| Practical Portfolio Performance Measurement and Attribution | Carl R. Bacon | book | Reference | Serves only the stretch goal, the attribution workbook built in a fifth session; consulted then. | [guide](../../excel-portfolio/docs/resources/09-bacon-portfolio-performance-attribution.md) |
| The FAST Standard, version 02c (July 2019) | FAST Standard Organisation | standard | Reference | The structural rules the course's modelling standard follows; checked when a layout decision is in doubt. |  |
| Financial Modeling Guide: Color Coding | Wall Street Prep | standard | Reference | Source of the font colour convention for inputs, formulas and links in the modelling standard. |  |
| The Pricing of Options and Corporate Liabilities (Journal of Political Economy 81, 1973) | Fischer Black and Myron Scholes | paper | Reference | Original source of the closed-form price used in the options tier; cited in the workbook, read through Jackson and Staunton. |  |
| Option Pricing: A Simplified Approach (Journal of Financial Economics 7, 1979) | John C. Cox, Stephen A. Ross and Mark Rubinstein | paper | Reference | Original source of the binomial tree used in the options tier; cited in the workbook, read through Jackson and Staunton. |  |
| Equity Valuation Using Multiples (Journal of Accounting Research 40, 2002) | Jing Liu, Doron Nissim and Jacob Thomas | paper | Reference | Evidence behind the forward earnings multiples on the comparables sheet of the integrated valuation. |  |
| The Valuation of Cash Flow Forecasts: An Empirical Analysis (Journal of Finance 50, 1995) | Steven N. Kaplan and Richard S. Ruback | paper | Reference | Evidence that discounted cash flow values track transaction prices; cited in the valuation case notes. |  |
| Equity Risk Premiums (ERP): Determinants, Estimation, and Implications: The 2026 Edition | Aswath Damodaran | paper | Reference | Source of the equity risk premium input and its method; consulted when the cost of capital inputs are refreshed. |  |
| A Five-Factor Asset Pricing Model (Journal of Financial Economics 116, 2015) | Eugene F. Fama and Kenneth R. French | paper | Not used | Belongs to the portfolio and risk workbook, which is not one of the four timed tiers. |  |
| A Closed-Form Solution for Options with Stochastic Volatility (Review of Financial Studies 6, 1993) | Steven L. Heston | paper | Not used | The course folder lists this pricing model as deferred; nothing in the pass bar uses it. |  |
| Discretely Adjusted Option Hedges (Journal of Financial Economics 8, 1980) | Phelim P. Boyle and David Emanuel | paper | Not used | Supports the discrete hedging sheet only, which no timed tier rebuilds. |  |
| Option Pricing and Replication with Transaction Costs (Journal of Finance 40, 1985) | Hayne E. Leland | paper | Not used | Supports the discrete hedging sheet only, which no timed tier rebuilds. |  |

## Core sources, unit by unit

### Building Financial Models with Microsoft Excel: A Guide for Business Professionals

K. Scott Proctor. John Wiley and Sons, 2010, second edition. Local file, not tracked. Unit pointers: checked against the local copy's table of contents. Prepares: the public artifact, the recorded defence, the readiness check.

[Assignment sheets](proctor.md) · [test forms](proctor.tests.md) · [answer key](proctor.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `FIN-501/proctor/u01` | [From the operating budget to three linked statements](proctor.md#u01) | Chapters 2 to 8: sales and collections, cost of goods sold and purchases, operating expenses, income statement, capital and cash budget, balance sheet, consolidated statements | 3 | Q2, week 3 |
| `FIN-501/proctor/u02` | [Free cash flow, discounting and sensitivity](proctor.md#u02) | Chapter 9 (free cash flows and dashboard), Chapter 10 (sensitivity analysis), Chapter 13 (valuation) | 3 | Q2, week 5 |

### Excel Modeling in Corporate Finance

Craig W. Holden. Pearson, 2015, fifth edition, global edition. Local file, not tracked. Unit pointers: checked against the local copy's table of contents. Prepares: the public artifact, the recorded defence, the readiness check.

[Assignment sheets](holden.md) · [test forms](holden.tests.md) · [answer key](holden.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `FIN-501/holden/u01` | [Cost of capital and equivalent valuation methods](holden.md#u01) | Chapter 8 (estimating the cost of capital), Chapter 10 (firm and project valuation, five equivalent methods), Chapter 13 (capital structure, Modigliani-Miller with corporate taxes) | 3 | Q2, week 7 |

### Advanced Modelling in Finance using Excel and VBA

Mary Jackson and Mike Staunton. John Wiley and Sons, 2001, first edition. Local file, not tracked. Unit pointers: checked against the local copy's table of contents. Prepares: the public artifact, the recorded defence, the readiness check.

[Assignment sheets](jackson_staunton.md) · [test forms](jackson_staunton.tests.md) · [answer key](jackson_staunton.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `FIN-501/jackson_staunton/u01` | [Portfolio mean and variance, beta and value at risk](jackson_staunton.md#u01) | Section 2.13 (matrix algebra and related functions), Chapter 6 (portfolio optimisation, sections 6.1 to 6.3 and 6.6 to 6.9), Chapter 7 (asset pricing, sections 7.1 to 7.5) | 3 | Q2, week 9 |
| `FIN-501/jackson_staunton/u02` | [Binomial trees, Black-Scholes and put-call parity](jackson_staunton.md#u02) | Chapter 9 (sections 9.4 to 9.6 and 9.8), Chapter 10 (binomial trees, sections 10.4 and 10.9), Chapter 11 (Black-Scholes formula, sections 11.1, 11.2 and 11.4) | 3 | Q2, week 11 |
