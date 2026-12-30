# Exam P (Probability) syllabus and published sample questions: Answer Key

`MTH-501` · [assignment sheets](soa_exam_p.md) · [test forms](soa_exam_p.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Timed mixed practice: general probability and univariate random variables

**Opening questions**

1. Six minutes. Mark a best guess, flag it and move on; there is no penalty for a wrong answer, and the flagged questions get whatever time is left.
2. Payment $\max(X - d, 0)$. Its expected value is $\int_d^\infty S(x)\,dx$.

**The steps left to you**

1. Read off the mean payment given that a payment is made.
2. Multiply by the probability of a payment to get the mean per loss.

Answer: 800 EUR per payment; $0.8 \cdot 800 = 640$ EUR per loss.

**Form A**

- **a1.** $P = 0.4e^{-1.25} \approx 0.1146$. Mean $0.4 \cdot 800 = 320$ EUR. Second moment $0.4 \cdot 2 \cdot 800^2 = 512000$, variance $512000 - 320^2 = 409600$, standard deviation 640 EUR.
- **a2.** Exactly one: $(70 - 30 - 10 + 5) + (45 - 30 - 8 + 5) + (20 - 10 - 8 + 5) = 35 + 12 + 7 = 54$ percent. At least one: $135 - 48 + 5 = 92$ percent, so none: 8 percent.

**Form B**

- **b1.** $P = 0.3e^{-2} \approx 0.0406$. Mean $0.3 \cdot 500 = 150$ EUR. Second moment $0.3 \cdot 2 \cdot 500^2 = 150000$, variance $150000 - 150^2 = 127500$, standard deviation $\approx 357.07$ EUR.
- **b2.** Exactly one: $(60 - 35 - 12 + 6) + (50 - 35 - 10 + 6) + (25 - 12 - 10 + 6) = 19 + 11 + 9 = 39$ percent. At least one: $135 - 57 + 6 = 84$ percent, so none: 16 percent.

**Explanation: one point for each**

- Read the last sentence first to see what quantity is asked for.
- At least one or none points to the complement; given that points to conditioning or Bayes' rule.
- A named distribution in the stem means its mean, variance and tail formulas can be used directly without integrating.
- A deductible or a limit means integrating the survival function over the insured layer.
- If the method stalls after about six minutes, eliminate impossible options, mark a guess, flag the question and move on.

## u02: Timed mixed practice: multivariate random variables and full-paper pacing

**Opening questions**

1. $P(X < Y) = \frac{a}{a+b}$. The minimum is exponential with rate $a + b$.
2. The mean and the variance of the sum, to standardise. A continuity correction is used only when the sum is an integer count, not when the claims are continuous amounts.

**The steps left to you**

1. Standardise 33000 and read the upper tail.
2. Add 1.645 standard deviations to the mean.

Answer: $1 - \Phi(1.5) \approx 0.0668$; $30000 + 1.645 \cdot 2000 = 33290$ EUR.

**Form A**

- **a1.** Rates $\frac{1}{2}$ and $\frac{1}{3}$. $P = \frac{1/2}{1/2 + 1/3} = \frac{3}{5}$. The minimum has rate $\frac{5}{6}$, so its mean is $\frac{6}{5}$ years.
- **a2.** $\mathrm{Var}(T) = 900 + 1600 + 2(0.25)(30)(40) = 3100$. $z = \frac{320 - 250}{\sqrt{3100}} \approx 1.2572$, so $P(T > 320) = 1 - \Phi(z) \approx 0.1043$.

**Form B**

- **b1.** Rates $\frac{1}{4}$ and $1$. $P = \frac{1/4}{1/4 + 1} = \frac{1}{5}$. The minimum has rate $\frac{5}{4}$, so its mean is $\frac{4}{5}$ years.
- **b2.** $\mathrm{Var}(T) = 400 + 2500 - 2(0.4)(20)(50) = 2100$. $z = \frac{260 - 200}{\sqrt{2100}} \approx 1.3093$, so $P(T > 260) = 1 - \Phi(z) \approx 0.0952$.

**Explanation: one point for each**

- Sit all 30 questions in one three-hour block, closed book, with only the permitted calculator and the normal table.
- Make a first pass at about six minutes per question, flagging and guessing where a question stalls.
- Use the remaining time on the flagged questions in order of how close they are to done.
- Mark the paper against the published solutions and record the score against the 75% readiness bar.
- Every miss becomes a review card that names the topic and the error, and the weakest topic sets the next week's reading.
