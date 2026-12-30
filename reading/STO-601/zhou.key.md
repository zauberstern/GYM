# A Practical Guide to Quantitative Finance Interviews: Answer Key

`STO-601` · [assignment sheets](zhou.md) · [test forms](zhou.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Brain teasers, calculus and linear algebra

**Opening questions**

1. No. Each domino covers one black and one white square, but opposite corners have the same colour, so 32 squares of one colour face 30 of the other.
2. Write $x^x = e^{x ln x}$, so the derivative is $x^x(ln x + 1)$, zero at $x = 1/e$, which is the minimum.

**The steps left to you**

1. Count the multiples of 5, then of 25, then of 125.
2. Add them.

Answer: $25 + 5 + 1 = 31$.

**Form A**

- **a1.** Zeros: $80 + 16 + 3 = 99$. A locker ends open when it has an odd number of divisors, that is, when its number is a square: 20 lockers.
- **a2.** The correlation matrix must be positive semidefinite, which gives $0.8 \cdot 0.6 \pm \sqrt{(1 - 0.64)(1 - 0.36)} = 0.48 \pm 0.48$. The range is 0 to 0.96.

**Form B**

- **b1.** Zeros: $130 + 26 + 5 + 1 = 162$. Lockers with square numbers end open: 25, since $25^2 = 625$ and $26^2 = 676$.
- **b2.** $0.36 \pm \sqrt{0.64 \cdot 0.64} = 0.36 \pm 0.64$. The range is $-0.28$ to 1.

**Explanation: one point for each**

- Restate the problem aloud and settle what is ambiguous before computing.
- Solve the smallest case, then the next, and look for the pattern or the recursion.
- Look for a quantity that never changes, a symmetry or a parity.
- State a plan and a rough bound before the algebra, so that an error has something to collide with.
- Check the answer against an extreme case, and say plainly when a step is a guess.

## u02: Probability at the whiteboard

**Opening questions**

1. 6. With $a$ from the start and $b$ after one head: $a = 1 + b/2 + a/2$ and $b = 1 + a/2$, so $a = 6$.
2. $\frac{n}{n+1}$: the $n$ points cut the interval into $n+1$ gaps with equal expected length.

**The steps left to you**

1. Write the expected wait for each new face.
2. Add the six waits.

Answer: $6(1 + \frac{1}{2} + \frac{1}{3} + \frac{1}{4} + \frac{1}{5} + \frac{1}{6}) = 14.7$.

**Form A**

- **a1.** HHH: $2 + 4 + 8 = 14$. HTH overlaps itself only in its last letter: $8 + 2 = 10$. Setting up the states and solving gives the same.
- **a2.** The complement is two triangles of side $\frac{3}{4}$: $1 - \frac{9}{16} = \frac{7}{16}$. Expected distance $\int_0^1 2d(1-d) dd = \frac{1}{3}$.

**Form B**

- **b1.** Two sixes: $6 + 36 = 42$. Six then five has no overlap with itself: 36.
- **b2.** They miss each other with probability $(\frac{5}{6})^2$, so they meet with probability $\frac{11}{36}$. The expected gap is one third of an hour, 20 minutes.

**Explanation: one point for each**

- Linearity holds without independence, so a count is best written as a sum of indicator variables.
- Conditioning on the first step turns an unknown expectation into an equation or a small system.
- Symmetry replaces an integral when the parts are interchangeable, as with gaps between uniform points.
- Each tool is matched to an example that it fits.
- The answer is checked against a small case or a bound.

## u03: Random walks, Markov chains and optimal stopping

**Opening questions**

1. $\frac{b}{a+b}$. The stake is a martingale, so $a = (a+b)(1-p)$, where $p$ is the probability of ruin.
2. A bounded stopping time is enough, or a stopped process that stays bounded. Doubling the stake until the first win fails: it always ends one ahead, but needs unlimited time and credit.

**The steps left to you**

1. Use the first for the probability.
2. Use the second for the expected time.

Answer: $\frac{7}{10}$, and $E[T] = E[S_T^2] = 0.7 \cdot 9 + 0.3 \cdot 49 = 21$.

**Form A**

- **a1.** $(\frac{2}{3})^{S_n}$ is a martingale. $P = (1 - (\frac{2}{3})^2)/(1 - (\frac{2}{3})^5) = \frac{135}{211} = 0.640$.
- **a2.** One roll: 2.5. Two: keep 3 or 4, $\frac{7}{4} + \frac{1}{2} \cdot 2.5 = 3$. Three: keep 4 (a 3 is worth the same as rolling on), $\frac{4}{4} + \frac{3}{4} \cdot 3 = 3.25$.

**Form B**

- **b1.** $1.5^{S_n}$ is a martingale. $P = (1.5^3 - 1)/(1.5^6 - 1) = 1/(1.5^3 + 1) = \frac{8}{35} = 0.229$.
- **b2.** One roll: 4.5. Two: keep 5 to 8, $\frac{26}{8} + \frac{1}{2} \cdot 4.5 = 5.5$. Three: keep 6, 7 or 8 on the first roll, $\frac{21}{8} + \frac{5}{8} \cdot 5.5 = 6.0625$.

**Explanation: one point for each**

- The question asks for an exit probability or an expected time of a process that stops at a boundary.
- For a fair walk the position is a martingale, and the position squared minus time is another.
- For a biased walk an exponential of the position is a martingale; its base is the ratio of the down and up probabilities.
- Optional stopping equates the starting value with the expected value at the stop, once a condition for it has been checked.
- If the choice of when to stop belongs to the player, use backward induction instead.

## u04: Options, hedging and simulation

**Opening questions**

1. $c - p = S - Ke^{-rT}$. A call bought and a put sold pay $S_T - K$ in every case, which is also what a share financed by a loan of $Ke^{-rT}$ pays.
2. Keep the first. Replace the kept item by the $k$-th with probability $1/k$. By induction, after $n$ items each has been kept with probability $1/n$.

**The steps left to you**

1. Find the standard deviation $\sqrt{p(1-p)}$ of one point.
2. Multiply by 4 and divide by the square root of the number of points.

Answer: $4 \cdot 0.4105/100 = 0.0164$.

**Form A**

- **a1.** $0.4 \cdot 200 \cdot 0.25 \cdot 0.5 = 10$. With $1/\sqrt{2\pi} = 0.3989$ the call is 9.97. At zero rates the put costs the same, so the straddle is 19.95.
- **a2.** $m = \sqrt{2 \cdot 0.10/0.02} = \sqrt{10} = 3.16$. Profit: $\frac{1}{2} \cdot 0.02 \cdot 25 - 0.10 = 0.15$.

**Form B**

- **b1.** $0.4 \cdot 80 \cdot 0.40 \cdot 0.25 = 3.2$. With 0.3989 the call is 3.19 and the straddle 6.38.
- **b2.** $m = \sqrt{2 \cdot 0.04/0.05} = \sqrt{1.6} = 1.26$. Profit: $\frac{1}{2} \cdot 0.05 - 0.04 = -0.015$, a loss.

**Explanation: one point for each**

- The hedge removes the direction of the stock, so the first-order term is gone.
- What remains is gamma times half the squared move, which is never negative for a bought option.
- Against it stands time decay, which is the price paid for that gamma.
- Over the life of the option the position gains when realised volatility exceeds the volatility paid for, weighted by gamma along the path.
- Discrete hedging and trading costs add noise and a drag that the continuous model leaves out.
