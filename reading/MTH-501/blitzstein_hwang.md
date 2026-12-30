# Introduction to Probability: Assignment Sheets

`MTH-501` · Joseph K. Blitzstein and Jessica Hwang · CRC Press, 2019, second edition · [course reading page](README.md) · [test forms](blitzstein_hwang.tests.md) · [answer key](blitzstein_hwang.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Counting and the naive definition of probability

`MTH-501/blitzstein_hwang/u01` · read: Chapter 1 (Probability and counting): the naive definition, the multiplication rule, binomial coefficients, story proofs, the axioms and inclusion-exclusion · 7 hours

The edition's own exercises: Chapter 1: the counting, story proof and inclusion-exclusion exercises; work the ones the authors mark as having online solutions first

**Before reading, attempt these two questions.**

1. From 8 people, how many ways are there to choose a committee of 3, and how many ways to fill the three distinct posts of chair, secretary and treasurer?
2. Write the inclusion-exclusion formula for $P(A \cup B \cup C)$ and say what each group of terms corrects.

**Worked example.** A hand of 5 cards is dealt from a shuffled 52-card deck. Find the probability that it holds exactly two pairs (two cards of one rank, two of another rank, and a fifth card of a third rank).

1. All $\binom{52}{5} = 2598960$ hands are equally likely, so count the favourable ones.
2. Choose the two ranks that are paired, unordered: $\binom{13}{2} = 78$.
3. Choose 2 of the 4 suits for each pair: $\binom{4}{2}^2 = 36$.
4. Choose the fifth card from the 11 other ranks in any suit: $11 \cdot 4 = 44$.
5. Favourable hands: $78 \cdot 36 \cdot 44 = 123552$. Divide: $123552/2598960 = \frac{198}{4165}$.

Answer: $\frac{198}{4165} \approx 0.0475$

**Now you, with some steps given.** Same deck. Find the probability that a 5-card hand is a full house (three cards of one rank and two of another).

1. The sample space has $\binom{52}{5} = 2598960$ equally likely hands.
2. The rank of the triple and the rank of the pair play different roles, so the two ranks are chosen in order: 13 choices, then 12.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain when the naive definition of probability may be used, and how you decide whether a counting problem needs ordered or unordered counting.

Sit it: `make sit UNIT=MTH-501/blitzstein_hwang/u01`

<a id="u02"></a>

## u02: Conditional probability, Bayes' rule and independence

`MTH-501/blitzstein_hwang/u02` · read: Chapter 2 (Conditional probability): the definition, Bayes' rule, the law of total probability, independence and conditional independence · 7 hours

The edition's own exercises: Chapter 2: the Bayes' rule and conditioning exercises, including those on conditioning on additional evidence

**Before reading, attempt these two questions.**

1. A test detects a condition 95% of the time when it is present and wrongly flags it 5% of the time when it is absent. The condition affects 1% of people. Guess whether a positive result makes the condition more likely than not, then compute the probability.
2. Events $A$ and $B$ have $P(A) = 0.5$, $P(B) = 0.4$ and $P(A \cup B) = 0.7$. Are they independent?

**Worked example.** An insurer sorts drivers into low, medium and high risk: 50%, 30% and 20% of the book. The probability of at least one claim in a year is 0.02, 0.05 and 0.15 for the three classes. A driver chosen at random made a claim this year. Find the probability that the driver is high risk.

1. Write the prior and the likelihood for each class.
2. Law of total probability: $P(\mathrm{claim}) = 0.5 \cdot 0.02 + 0.3 \cdot 0.05 + 0.2 \cdot 0.15 = 0.010 + 0.015 + 0.030 = 0.055$.
3. Bayes: $P(\mathrm{high} \mid \mathrm{claim}) = 0.030/0.055$.

Answer: $\frac{6}{11} \approx 0.5455$

**Now you, with some steps given.** Same insurer and classes. A driver chosen at random made no claim this year. Find the probability that the driver is low risk.

1. $P(\mathrm{no\ claim}) = 1 - 0.055 = 0.945$ from the worked example.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why $P(A \mid B)$ and $P(B \mid A)$ can be very different, using a screening test for a rare condition.

Sit it: `make sit UNIT=MTH-501/blitzstein_hwang/u02`

<a id="u03"></a>

## u03: Discrete random variables and the named discrete distributions

`MTH-501/blitzstein_hwang/u03` · read: Chapter 3 (Random variables and their distributions) and Chapter 4 (Expectation) up to the Poisson distribution: Bernoulli, binomial, hypergeometric, geometric, negative binomial, Poisson, linearity of expectation and indicator variables · 7 hours

The edition's own exercises: Chapter 3 and Chapter 4: the exercises on named distributions and on indicator variables

**Before reading, attempt these two questions.**

1. $X$ is binomial with $n = 10$ and $p = 0.3$. Give its mean and variance, and say which of the two would change if the 10 trials were draws without replacement from a small population.
2. A book has 1000 pages and each page independently has a misprint with probability 0.002. Which distribution approximates the number of pages with a misprint, and what is its mean?

**Worked example.** Claims reach a small office as a Poisson count with mean 2 per month. Find the probability of at least 3 claims in a month, to four decimal places.

1. Use the complement: $P(N \ge 3) = 1 - P(N=0) - P(N=1) - P(N=2)$.
2. $P(N=k) = e^{-2} 2^k/k!$, so the three terms are $e^{-2}$, $2e^{-2}$ and $2e^{-2}$.
3. $P(N \ge 3) = 1 - 5e^{-2}$.

Answer: $1 - 5e^{-2} \approx 0.3233$

**Now you, with some steps given.** The number of claims in a month is Poisson with mean 3. Given that there was at least one claim, find the probability that there were exactly 2, to four decimal places.

1. $P(N = 2) = e^{-3} 3^2/2! = 4.5e^{-3}$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how the binomial, hypergeometric, geometric, negative binomial and Poisson distributions are related, naming the story behind each.

Sit it: `make sit UNIT=MTH-501/blitzstein_hwang/u03`

<a id="u04"></a>

## u04: Continuous random variables: densities, the uniform, normal and exponential

`MTH-501/blitzstein_hwang/u04` · read: Chapter 5 (Continuous random variables): probability density functions, the uniform, universality of the uniform, the normal, the exponential and its memoryless property · 7 hours

The edition's own exercises: Chapter 5: the exercises on densities, the normal and the exponential

**Before reading, attempt these two questions.**

1. A lifetime $X$ is exponential with mean 4 years. Find $P(X > 6)$ to four decimal places.
2. $X$ is normal with mean 100 and standard deviation 15. Standardise and find $P(X > 130)$ to four decimal places.

**Worked example.** $X$ has density $f(x) = c\,x(2-x)$ for $0 < x < 2$ and zero elsewhere. Find $c$, $P(X > 1.5)$ and $E(X)$.

1. $\int_0^2 x(2-x)\,dx = 4 - \frac{8}{3} = \frac{4}{3}$, so $c = \frac{3}{4}$.
2. $P(X > 1.5) = \frac{3}{4}\int_{1.5}^{2}(2x - x^2)\,dx = \frac{3}{4}\left[x^2 - \frac{x^3}{3}\right]_{1.5}^{2} = \frac{3}{4}\left(\frac{4}{3} - \frac{9}{8}\right) = \frac{5}{32}$.
3. The density is symmetric about $x = 1$, so $E(X) = 1$.

Answer: $c = \frac{3}{4}$, $P(X > 1.5) = \frac{5}{32}$, $E(X) = 1$.

**Now you, with some steps given.** $X$ has density $f(x) = c\,x^2(1-x)$ for $0 < x < 1$ and zero elsewhere. Find $c$, $P(X < \frac{1}{2})$ and $E(X)$.

1. $\int_0^1 x^2(1-x)\,dx = \frac{1}{3} - \frac{1}{4} = \frac{1}{12}$, so $c = 12$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain the memoryless property of the exponential distribution: state it, derive it from the survival function, and say what it implies about ageing.

Sit it: `make sit UNIT=MTH-501/blitzstein_hwang/u04`

<a id="u05"></a>

## u05: Moments, variance and moment generating functions

`MTH-501/blitzstein_hwang/u05` · read: Chapter 4 (Expectation), the sections on variance and the law of the unconscious statistician, and Chapter 6 (Moments): summaries of a distribution, skewness, moment generating functions and sums of independent variables · 7 hours

The edition's own exercises: Chapter 6: the exercises on moments and on moment generating functions

**Before reading, attempt these two questions.**

1. $E(X) = 3$ and $\mathrm{Var}(X) = 4$. Find $E(X^2)$ and $\mathrm{Var}(2X - 5)$.
2. A moment generating function $M(t)$ exists near $t = 0$. What do $M'(0)$ and $M''(0)$ equal, and how do you get the variance from them?

**Worked example.** $X$ has moment generating function $M(t) = (1 - 2t)^{-3}$ for $t < \frac{1}{2}$. Find $E(X)$ and $\mathrm{Var}(X)$ by differentiation.

1. $M'(t) = 6(1-2t)^{-4}$, so $E(X) = M'(0) = 6$.
2. $M''(t) = 48(1-2t)^{-5}$, so $E(X^2) = 48$.
3. $\mathrm{Var}(X) = 48 - 36 = 12$.
4. Check: this is the gamma distribution with shape 3 and scale 2, with mean $3 \cdot 2$ and variance $3 \cdot 2^2$.

Answer: $E(X) = 6$, $\mathrm{Var}(X) = 12$.

**Now you, with some steps given.** $X$ has moment generating function $M(t) = 0.2 + 0.5e^{t} + 0.3e^{4t}$. Find the distribution of $X$, its mean and its variance.

1. A term $p\,e^{kt}$ in a moment generating function means $P(X = k) = p$, so $X$ takes the values 0, 1 and 4 with probabilities 0.2, 0.5 and 0.3.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain what a moment generating function is, why its derivatives at zero give the moments, and why it turns sums of independent variables into products.

Sit it: `make sit UNIT=MTH-501/blitzstein_hwang/u05`

<a id="u06"></a>

## u06: Transformations: change of variables and convolution

`MTH-501/blitzstein_hwang/u06` · read: Chapter 8 (Transformations), the sections on change of variables and on convolutions · 7 hours

The edition's own exercises: Chapter 8: the exercises on change of variables and on convolutions

**Before reading, attempt these two questions.**

1. $X$ is uniform on $(0, 1)$ and $Y = X^2$. Find the density of $Y$.
2. $Y = g(X)$ with $g$ strictly increasing and differentiable. Write the density of $Y$ in terms of the density of $X$.

**Worked example.** $X$ is exponential with mean 1 and $Y = \sqrt{X}$. Find the density of $Y$, $P(Y > 1)$ and $E(Y)$ to four decimal places.

1. $y = \sqrt{x}$ is increasing on $x > 0$ with inverse $x = y^2$ and $\frac{dx}{dy} = 2y$.
2. $f_Y(y) = f_X(y^2) \cdot 2y = 2y\,e^{-y^2}$ for $y > 0$.
3. $P(Y > 1) = P(X > 1) = e^{-1}$.
4. $E(Y) = \int_0^\infty 2y^2 e^{-y^2}\,dy = \frac{\sqrt{\pi}}{2}$.

Answer: $f_Y(y) = 2y\,e^{-y^2}$ for $y > 0$; $P(Y > 1) = e^{-1} \approx 0.3679$; $E(Y) = \frac{\sqrt{\pi}}{2} \approx 0.8862$.

**Now you, with some steps given.** $U$ is uniform on $(0, 1)$ and $Y = -2\ln U$. Find the density of $Y$, name its distribution, and find $P(Y > 3)$ to four decimal places.

1. $y = -2\ln u$ is decreasing, with inverse $u = e^{-y/2}$ and $\left|\frac{du}{dy}\right| = \frac{1}{2}e^{-y/2}$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain the change of variables formula for a one-to-one transformation $Y = g(X)$ and where the derivative factor comes from.

Sit it: `make sit UNIT=MTH-501/blitzstein_hwang/u06`

<a id="u07"></a>

## u07: Joint, marginal and conditional distributions

`MTH-501/blitzstein_hwang/u07` · read: Chapter 7 (Joint distributions), the sections on joint, marginal and conditional distributions and on functions of two variables · 7 hours

The edition's own exercises: Chapter 7: the exercises on joint, marginal and conditional distributions

**Before reading, attempt these two questions.**

1. Is $f(x, y) = x + y$ on the unit square $0 < x < 1$, $0 < y < 1$ a joint density? If so, find the marginal density of $X$.
2. A joint density is $f(x, y) = 8xy$ on the triangle $0 < x < y < 1$. The formula factors into a function of $x$ times a function of $y$. Are $X$ and $Y$ independent?

**Worked example.** $X$ and $Y$ have joint density $f(x, y) = c\,xy$ on the region $0 < x < y < 1$ and zero elsewhere. Find $c$, the marginal density of $X$ and $P(X + Y < 1)$.

1. $\int_0^1\int_0^y xy\,dx\,dy = \int_0^1 \frac{y^3}{2}\,dy = \frac{1}{8}$, so $c = 8$.
2. For fixed $x$, $y$ runs from $x$ to 1: $f_X(x) = \int_x^1 8xy\,dy = 4x(1 - x^2)$ on $(0, 1)$.
3. The event $X + Y < 1$ inside the region means $0 < x < \frac{1}{2}$ and $x < y < 1 - x$.
4. $P = \int_0^{1/2} 4x\left((1-x)^2 - x^2\right)dx = \int_0^{1/2} (4x - 8x^2)\,dx = \frac{1}{2} - \frac{1}{3} = \frac{1}{6}$.

Answer: $c = 8$; $f_X(x) = 4x(1 - x^2)$ on $(0,1)$; $P(X + Y < 1) = \frac{1}{6}$.

**Now you, with some steps given.** $X$ and $Y$ have joint density $f(x, y) = c(x + y)$ on the region $0 < x < y < 1$ and zero elsewhere. Find $c$, the marginal density of $Y$, and $E(X \mid Y = y)$.

1. $\int_0^1\int_0^y (x + y)\,dx\,dy = \int_0^1 \frac{3y^2}{2}\,dy = \frac{1}{2}$, so $c = 2$.
2. $f_Y(y) = \int_0^y 2(x + y)\,dx = 3y^2$ on $(0, 1)$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how you set up the limits of a double integral for a probability when the joint density lives on a triangle such as $0 < x < y < 1$.

Sit it: `make sit UNIT=MTH-501/blitzstein_hwang/u07`

<a id="u08"></a>

## u08: Covariance, correlation and conditional expectation

`MTH-501/blitzstein_hwang/u08` · read: Chapter 7 (Joint distributions), the section on covariance and correlation, and Chapter 9 (Conditional expectation): Adam's law and Eve's law · 7 hours

The edition's own exercises: Chapter 7, the covariance exercises, and Chapter 9: the exercises on conditional expectation and conditional variance

**Before reading, attempt these two questions.**

1. $\mathrm{Var}(X) = 4$, $\mathrm{Var}(Y) = 9$ and $\mathrm{Cov}(X, Y) = -2$. Find $\mathrm{Var}(X + Y)$ and $\mathrm{Var}(X - Y)$.
2. State the law of total expectation and the law of total variance for $Y$ given $X$.

**Worked example.** $X$ and $Y$ have joint density $f(x, y) = 2$ on the triangle $0 < x < y < 1$. Find $\mathrm{Cov}(X, Y)$ and the correlation.

1. Marginals: $f_X(x) = 2(1 - x)$ and $f_Y(y) = 2y$ on $(0,1)$, so $E(X) = \frac{1}{3}$ and $E(Y) = \frac{2}{3}$.
2. $E(XY) = \int_0^1\int_0^y 2xy\,dx\,dy = \int_0^1 y^3\,dy = \frac{1}{4}$.
3. $\mathrm{Cov}(X, Y) = \frac{1}{4} - \frac{2}{9} = \frac{1}{36}$.
4. $E(X^2) = \frac{1}{6}$, so $\mathrm{Var}(X) = \frac{1}{6} - \frac{1}{9} = \frac{1}{18}$; by symmetry $\mathrm{Var}(Y) = \frac{1}{18}$.
5. Correlation: $\frac{1/36}{1/18} = \frac{1}{2}$.

Answer: $\mathrm{Cov}(X, Y) = \frac{1}{36}$, correlation $\frac{1}{2}$.

**Now you, with some steps given.** The number of claims $N$ in a year is Poisson with mean 3. Claim sizes are independent of $N$ and of each other, each with mean 200 EUR and standard deviation 50 EUR. Find the mean and the standard deviation of the total $S$ of all claims (two decimal places).

1. $E(S) = E(N)E(X) = 600$.
2. Law of total variance: $\mathrm{Var}(S) = E(N)\mathrm{Var}(X) + \mathrm{Var}(N)E(X)^2$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain the law of total variance: state it and say what each of its two terms measures, using a compound claims total as the example.

Sit it: `make sit UNIT=MTH-501/blitzstein_hwang/u08`

<a id="u09"></a>

## u09: Order statistics, the law of large numbers and the central limit theorem

`MTH-501/blitzstein_hwang/u09` · read: Chapter 8 (Transformations), the section on order statistics, and Chapter 10 (Inequalities and limit theorems) · 7 hours

The edition's own exercises: Chapter 8, the order statistics exercises, and Chapter 10: the exercises on the central limit theorem

**Before reading, attempt these two questions.**

1. $X_1, \ldots, X_n$ are independent with the same distribution function $F$. Write the distribution functions of the largest and of the smallest.
2. What does the central limit theorem say about the sum of $n$ independent variables that each have mean $\mu$ and variance $\sigma^2$?

**Worked example.** Three components have independent exponential lifetimes with mean 6 years each. Find the expected time to the first failure, the expected time to the last failure, and the probability that all three have failed by year 6 (four decimal places).

1. The minimum of three independent exponentials with rate $\frac{1}{6}$ is exponential with rate $\frac{3}{6}$, so its mean is 2 years.
2. After each failure the survivors start afresh (memoryless): the gaps have means $\frac{6}{3}$, $\frac{6}{2}$ and $\frac{6}{1}$.
3. Expected time to the last failure: $2 + 3 + 6 = 11$ years.
4. $P(\max \le 6) = (1 - e^{-1})^3$.

Answer: 2 years; 11 years; $(1 - e^{-1})^3 \approx 0.2526$.

**Now you, with some steps given.** Five independent values are drawn from the uniform distribution on $(0, 1)$ and $X_{(2)}$ is the second smallest. Find its density, its mean and $P(X_{(2)} > \frac{1}{2})$.

1. The density of the $j$-th smallest of $n$ is $\frac{n!}{(j-1)!(n-j)!}F(x)^{j-1}(1-F(x))^{n-j}f(x)$, here $20x(1-x)^3$ on $(0,1)$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how the normal approximation to a binomial count is carried out and why a continuity correction is used.

Sit it: `make sit UNIT=MTH-501/blitzstein_hwang/u09`
