# Introduction to Probability: Test Forms

`MTH-501` · [assignment sheets](blitzstein_hwang.md) · [answer key](blitzstein_hwang.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Counting and the naive definition of probability

`MTH-501/blitzstein_hwang/u01`

**Form A**

- **a1.** A club of 10 members includes two named officers. A committee of 4 is chosen at random. Find the probability that at least one of the two officers is on it.
- **a2.** An integer is chosen uniformly from 1 to 600 inclusive. Find the probability that it is divisible by at least one of 4, 5 and 6.

**Form B**

- **b1.** A club of 12 members includes three named officers. A committee of 5 is chosen at random. Find the probability that at least one of the three officers is on it.
- **b2.** An integer is chosen uniformly from 1 to 900 inclusive. Find the probability that it is divisible by at least one of 6, 10 and 15.

**Explain (both forms).** Explain when the naive definition of probability may be used, and how you decide whether a counting problem needs ordered or unordered counting.

## u02: Conditional probability, Bayes' rule and independence

`MTH-501/blitzstein_hwang/u02`

**Form A**

- **a1.** Three plants A, B and C make 20%, 30% and 50% of a firm's output, with defect rates 5%, 3% and 1%. An item picked at random from the output is defective. Find the probability that plant A made it.
- **a2.** An urn holds 4 red and 6 blue balls. Two are drawn without replacement. Given that at least one of them is red, find the probability that both are red.

**Form B**

- **b1.** A motor book is 25% young, 45% middle-aged and 30% senior drivers, with yearly accident probabilities 0.12, 0.04 and 0.06. A policyholder picked at random had an accident this year. Find the probability that the policyholder is young.
- **b2.** An urn holds 5 red and 7 blue balls. Two are drawn without replacement. Given that at least one of them is red, find the probability that both are red.

**Explain (both forms).** Explain why $P(A \mid B)$ and $P(B \mid A)$ can be very different, using a screening test for a rare condition.

## u03: Discrete random variables and the named discrete distributions

`MTH-501/blitzstein_hwang/u03`

**Form A**

- **a1.** Independent trials each succeed with probability 0.2. Find the probability that the third success comes on the eighth trial (four decimal places) and the expected number of trials needed for three successes.
- **a2.** A batch of 20 items contains 5 defective ones. Four items are drawn without replacement and $X$ is the number of defective items drawn. Find $P(X = 1)$, $E(X)$ and $\mathrm{Var}(X)$.

**Form B**

- **b1.** Independent trials each succeed with probability 0.25. Find the probability that the fourth success comes on the tenth trial (four decimal places) and the expected number of trials needed for four successes.
- **b2.** A batch of 25 items contains 10 defective ones. Five items are drawn without replacement and $X$ is the number of defective items drawn. Find $P(X = 2)$, $E(X)$ and $\mathrm{Var}(X)$.

**Explain (both forms).** Explain how the binomial, hypergeometric, geometric, negative binomial and Poisson distributions are related, naming the story behind each.

## u04: Continuous random variables: densities, the uniform, normal and exponential

`MTH-501/blitzstein_hwang/u04`

**Form A**

- **a1.** A component's lifetime is exponential with mean 5 years. It has already run for 3 years. Find the probability that it fails within the next 2 years, and the median lifetime of a new component, each to four decimal places.
- **a2.** Claim sizes are normal with mean 2000 EUR and standard deviation 400 EUR. Find the probability that a claim lies between 1500 and 2600 EUR (four decimal places) and the 90th percentile of claim size (nearest EUR, using $z_{0.90} = 1.2816$).

**Form B**

- **b1.** A component's lifetime is exponential with mean 8 years. It has already run for 4 years. Find the probability that it fails within the next 6 years, and the median lifetime of a new component, each to four decimal places.
- **b2.** Test scores are normal with mean 50 and standard deviation 8. Find the probability that a score lies between 42 and 66 (four decimal places) and the 95th percentile of the scores (two decimal places, using $z_{0.95} = 1.6449$).

**Explain (both forms).** Explain the memoryless property of the exponential distribution: state it, derive it from the survival function, and say what it implies about ageing.

## u05: Moments, variance and moment generating functions

`MTH-501/blitzstein_hwang/u05`

**Form A**

- **a1.** A loss $X$ is uniform on $(0, 1000)$ EUR. A policy pays the loss in excess of a deductible of 200 EUR. Find the mean and the variance of the payment.
- **a2.** $X$ has density $f(x) = 2x$ on $(0, 1)$. Find its variance, its third central moment and its skewness (four decimal places).

**Form B**

- **b1.** A loss $X$ is uniform on $(0, 500)$ EUR. A policy pays the loss in excess of a deductible of 100 EUR. Find the mean and the variance of the payment.
- **b2.** $X$ has density $f(x) = 3x^2$ on $(0, 1)$. Find its variance, its third central moment and its skewness (four decimal places).

**Explain (both forms).** Explain what a moment generating function is, why its derivatives at zero give the moments, and why it turns sums of independent variables into products.

## u06: Transformations: change of variables and convolution

`MTH-501/blitzstein_hwang/u06`

**Form A**

- **a1.** $X$ has density $f(x) = 2x$ on $(0, 1)$ and $Y = 1/X$. Find the density of $Y$ with its range, $P(Y > 2)$ and $E(Y)$.
- **a2.** $X$ and $Y$ are independent exponential variables with means 2 and 1. Find the density of $S = X + Y$ by convolution and $P(S > 3)$ to four decimal places.

**Form B**

- **b1.** $X$ has density $f(x) = 3x^2$ on $(0, 1)$ and $Y = 1/X$. Find the density of $Y$ with its range, $P(Y > 2)$ and $E(Y)$.
- **b2.** $X$ and $Y$ are independent exponential variables with means 3 and 1. Find the density of $S = X + Y$ by convolution and $P(S > 3)$ to four decimal places.

**Explain (both forms).** Explain the change of variables formula for a one-to-one transformation $Y = g(X)$ and where the derivative factor comes from.

## u07: Joint, marginal and conditional distributions

`MTH-501/blitzstein_hwang/u07`

**Form A**

- **a1.** $X$ and $Y$ have joint density $f(x, y) = 6x$ on the region $0 < x < y < 1$. Find $P(Y > 2X)$ and $E(Y \mid X = \frac{1}{3})$.
- **a2.** $X$ and $Y$ have joint density $f(x, y) = 2e^{-x-y}$ on the region $0 < x < y$. Find $P(Y > X + 1)$ to four decimal places, the marginal density of $Y$, and $E(Y)$.

**Form B**

- **b1.** $X$ and $Y$ have joint density $f(x, y) = 12x^2$ on the region $0 < x < y < 1$. Find $P(Y > 2X)$ and $E(Y \mid X = \frac{1}{5})$.
- **b2.** $X$ and $Y$ have joint density $f(x, y) = 6e^{-x-2y}$ on the region $0 < x < y$. Find $P(Y > X + 1)$ to four decimal places, the marginal density of $Y$, and $E(Y)$.

**Explain (both forms).** Explain how you set up the limits of a double integral for a probability when the joint density lives on a triangle such as $0 < x < y < 1$.

## u08: Covariance, correlation and conditional expectation

`MTH-501/blitzstein_hwang/u08`

**Form A**

- **a1.** $X$ and $Y$ each take the values 0 and 1 with joint probabilities $P(0,0) = 0.3$, $P(0,1) = 0.2$, $P(1,0) = 0.1$, $P(1,1) = 0.4$ (first coordinate $X$). Find the covariance, the correlation (four decimal places) and $\mathrm{Var}(3X - 2Y)$.
- **a2.** Given $\Lambda = \lambda$, the number of claims $N$ is Poisson with mean $\lambda$. Across policyholders $\Lambda$ is uniform on $(1, 5)$. Find $E(N)$ and $\mathrm{Var}(N)$.

**Form B**

- **b1.** $X$ and $Y$ each take the values 0 and 1 with joint probabilities $P(0,0) = 0.5$, $P(0,1) = 0.1$, $P(1,0) = 0.1$, $P(1,1) = 0.3$ (first coordinate $X$). Find the covariance, the correlation (four decimal places) and $\mathrm{Var}(2X - 3Y)$.
- **b2.** Given $Q = q$, the number $N$ of faulty items in a box of 10 is binomial with parameters 10 and $q$. Across boxes $Q$ is uniform on $(0, 1)$. Find $E(N)$ and $\mathrm{Var}(N)$.

**Explain (both forms).** Explain the law of total variance: state it and say what each of its two terms measures, using a compound claims total as the example.

## u09: Order statistics, the law of large numbers and the central limit theorem

`MTH-501/blitzstein_hwang/u09`

**Form A**

- **a1.** An insurer holds 2500 independent policies, each of which produces a claim in a year with probability 0.02. Use the normal approximation with a continuity correction to find the probability of at least 61 claims (four decimal places).
- **a2.** Four independent losses are uniform on $(0, 100)$ EUR. Find the probability that the largest exceeds 80 EUR and the expected value of the second largest.

**Form B**

- **b1.** An insurer holds 225 independent policies, each of which produces a claim in a year with probability 0.1. Use the normal approximation with a continuity correction to find the probability of at least 32 claims (four decimal places).
- **b2.** Five independent losses are uniform on $(0, 60)$ EUR. Find the probability that the smallest is below 12 EUR and the expected value of the second smallest.

**Explain (both forms).** Explain how the normal approximation to a binomial count is carried out and why a continuity correction is used.
