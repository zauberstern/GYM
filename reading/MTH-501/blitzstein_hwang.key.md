# Introduction to Probability: Answer Key

`MTH-501` · [assignment sheets](blitzstein_hwang.md) · [test forms](blitzstein_hwang.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Counting and the naive definition of probability

**Opening questions**

1. $\binom{8}{3} = 56$ committees; $8 \cdot 7 \cdot 6 = 336$ ways to fill the posts. The second is $3! = 6$ times the first because order matters.
2. $P(A)+P(B)+P(C) - P(A \cap B) - P(A \cap C) - P(B \cap C) + P(A \cap B \cap C)$. The pair terms remove what the singles counted twice; the triple term restores what was then removed once too often.

**The steps left to you**

1. Count the suit choices for the triple and for the pair.
2. Multiply the four factors and divide by the number of hands; reduce the fraction.

Answer: $13 \cdot 4 \cdot 12 \cdot 6 = 3744$ hands, so the probability is $\frac{6}{4165} \approx 0.00144$.

**Form A**

- **a1.** Complement: no officer means all 4 come from the other 8, $\binom{8}{4}/\binom{10}{4} = 70/210$. Answer $1 - \frac{1}{3} = \frac{2}{3}$.
- **a2.** Singles: $150+120+100$. Pairs use least common multiples 20, 12 and 30: $30+50+20$. Triple uses 60: 10. Count $370-100+10 = 280$, probability $\frac{280}{600} = \frac{7}{15}$.

**Form B**

- **b1.** Complement: $\binom{9}{5}/\binom{12}{5} = 126/792 = \frac{7}{44}$. Answer $\frac{37}{44}$.
- **b2.** Singles: $150+90+60$. Each pair has least common multiple 30, giving $30+30+30$; the triple also gives 30. Count $300-90+30 = 240$, probability $\frac{240}{900} = \frac{4}{15}$.

**Explanation: one point for each**

- The naive definition needs a finite sample space whose outcomes are equally likely.
- Probability is then favourable outcomes over all outcomes, so both must be counted in the same way.
- Ordered counting uses the multiplication rule; dividing by the number of orderings gives the unordered count.
- Overcounting is found by asking whether two different sequences of choices produce the same outcome.
- At least one is usually easiest through the complement or, for overlapping events, inclusion-exclusion.

## u02: Conditional probability, Bayes' rule and independence

**Opening questions**

1. It does not. $P = \frac{0.01 \cdot 0.95}{0.01 \cdot 0.95 + 0.99 \cdot 0.05} = \frac{19}{118} \approx 0.1610$. Most positives come from the large healthy group.
2. $P(A \cap B) = 0.5 + 0.4 - 0.7 = 0.2 = P(A)P(B)$, so yes.

**The steps left to you**

1. Find the probability that a driver is low risk and makes no claim.
2. Divide by 0.945 and reduce the fraction.

Answer: $\frac{0.5 \cdot 0.98}{0.945} = \frac{14}{27} \approx 0.5185$

**Form A**

- **a1.** $\frac{0.20 \cdot 0.05}{0.20 \cdot 0.05 + 0.30 \cdot 0.03 + 0.50 \cdot 0.01} = \frac{0.010}{0.024} = \frac{5}{12}$.
- **a2.** $P(\mathrm{both\ red}) = \frac{4}{10} \cdot \frac{3}{9} = \frac{2}{15}$ and $P(\mathrm{at\ least\ one\ red}) = 1 - \frac{6}{10} \cdot \frac{5}{9} = \frac{2}{3}$. The ratio is $\frac{1}{5}$.

**Form B**

- **b1.** $\frac{0.25 \cdot 0.12}{0.25 \cdot 0.12 + 0.45 \cdot 0.04 + 0.30 \cdot 0.06} = \frac{0.030}{0.066} = \frac{5}{11}$.
- **b2.** $P(\mathrm{both\ red}) = \frac{5}{12} \cdot \frac{4}{11} = \frac{5}{33}$ and $P(\mathrm{at\ least\ one\ red}) = 1 - \frac{7}{12} \cdot \frac{6}{11} = \frac{15}{22}$. The ratio is $\frac{2}{9}$.

**Explanation: one point for each**

- The two probabilities condition on different events and so have different denominators.
- Bayes' rule links them through the prior probability of the condition.
- When the condition is rare, false positives from the large unaffected group outnumber true positives.
- The law of total probability gives the overall chance of a positive result, which is the denominator.
- Each new piece of evidence updates the prior to a posterior, which becomes the prior for the next update.

## u03: Discrete random variables and the named discrete distributions

**Opening questions**

1. Mean 3, variance 2.1. Without replacement the mean stays at 3 and the variance shrinks (the hypergeometric finite population correction).
2. Poisson with mean $1000 \cdot 0.002 = 2$, because there are many trials and each has a small success probability.

**The steps left to you**

1. Find $P(N \ge 1)$ from the complement.
2. Divide, because the event $N = 2$ lies inside the event $N \ge 1$.

Answer: $\frac{4.5e^{-3}}{1 - e^{-3}} \approx 0.2358$

**Form A**

- **a1.** The first 7 trials hold exactly 2 successes and trial 8 succeeds: $\binom{7}{2}(0.2)^3(0.8)^5 \approx 0.0551$. Expected trials: $3/0.2 = 15$.
- **a2.** $P(X=1) = \binom{5}{1}\binom{15}{3}/\binom{20}{4} = \frac{455}{969} \approx 0.4696$. $E(X) = 4 \cdot \frac{5}{20} = 1$. $\mathrm{Var}(X) = 4 \cdot \frac{1}{4} \cdot \frac{3}{4} \cdot \frac{16}{19} = \frac{12}{19}$.

**Form B**

- **b1.** $\binom{9}{3}(0.25)^4(0.75)^6 \approx 0.0584$. Expected trials: $4/0.25 = 16$.
- **b2.** $P(X=2) = \binom{10}{2}\binom{15}{3}/\binom{25}{5} = \frac{195}{506} \approx 0.3854$. $E(X) = 5 \cdot \frac{10}{25} = 2$. $\mathrm{Var}(X) = 5 \cdot \frac{2}{5} \cdot \frac{3}{5} \cdot \frac{20}{24} = 1$.

**Explanation: one point for each**

- Binomial counts successes in a fixed number of independent trials with the same success probability.
- Hypergeometric counts successes when sampling without replacement; it has the binomial mean and a smaller variance.
- Geometric and negative binomial fix the number of successes and count the trials or failures needed.
- Poisson is the limit of the binomial when the number of trials grows and the success probability shrinks with the mean held fixed.
- Linearity of expectation with indicator variables gives the means of all of them without summing the probability function.

## u04: Continuous random variables: densities, the uniform, normal and exponential

**Opening questions**

1. $e^{-6/4} = e^{-1.5} \approx 0.2231$.
2. $P(Z > 2) = 1 - \Phi(2) \approx 0.0228$.

**The steps left to you**

1. Integrate $12(x^2 - x^3)$ from 0 to $\frac{1}{2}$.
2. Integrate $12(x^3 - x^4)$ from 0 to 1 for the mean.

Answer: $c = 12$, $P(X < \frac{1}{2}) = \frac{5}{16}$, $E(X) = \frac{3}{5}$.

**Form A**

- **a1.** Memoryless: $1 - e^{-2/5} \approx 0.3297$. Median: $5\ln 2 \approx 3.4657$ years.
- **a2.** $\Phi(1.5) - \Phi(-1.25) \approx 0.8275$. Percentile: $2000 + 1.2816 \cdot 400 \approx 2513$ EUR.

**Form B**

- **b1.** Memoryless: $1 - e^{-6/8} \approx 0.5276$. Median: $8\ln 2 \approx 5.5452$ years.
- **b2.** $\Phi(2) - \Phi(-1) \approx 0.8186$. Percentile: $50 + 1.6449 \cdot 8 \approx 63.16$.

**Explanation: one point for each**

- The survival function is $P(X > x) = e^{-\lambda x}$.
- Memoryless means $P(X > s + t \mid X > s) = P(X > t)$ for all $s, t \ge 0$.
- It follows because $e^{-\lambda(s+t)}/e^{-\lambda s} = e^{-\lambda t}$.
- The failure rate is constant, so a used component is as good as a new one.
- The exponential is the only continuous distribution on the positive half-line with this property; the geometric is its discrete counterpart.

## u05: Moments, variance and moment generating functions

**Opening questions**

1. $E(X^2) = 4 + 3^2 = 13$. $\mathrm{Var}(2X - 5) = 4 \cdot 4 = 16$; the shift does not matter.
2. $M'(0) = E(X)$ and $M''(0) = E(X^2)$, so $\mathrm{Var}(X) = M''(0) - M'(0)^2$.

**The steps left to you**

1. Compute $E(X)$ and $E(X^2)$ from the three values.
2. Subtract the squared mean.

Answer: $E(X) = 1.7$, $E(X^2) = 5.3$, $\mathrm{Var}(X) = 5.3 - 2.89 = 2.41$.

**Form A**

- **a1.** Payment $Y = \max(X - 200, 0)$. $E(Y) = \int_{200}^{1000} \frac{x - 200}{1000}\,dx = \frac{800^2}{2000} = 320$. $E(Y^2) = \frac{800^3}{3000} = \frac{512000}{3}$. $\mathrm{Var}(Y) = \frac{512000}{3} - 320^2 = \frac{204800}{3} \approx 68266.67$.
- **a2.** $E(X) = \frac{2}{3}$, $E(X^2) = \frac{1}{2}$, $E(X^3) = \frac{2}{5}$. Variance $\frac{1}{18}$. Third central moment $\frac{2}{5} - 3 \cdot \frac{2}{3} \cdot \frac{1}{2} + 2 \cdot \frac{8}{27} = -\frac{1}{135}$. Skewness $-\frac{1}{135} \cdot 18^{3/2} \approx -0.5657$.

**Form B**

- **b1.** Payment $Y = \max(X - 100, 0)$. $E(Y) = \frac{400^2}{1000} = 160$. $E(Y^2) = \frac{400^3}{1500} = \frac{128000}{3}$. $\mathrm{Var}(Y) = \frac{128000}{3} - 160^2 = \frac{51200}{3} \approx 17066.67$.
- **b2.** $E(X) = \frac{3}{4}$, $E(X^2) = \frac{3}{5}$, $E(X^3) = \frac{1}{2}$. Variance $\frac{3}{80}$. Third central moment $\frac{1}{2} - 3 \cdot \frac{3}{4} \cdot \frac{3}{5} + 2 \cdot \frac{27}{64} = -\frac{1}{160}$. Skewness $-\frac{1}{160} \cdot \left(\frac{80}{3}\right)^{3/2} \approx -0.8607$.

**Explanation: one point for each**

- $M(t) = E(e^{tX})$, defined when this is finite on an interval around zero.
- Expanding $e^{tX}$ as a power series shows that the coefficient of $t^n/n!$ is $E(X^n)$.
- So the $n$-th derivative at zero is the $n$-th moment.
- For independent $X$ and $Y$, $E(e^{t(X+Y)}) = E(e^{tX})E(e^{tY})$.
- A moment generating function that exists near zero determines the distribution, which is how sums are identified.

## u06: Transformations: change of variables and convolution

**Opening questions**

1. $P(Y \le y) = P(X \le \sqrt{y}) = \sqrt{y}$, so $f_Y(y) = \frac{1}{2\sqrt{y}}$ for $0 < y < 1$.
2. $f_Y(y) = f_X(x)\left|\frac{dx}{dy}\right|$ with $x = g^{-1}(y)$, on the range of $g$.

**The steps left to you**

1. Multiply the density of $U$ at the inverse point by the absolute derivative and state the range of $y$.
2. Recognise the distribution and use its survival function.

Answer: $f_Y(y) = \frac{1}{2}e^{-y/2}$ for $y > 0$: exponential with mean 2. $P(Y > 3) = e^{-1.5} \approx 0.2231$.

**Form A**

- **a1.** $x = 1/y$, $\left|\frac{dx}{dy}\right| = y^{-2}$, so $f_Y(y) = \frac{2}{y} \cdot \frac{1}{y^2} = 2y^{-3}$ for $y > 1$. $P(Y > 2) = \frac{1}{4}$. $E(Y) = \int_1^\infty 2y^{-2}\,dy = 2$.
- **a2.** $f_S(s) = \int_0^s \frac{1}{2}e^{-x/2}e^{-(s-x)}\,dx = e^{-s/2} - e^{-s}$ for $s > 0$. $P(S > 3) = 2e^{-1.5} - e^{-3} \approx 0.3965$.

**Form B**

- **b1.** $f_Y(y) = \frac{3}{y^2} \cdot \frac{1}{y^2} = 3y^{-4}$ for $y > 1$. $P(Y > 2) = \frac{1}{8}$. $E(Y) = \int_1^\infty 3y^{-3}\,dy = \frac{3}{2}$.
- **b2.** $f_S(s) = \int_0^s \frac{1}{3}e^{-x/3}e^{-(s-x)}\,dx = \frac{1}{2}\left(e^{-s/3} - e^{-s}\right)$ for $s > 0$. $P(S > 3) = \frac{3}{2}e^{-1} - \frac{1}{2}e^{-3} \approx 0.5269$.

**Explanation: one point for each**

- Probability is conserved: the chance that $X$ lies in a small interval equals the chance that $Y$ lies in its image.
- The image interval is stretched or squeezed by the derivative of $g$, so the density is divided by that stretch.
- Hence $f_Y(y) = f_X(g^{-1}(y))\left|\frac{d}{dy}g^{-1}(y)\right|$.
- The range of $Y$ must be stated, since the formula holds only on the image of the support of $X$.
- If $g$ is not one-to-one, work through the distribution function or add the contributions of each branch.

## u07: Joint, marginal and conditional distributions

**Opening questions**

1. Yes: it is non-negative and integrates to $\frac{1}{2} + \frac{1}{2} = 1$. $f_X(x) = \int_0^1 (x + y)\,dy = x + \frac{1}{2}$ on $(0, 1)$.
2. No. The region is not a rectangle: knowing $Y = y$ restricts $X$ to $(0, y)$. Independence needs both a factorising formula and a product region.

**The steps left to you**

1. Write the conditional density of $X$ given $Y = y$ as the joint density over the marginal, with its range.
2. Integrate $x$ against it from 0 to $y$.

Answer: $c = 2$; $f_Y(y) = 3y^2$; $f(x \mid y) = \frac{2(x+y)}{3y^2}$ for $0 < x < y$; $E(X \mid Y = y) = \frac{5y}{9}$.

**Form A**

- **a1.** $P(Y > 2X) = \int_0^{1/2}\int_{2x}^{1} 6x\,dy\,dx = \int_0^{1/2} 6x(1 - 2x)\,dx = \frac{3}{4} - \frac{1}{2} = \frac{1}{4}$. Given $X = x$ the density is constant in $y$, so $Y$ is uniform on $(x, 1)$ and $E(Y \mid X = \frac{1}{3}) = \frac{2}{3}$.
- **a2.** $P(Y > X + 1) = \int_0^\infty 2e^{-x}e^{-(x+1)}\,dx = e^{-1} \approx 0.3679$. $f_Y(y) = \int_0^y 2e^{-x-y}\,dx = 2e^{-y}(1 - e^{-y})$ for $y > 0$. $E(Y) = 2\left(1 - \frac{1}{4}\right) = \frac{3}{2}$.

**Form B**

- **b1.** $P(Y > 2X) = \int_0^{1/2} 12x^2(1 - 2x)\,dx = \frac{1}{2} - \frac{3}{8} = \frac{1}{8}$. Given $X = x$, $Y$ is uniform on $(x, 1)$, so $E(Y \mid X = \frac{1}{5}) = \frac{3}{5}$.
- **b2.** $P(Y > X + 1) = \int_0^\infty 6e^{-x} \cdot \frac{1}{2}e^{-2(x+1)}\,dx = e^{-2} \approx 0.1353$. $f_Y(y) = \int_0^y 6e^{-x-2y}\,dx = 6e^{-2y}(1 - e^{-y})$ for $y > 0$. $E(Y) = 6\left(\frac{1}{4} - \frac{1}{9}\right) = \frac{5}{6}$.

**Explanation: one point for each**

- Sketch the support first and shade the part of it where the event holds.
- Choose the order of integration that describes the shaded region with one pair of limits if possible.
- The inner limits may depend on the outer variable; the outer limits are constants.
- A marginal density integrates the other variable over the slice of the support at that value, not over a fixed interval.
- Check the set-up by integrating the density over the whole support and getting 1.

## u08: Covariance, correlation and conditional expectation

**Opening questions**

1. $\mathrm{Var}(X + Y) = 4 + 9 - 4 = 9$ and $\mathrm{Var}(X - Y) = 4 + 9 + 4 = 17$.
2. $E(Y) = E(E(Y \mid X))$ and $\mathrm{Var}(Y) = E(\mathrm{Var}(Y \mid X)) + \mathrm{Var}(E(Y \mid X))$.

**The steps left to you**

1. Put in $E(N) = \mathrm{Var}(N) = 3$, $\mathrm{Var}(X) = 2500$ and $E(X)^2 = 40000$.
2. Take the square root.

Answer: $E(S) = 600$ EUR; $\mathrm{Var}(S) = 7500 + 120000 = 127500$; standard deviation $\approx 357.07$ EUR.

**Form A**

- **a1.** $E(X) = 0.5$, $E(Y) = 0.6$, $E(XY) = 0.4$, so the covariance is $0.1$. Variances $0.25$ and $0.24$; correlation $0.1/\sqrt{0.06} \approx 0.4082$. $\mathrm{Var}(3X - 2Y) = 9(0.25) + 4(0.24) - 12(0.1) = 2.01$.
- **a2.** $E(N) = E(\Lambda) = 3$. $\mathrm{Var}(N) = E(\Lambda) + \mathrm{Var}(\Lambda) = 3 + \frac{16}{12} = \frac{13}{3}$.

**Form B**

- **b1.** $E(X) = E(Y) = 0.4$, $E(XY) = 0.3$, so the covariance is $0.14$. Both variances are $0.24$; correlation $\frac{0.14}{0.24} = \frac{7}{12} \approx 0.5833$. $\mathrm{Var}(2X - 3Y) = 4(0.24) + 9(0.24) - 12(0.14) = 1.44$.
- **b2.** $E(N) = 10E(Q) = 5$. $\mathrm{Var}(N) = E(10Q(1-Q)) + \mathrm{Var}(10Q) = 10\left(\frac{1}{2} - \frac{1}{3}\right) + \frac{100}{12} = \frac{5}{3} + \frac{25}{3} = 10$.

**Explanation: one point for each**

- $\mathrm{Var}(Y) = E(\mathrm{Var}(Y \mid X)) + \mathrm{Var}(E(Y \mid X))$.
- The first term is the average variation left inside each group once $X$ is known.
- The second term is the variation between the group means as $X$ changes.
- For a random sum the first term comes from the spread of claim sizes and the second from the spread of the claim count.
- Leaving out the second term is the usual error and always understates the variance.

## u09: Order statistics, the law of large numbers and the central limit theorem

**Opening questions**

1. Largest: $F(x)^n$. Smallest: $1 - (1 - F(x))^n$.
2. For large $n$ the sum is approximately normal with mean $n\mu$ and variance $n\sigma^2$, whatever the shape of the common distribution.

**The steps left to you**

1. Recognise the beta distribution with parameters 2 and 4 and read off its mean.
2. Note that $X_{(2)} > \frac{1}{2}$ means at most one of the five values is below $\frac{1}{2}$, and use the binomial.

Answer: Density $20x(1-x)^3$; mean $\frac{2}{6} = \frac{1}{3}$; $P(X_{(2)} > \frac{1}{2}) = \frac{1 + 5}{32} = \frac{3}{16}$.

**Form A**

- **a1.** Mean $50$, variance $2500 \cdot 0.02 \cdot 0.98 = 49$, standard deviation 7. $P(N \ge 61) \approx P\left(Z > \frac{60.5 - 50}{7}\right) = 1 - \Phi(1.5) \approx 0.0668$. (The exact binomial value is 0.0701, so a marker accepts the approximation only.)
- **a2.** $P(\max > 80) = 1 - 0.8^4 = 0.5904$. The second largest of four is the third smallest, with mean $100 \cdot \frac{3}{5} = 60$ EUR.

**Form B**

- **b1.** Mean $22.5$, variance $225 \cdot 0.1 \cdot 0.9 = 20.25$, standard deviation 4.5. $P(N \ge 32) \approx P\left(Z > \frac{31.5 - 22.5}{4.5}\right) = 1 - \Phi(2) \approx 0.0228$. (The exact binomial value is 0.0271, so a marker accepts the approximation only.)
- **b2.** $P(\min < 12) = 1 - 0.8^5 = 0.67232$. The second smallest of five has mean $60 \cdot \frac{2}{6} = 20$ EUR.

**Explanation: one point for each**

- A binomial count is a sum of independent indicator variables, so the central limit theorem applies.
- Match the mean $np$ and the variance $np(1-p)$.
- The count is an integer, so each value $k$ is represented by the interval from $k - 0.5$ to $k + 0.5$ under the normal curve.
- At least $k$ therefore becomes greater than $k - 0.5$, and at most $k$ becomes less than $k + 0.5$.
- The approximation is poor when $np$ or $n(1-p)$ is small, and worst in the far tails.
