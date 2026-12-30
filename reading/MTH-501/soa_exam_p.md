# Exam P (Probability) syllabus and published sample questions: Assignment Sheets

`MTH-501` · Society of Actuaries · The syllabus and sample questions current on the Society of Actuaries Exam P page when the sitting is booked · [course reading page](README.md) · [test forms](soa_exam_p.tests.md) · [answer key](soa_exam_p.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Timed mixed practice: general probability and univariate random variables

`MTH-501/soa_exam_p/u01` · read: Exam P syllabus, topics 1 (General Probability) and 2 (Univariate Random Variables), with the learning outcomes on deductibles, policy limits and mixed distributions · 6 hours

The edition's own exercises: The published Exam P sample questions: a timed block of 10 in 60 minutes drawn from the general probability and univariate questions; every miss becomes a review card

**Before reading, attempt these two questions.**

1. Exam P is 30 multiple-choice questions in three hours. How many minutes is that per question, and what should you do with a question that has not yielded by then?
2. A loss $X \ge 0$ is insured with a deductible $d$. Write the payment per loss, and write its expected value as an integral of the survival function $S(x)$.

**Worked example.** A loss is exponential with mean 1000 EUR. A policy has a deductible of 500 EUR and pays at most 2000 EUR per loss. Find the expected payment per loss to two decimal places.

1. The payment grows with the loss from 500 EUR up to 2500 EUR and is capped after that.
2. The expected payment is the integral of the survival function over that layer: $\int_{500}^{2500} e^{-x/1000}\,dx$.
3. This equals $1000\left(e^{-0.5} - e^{-2.5}\right)$.

Answer: $1000(e^{-0.5} - e^{-2.5}) \approx 524.45$ EUR

**Now you, with some steps given.** A loss is uniform on $(0, 2000)$ EUR and the policy has a deductible of 400 EUR. Find the expected payment per loss, and the expected payment given that a payment is made.

1. A payment is made when the loss exceeds 400 EUR, which has probability 0.8.
2. Given that, the loss is uniform on $(400, 2000)$, so the payment is uniform on $(0, 1600)$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how you decide in the first half minute of an Exam P question which tool it calls for, and what you do when the first tool stalls.

Sit it: `make sit UNIT=MTH-501/soa_exam_p/u01`

<a id="u02"></a>

## u02: Timed mixed practice: multivariate random variables and full-paper pacing

`MTH-501/soa_exam_p/u02` · read: Exam P syllabus, topic 3 (Multivariate Random Variables): joint, marginal and conditional distributions, covariance, sums of independent variables and the normal approximation · 6 hours

The edition's own exercises: The published Exam P sample questions: a timed block of 10 in 60 minutes from the multivariate questions, then a full 30-question paper in three hours

**Before reading, attempt these two questions.**

1. $X$ and $Y$ are independent exponential lifetimes with rates $a$ and $b$. Find $P(X < Y)$ and the distribution of the smaller of the two.
2. When a question asks for a probability about a sum of many independent claims, which two numbers do you compute first, and when do you add a continuity correction?

**Worked example.** Two losses $X$ and $Y$ (in thousands of EUR) have joint density $f(x, y) = \frac{x + y}{8}$ on the square $0 < x < 2$, $0 < y < 2$. Find $P(X + Y \le 2)$ and $\mathrm{Cov}(X, Y)$.

1. $P(X + Y \le 2) = \frac{1}{8}\int_0^2\int_0^{2-x}(x + y)\,dy\,dx = \frac{1}{8}\int_0^2 \frac{(2-x)(2+x)}{2}\,dx = \frac{1}{16}\left(8 - \frac{8}{3}\right) = \frac{1}{3}$.
2. $E(X) = \frac{1}{8}\int_0^2\int_0^2 (x^2 + xy)\,dy\,dx = \frac{1}{8}\left(\frac{16}{3} + 4\right) = \frac{7}{6}$, and $E(Y) = \frac{7}{6}$ by symmetry.
3. $E(XY) = \frac{1}{8}\int_0^2\int_0^2 (x^2y + xy^2)\,dy\,dx = \frac{1}{8}\cdot\frac{32}{3} = \frac{4}{3}$.
4. $\mathrm{Cov}(X, Y) = \frac{4}{3} - \frac{49}{36} = -\frac{1}{36}$.

Answer: $P(X + Y \le 2) = \frac{1}{3}$; $\mathrm{Cov}(X, Y) = -\frac{1}{36}$.

**Now you, with some steps given.** A portfolio has 100 independent claims, each with mean 300 EUR and standard deviation 200 EUR. Use the normal approximation to find the probability that the total exceeds 33000 EUR (four decimal places), and the total that is exceeded with probability 0.05 (nearest EUR, using $z_{0.95} = 1.645$).

1. The total has mean $100 \cdot 300 = 30000$ and standard deviation $\sqrt{100} \cdot 200 = 2000$.
2. The amounts are continuous, so no continuity correction is used.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain your plan for sitting a full timed practice paper and for turning the result into the next week's work.

Sit it: `make sit UNIT=MTH-501/soa_exam_p/u02`
