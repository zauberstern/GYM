# A Practical Guide to Quantitative Finance Interviews: Test Forms

`STO-601` · [assignment sheets](zhou.md) · [answer key](zhou.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Brain teasers, calculus and linear algebra

`STO-601/zhou/u01`

**Form A**

- **a1.** How many zeros does $400!$ end in? And: 400 closed lockers are toggled by 400 people, person $k$ toggling every $k$-th locker. How many end open?
- **a2.** The correlation of $X$ and $Y$ is 0.8 and that of $Y$ and $Z$ is 0.6. What values can the correlation of $X$ and $Z$ take?

**Form B**

- **b1.** How many zeros does $650!$ end in? And: 650 closed lockers are toggled by 650 people, person $k$ toggling every $k$-th locker. How many end open?
- **b2.** The correlation of $X$ and $Y$ is 0.6 and that of $Y$ and $Z$ is also 0.6. What values can the correlation of $X$ and $Z$ take?

**Explain (both forms).** Explain how you attack a problem you have never seen while someone watches.

## u02: Probability at the whiteboard

`STO-601/zhou/u02`

**Form A**

- **a1.** A fair coin is tossed until a pattern appears. Find the expected number of tosses for HHH and for HTH.
- **a2.** Two points are chosen independently and uniformly on $[0, 1]$. Find the probability that they are closer than $\frac{1}{4}$, and their expected distance.

**Form B**

- **b1.** A fair die is rolled until a pattern appears. Find the expected number of rolls for two sixes in a row, and for a six followed at once by a five.
- **b2.** Two people arrive independently and uniformly within the same hour and each waits ten minutes. Find the probability that they meet, and the expected time between their arrivals.

**Explain (both forms).** Explain the three tools that solve most expectation problems, with an example of each.

## u03: Random walks, Markov chains and optimal stopping

`STO-601/zhou/u03`

**Form A**

- **a1.** A walk steps up with probability 0.6 and down with probability 0.4. It starts at 2 and stops at 0 or 5. Find the probability that it stops at 5.
- **a2.** You may roll a fair four-sided die up to three times and are paid the last roll. What is the game worth, and when do you stop?

**Form B**

- **b1.** A walk steps up with probability 0.4 and down with probability 0.6. It starts at 3 and stops at 0 or 6. Find the probability that it stops at 6.
- **b2.** You may roll a fair eight-sided die up to three times and are paid the last roll. What is the game worth, and when do you stop?

**Explain (both forms).** Explain how to recognise a problem that a martingale solves, and how to find the martingale.

## u04: Options, hedging and simulation

`STO-601/zhou/u04`

**Form A**

- **a1.** Estimate in your head, then exactly to two decimals from $c \approx S\sigma\sqrt{T/(2\pi)}$, the at-the-money call and straddle on a stock at 200 with volatility 0.25 and three months to run. Take the interest rate as zero.
- **a2.** A delta-hedged position has gamma 0.02 and loses 0.10 a day through time decay. Find the break-even daily move and the profit on a move of 5. Take the interest rate as zero.

**Form B**

- **b1.** Estimate in your head, then exactly to two decimals from $c \approx S\sigma\sqrt{T/(2\pi)}$, the at-the-money call and straddle on a stock at 80 with volatility 0.40 and $T = \frac{1}{16}$ of a year. Take the interest rate as zero.
- **b2.** A delta-hedged position has gamma 0.05 and loses 0.04 a day through time decay. Find the break-even daily move and the profit on a move of 1. Take the interest rate as zero.

**Explain (both forms).** Explain what a trader who buys an option and hedges it every day is really betting on.
