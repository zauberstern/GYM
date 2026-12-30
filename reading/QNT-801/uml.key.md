# Understanding Machine Learning: From Theory to Algorithms: Answer Key

`QNT-801` · [assignment sheets](uml.md) · [test forms](uml.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: PAC learning and finite hypothesis classes

**Opening questions**

1. Realizability: some hypothesis in the class has true error zero. Without it (agnostic case) the learner can only be asked to come within $\epsilon$ of the best hypothesis in the class, and the sample complexity grows like $1/\epsilon^2$ instead of $1/\epsilon$.
2. The pick depends on the sample, so no single-hypothesis bound applies to it. The event that the pick is bad is contained in the event that at least one bad hypothesis looks perfect on the sample, and the probability of that union is at most the sum of the 1000 single-hypothesis probabilities.

**The steps left to you**

1. Union bound over $|H|$ hypotheses with $\epsilon' = \epsilon/2$ and solve $2|H| e^{-m\epsilon^2/2} \le \delta$ for $m$.
2. Evaluate $2\ln(2|H|/\delta)/\epsilon^2$ at the given numbers.

Answer: $m \ge 2\ln(2|H|/\delta)/\epsilon^2 = 2 \ln(200000)/0.0025 = 9764.9$, so 9765 examples.

**Form A**

- **a1.** $|H| = 3^{10} = 59049$ (59050 if the always-false hypothesis is added; the result is the same). $m \ge \ln(|H|/\delta)/\epsilon = \ln(59049/0.05)/0.1 = 139.8$, so 140 examples.
- **a2.** Uniform convergence radius: $\sqrt{\ln(2|H|/\delta)/(2m)} = \sqrt{\ln(2^{21}/0.01)/10000} = 0.0438$. ERM is within twice that, $0.0875$, of the best candidate: the gap is paid once for the chosen hypothesis (true error at most training error plus radius) and once for the best one (training error at most true error plus radius).

**Form B**

- **b1.** There are $2^4 = 16$ inputs, so $|H| = 2^{16} = 65536$. $m \ge \ln(|H|/\delta)/\epsilon = \ln(65536/0.01)/0.02 = 784.8$, so 785 examples.
- **b2.** Uniform convergence radius: $\sqrt{\ln(2 \cdot 3^{15}/0.05)/(2 \cdot 20000)} = 0.0225$. ERM is within twice that, $0.0449$, of the best conjunction: one radius for the chosen hypothesis and one for the best hypothesis, joined by the fact that ERM has the smaller training error.

**Explanation: one point for each**

- A hypothesis with true error above $\epsilon$ survives $m$ i.i.d. examples with probability at most $(1-\epsilon)^m \le e^{-\epsilon m}$.
- The ERM output depends on the sample, so the argument must hold for all bad hypotheses at once: union bound over the class.
- Solving $|H|e^{-\epsilon m} \le \delta$ gives $m \ge \ln(|H|/\delta)/\epsilon$: logarithmic in the class size and in $1/\delta$.
- Without realizability one needs every training error close to its true error (uniform convergence), from Hoeffding plus the union bound.
- That costs $1/\epsilon^2$ instead of $1/\epsilon$, and ERM is within twice the uniform convergence radius of the best hypothesis.

## u02: VC dimension and the growth function

**Opening questions**

1. Restricted to that set, the class realises every one of the $2^m$ possible labellings of its $m$ points.
2. First, some set of $d$ points is shattered (one example is enough). Second, no set of $d+1$ points is shattered; this one must hold for every set of $d+1$ points.

**The steps left to you**

1. Conclude that four points are shattered.
2. For five points in increasing order, name a labelling that needs three separate runs of ones and explain why two intervals cannot produce it.

Answer: VC dimension 4. Five points labelled $(1,0,1,0,1)$ have three runs of ones separated by zeros; an interval covering two of the ones would also cover the zero between them, so three intervals would be needed.

**Form A**

- **a1.** VC dimension 2. Shattered pair: the points $0$ and $0.5$. Neither: $a = 5$. Only $0$: $a = -0.9$. Only $0.5$: $a = 0.4$. Both: $a = -0.2$. No three points $x_1 < x_2 < x_3$ are shattered: an interval containing $x_1$ and $x_3$ contains $x_2$, so the labelling $(1,0,1)$ is impossible. (Two points further apart than 1 are not shattered, which is why the pair must be chosen.)
- **a2.** At most $\sum_{i=0}^{3} \binom{10}{i} = 1 + 10 + 45 + 120 = 176$ of the $2^{10} = 1024$ labellings, a fraction of $0.172$. Once $m$ exceeds the VC dimension the count grows like $m^d$ instead of $2^m$, so a union bound over the labellings actually realised on the sample still goes to zero as $m$ grows.

**Form B**

- **b1.** VC dimension 2. Shattered pair: the points $0$ and $1$. Both labelled 1: $c = 10$. Both 0: $c = 0.5$. Only $0$ labelled 1: $c = 1.5$. Only $1$ labelled 1: $c = -0.5$. No three points $x_1 < x_2 < x_3$ are shattered: the labelling $(0,1,0)$ needs $x_1$ and $x_3$ inside the window and $x_2$ outside it, impossible because the window is an interval.
- **b2.** At most $\sum_{i=0}^{4} \binom{12}{i} = 1 + 12 + 66 + 220 + 495 = 794$ of the $2^{12} = 4096$ labellings, a fraction of $0.194$. With infinite VC dimension, for every sample size there is a shattered set of twice that size, and the no-free-lunch argument on that set shows the unseen half can be labelled either way, so no sample size works for all distributions.

**Explanation: one point for each**

- It is the size of the largest set of points on which the class realises all labellings.
- A lower bound needs one shattered set; an upper bound needs an argument for every set of the next size.
- Sauer's lemma: with VC dimension $d$ the number of labellings on $m$ points is at most $\sum_{i \le d} \binom{m}{i}$, polynomial in $m$.
- The union bound is taken over labellings of the sample (growth function), not over the possibly infinite class.
- Fundamental theorem: a binary class is PAC learnable exactly when its VC dimension is finite, with sample complexity growing linearly in $d$.

## u03: Rademacher complexity and PAC-Bayes bounds

**Opening questions**

1. Random signs are pure noise. A class that can find a member correlating with almost any noise pattern on the sample can fit labels that carry no signal, so its training error says little about its true error.
2. The Kullback-Leibler divergence $KL(Q \| P)$. The prior must be fixed before seeing the training sample; the posterior may depend on it.

**The steps left to you**

1. Tabulate $\max(\sigma_1+\sigma_3, -\sigma_1+\sigma_3, \sigma_1-\sigma_3)$ over the four sign pairs.
2. Average and divide by $m = 3$.

Answer: The maximum is 2 for three of the four sign pairs and 0 when both signs are $-1$, so its mean is $1.5$ and $R(A) = 1.5/3 = 1/2$.

**Form A**

- **a1.** The inner products are $\sigma_1 + (\sigma_2+\sigma_3)$ and $\sigma_1 - (\sigma_2+\sigma_3)$, so the maximum is $\sigma_1 + |\sigma_2+\sigma_3|$. $E|\sigma_2+\sigma_3| = (2+0+0+2)/4 = 1$ and $E\sigma_1 = 0$, so the mean is 1 and $R(A) = 1/3$.
- **a2.** $KL = \|w\|^2/(2\sigma^2) = 50/0.5 = 100$. $\ln(m/\delta) = \ln(10^6) = 13.816$. Square root term: $\sqrt{113.816/99998} = 0.0337$. Bound: $L_D(Q) \le 0.1137$. Not vacuous: it is far below 1 (and below the 0.5 of random guessing on a balanced binary task).

**Form B**

- **b1.** The inner products are $\sigma_1, \sigma_2, \sigma_3$, so the maximum is $+1$ unless all three signs are $-1$ (probability $1/8$), when it is $-1$. Mean: $7/8 - 1/8 = 3/4$. $R(A) = (3/4)/3 = 1/4$.
- **b2.** $KL = \|w\|^2/(2\sigma^2) = 36/0.08 = 450$. $\ln(m/\delta) = \ln(2 \cdot 10^6) = 14.509$. Square root term: $\sqrt{464.509/39998} = 0.1078$. Bound: $L_D(Q) \le 0.1578$. The KL term dominates the logarithm, so reducing it (a larger $\sigma$ if the empirical error tolerates the noise, or a prior centred nearer the solution, chosen without the training sample) helps most.

**Explanation: one point for each**

- Rademacher complexity is the expected best correlation between the loss class and random signs on the sample, divided by $m$.
- The expected largest gap between true and training error over the class is at most twice the Rademacher complexity (symmetrisation); a concentration term in $\sqrt{\ln(1/\delta)/m}$ makes it hold with high probability.
- For a finite set Massart's lemma gives $R \le \max_a \|a\| \sqrt{2\ln|A|}/m$; for linear predictors with bounded norms it gives a rate of $1/\sqrt{m}$ with no dependence on the dimension.
- PAC-Bayes bounds the average true error of a posterior $Q$ by its average training error plus a term in $\sqrt{(KL(Q\|P) + \ln(m/\delta))/m}$.
- The prior must not depend on the training sample; a bound is non-vacuous only if the computed number is below the trivial error level.
