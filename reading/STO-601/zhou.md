# A Practical Guide to Quantitative Finance Interviews: Assignment Sheets

`STO-601` · Xinfeng Zhou · Self-published, 2020, ISBN 9781735028804 · [course reading page](README.md) · [test forms](zhou.tests.md) · [answer key](zhou.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Brain teasers, calculus and linear algebra

`STO-601/zhou/u01` · read: Chapters 2 and 3 (brain teasers; calculus and linear algebra). Confirm the chapter numbers when the book arrives · 10 hours

The edition's own exercises: The printed problems of the chapter, each tried for at least ten minutes before the solution is read

**Before reading, attempt these two questions.**

1. Two opposite corner squares are cut from a chessboard. Can 31 dominoes cover what is left?
2. Differentiate $x^x$ for $x > 0$ and find where it is smallest.

**Worked example.** You have two identical glass balls and a building of 45 floors. What is the smallest number of drops that always finds the highest safe floor?

1. Suppose $n$ drops suffice. If the first ball breaks on the first drop, the second must search every floor below it one by one, so the first drop is from floor $n$.
2. If it survives, $n-1$ drops are left, so go up $n-1$ floors, then $n-2$, and so on.
3. The floors covered are $n + (n-1) + ... + 1 = n(n+1)/2$, which must be at least 45.
4. $9 \cdot 10/2 = 45$, so nine drops suffice, and eight cover only 36.

Answer: 9 drops.

**Now you, with some steps given.** How many zeros does $125!$ end in?

1. Each zero needs a factor 10; factors of 2 are plentiful, so count factors of 5.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how you attack a problem you have never seen while someone watches.

Sit it: `make sit UNIT=STO-601/zhou/u01`

<a id="u02"></a>

## u02: Probability at the whiteboard

`STO-601/zhou/u02` · read: Chapter 4 (probability theory). Confirm the chapter number when the book arrives · 10 hours

The edition's own exercises: The printed problems of the chapter, each tried for at least ten minutes before the solution is read

**Before reading, attempt these two questions.**

1. A fair coin is tossed until two heads appear in a row. What is the expected number of tosses?
2. What is the expected value of the largest of $n$ independent uniform numbers on $[0, 1]$?

**Worked example.** A stick is broken at two independent uniform points. What is the probability that the three pieces form a triangle?

1. A triangle needs every piece shorter than one half.
2. Let the breaks be $x$ and $y$ in the unit square and take $x < y$: the conditions are $x < \frac{1}{2}$, $y > \frac{1}{2}$ and $y - x < \frac{1}{2}$.
3. These cut a triangle of area $\frac{1}{8}$ from the half square. The case $y < x$ adds the same.

Answer: $\frac{1}{4}$.

**Now you, with some steps given.** How many rolls of a fair die does it take on average to see all six faces?

1. After $k$ faces have been seen, the next roll shows a new one with probability $(6-k)/6$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain the three tools that solve most expectation problems, with an example of each.

Sit it: `make sit UNIT=STO-601/zhou/u02`

<a id="u03"></a>

## u03: Random walks, Markov chains and optimal stopping

`STO-601/zhou/u03` · read: Chapter 5 (stochastic process and stochastic calculus): Markov chains, martingales and random walks, dynamic programming. Confirm the chapter number when the book arrives · 10 hours

The edition's own exercises: The printed problems of the chapter, each tried for at least ten minutes before the solution is read

**Before reading, attempt these two questions.**

1. A fair game is played one euro at a time from a stake of $a$ until the stake reaches $a + b$ or zero. What is the probability of ruin?
2. Name a condition under which a martingale can be stopped and still has its starting mean, and an example that fails.

**Worked example.** You may roll a fair die up to three times and are paid the last roll in euros. You may stop after any roll. What is the game worth?

1. Work backwards. With one roll left the game is worth 3.5.
2. With two left, keep 4, 5 or 6 and otherwise roll on: $\frac{15}{6} + \frac{1}{2} \cdot 3.5 = 4.25$.
3. With three left, keep only 5 or 6: $\frac{11}{6} + \frac{4}{6} \cdot 4.25 = 4.667$.

Answer: $\frac{14}{3} = 4.67$ euros.

**Now you, with some steps given.** A fair random walk starts at 0 and stops at $+3$ or $-7$. Find the probability that it stops at $+3$ and the expected number of steps.

1. $S_n$ and $S_n^2 - n$ are martingales.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how to recognise a problem that a martingale solves, and how to find the martingale.

Sit it: `make sit UNIT=STO-601/zhou/u03`

<a id="u04"></a>

## u04: Options, hedging and simulation

`STO-601/zhou/u04` · read: Chapters 6 and 7 (finance; algorithms and numerical methods). Confirm the chapter numbers when the book arrives · 10 hours

The edition's own exercises: The printed problems of the chapter, each tried for at least ten minutes before the solution is read

**Before reading, attempt these two questions.**

1. State put-call parity for European options on a stock without dividends, and the portfolio argument behind it.
2. A stream of items of unknown length passes once. How do you keep one item chosen uniformly, using constant memory?

**Worked example.** A delta-hedged option position has gamma 0.04 per share and loses 0.05 a day through time decay. The stock moves by 2 in a day. Find the day's profit and the move at which the day breaks even. Take the interest rate as zero.

1. The hedge removes the first-order term, so the profit is $\frac{1}{2} \Gamma (\Delta S)^2$ plus the time decay.
2. $\frac{1}{2} \cdot 0.04 \cdot 4 - 0.05 = 0.03$.
3. Break-even: $\frac{1}{2} \cdot 0.04 \cdot m^2 = 0.05$, so $m = \sqrt{2.5} = 1.58$.

Answer: Profit 0.03; the day breaks even at a move of 1.58 in either direction.

**Now you, with some steps given.** You estimate $\pi$ from 10,000 random points in the unit square by counting those inside the quarter circle. What is the standard error?

1. Each point is inside with probability $p = \pi/4$, and the estimate is 4 times the observed share.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain what a trader who buys an option and hedges it every day is really betting on.

Sit it: `make sit UNIT=STO-601/zhou/u04`
