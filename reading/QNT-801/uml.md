# Understanding Machine Learning: From Theory to Algorithms: Assignment Sheets

`QNT-801` · Shai Shalev-Shwartz and Shai Ben-David · Cambridge University Press, 2014 · [course reading page](README.md) · [test forms](uml.tests.md) · [answer key](uml.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: PAC learning and finite hypothesis classes

`QNT-801/uml/u01` · read: Chapters 2 to 4: empirical risk minimisation, the PAC and agnostic PAC models, uniform convergence for finite classes · 5 hours

The edition's own exercises: End-of-chapter exercises of Chapters 2 to 4; pick the ones on sample complexity of finite classes

**Before reading, attempt these two questions.**

1. What does the realizability assumption say, and what does dropping it change in the guarantee you can ask of a learner?
2. A training set is drawn i.i.d. and a learner picks, from 1000 fixed hypotheses, one with zero training error. Why is a union bound the natural tool for bounding the chance that the pick is bad?

**Worked example.** A finite class has $|H| = 1000$ and the realizable assumption holds. How many i.i.d. examples guarantee that, with probability at least $0.99$, every ERM hypothesis has true error at most $0.05$? Derive the bound, then evaluate it.

1. Fix a hypothesis with true error above $\epsilon$. It is consistent with one random example with probability below $1-\epsilon$, so with $m$ examples with probability below $(1-\epsilon)^m \le e^{-\epsilon m}$.
2. Union bound over at most $|H|$ bad hypotheses: the chance that any bad hypothesis is consistent is at most $|H| e^{-\epsilon m}$.
3. Set $|H| e^{-\epsilon m} \le \delta$ and solve: $m \ge \ln(|H|/\delta)/\epsilon$.
4. Evaluate: $\ln(1000/0.01) = \ln(10^5) = 11.513$, divided by $0.05$ gives $230.26$.

Answer: $m \ge \ln(|H|/\delta)/\epsilon = 230.26$, so 231 examples.

**Now you, with some steps given.** Same class ($|H| = 1000$), but now without realizability. Using Hoeffding's inequality for losses in $[0,1]$ and a union bound, how many examples guarantee that with probability at least $0.99$ ERM is within $0.05$ of the best hypothesis in the class?

1. Hoeffding for one hypothesis: $P(|L_S(h) - L_D(h)| > \epsilon') \le 2 e^{-2 m \epsilon'^2}$.
2. If every hypothesis has $|L_S - L_D| \le \epsilon/2$, then ERM is within $\epsilon$ of the best hypothesis.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain, without notes, why empirical risk minimisation over a finite class generalises, and why the agnostic case needs more data.

Sit it: `make sit UNIT=QNT-801/uml/u01`

<a id="u02"></a>

## u02: VC dimension and the growth function

`QNT-801/uml/u02` · read: Chapter 5 (no free lunch, in brief) and Chapter 6: shattering, VC dimension, Sauer's lemma, the fundamental theorem · 5 hours

The edition's own exercises: Exercises of Chapter 6 on computing the VC dimension of concrete classes

**Before reading, attempt these two questions.**

1. What does it mean for a hypothesis class to shatter a set of points?
2. To prove that a class has VC dimension exactly $d$, which two statements must be shown, and which of them quantifies over all point sets?

**Worked example.** On the real line let $h_{t,s}(x) = s$ if $x \ge t$ and $-s$ otherwise, with $t$ real and $s \in \{-1,+1\}$ (a threshold that may point either way). Find the VC dimension of this class with a full argument.

1. Lower bound: take two points $x_1 < x_2$. Labelling $(+,+)$: $s=+1$, $t \le x_1$. Labelling $(-,-)$: $s=-1$, $t \le x_1$. Labelling $(-,+)$: $s=+1$, $x_1 < t \le x_2$. Labelling $(+,-)$: $s=-1$, $x_1 < t \le x_2$. All four are realised, so the VC dimension is at least 2.
2. Upper bound: take any three points $x_1 < x_2 < x_3$. Every hypothesis is constant on each side of $t$, so along the line its label changes at most once.
3. The labelling $(+,-,+)$ changes twice, so it is not realised and no three points are shattered.

Answer: VC dimension 2.

**Now you, with some steps given.** Let the class be all unions of two closed intervals on the real line (a point is labelled 1 if it lies in either interval). Find its VC dimension with a full argument.

1. Lower bound: for four points $x_1 < x_2 < x_3 < x_4$, any labelling has its 1-labelled points in at most two runs of consecutive points, and each run can be covered by one interval that avoids the 0-labelled points.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain what the VC dimension measures and how it replaces the size of the class in a generalisation bound.

Sit it: `make sit UNIT=QNT-801/uml/u02`

<a id="u03"></a>

## u03: Rademacher complexity and PAC-Bayes bounds

`QNT-801/uml/u03` · read: Chapter 26 (Rademacher complexity, Massart's lemma, linear classes) and Chapter 31 (PAC-Bayes) · 5 hours

The edition's own exercises: Exercises of Chapters 26 and 31

**Before reading, attempt these two questions.**

1. Rademacher complexity asks how well a class can correlate with random signs on the sample. Why is that a measure of the capacity to overfit?
2. A PAC-Bayes bound charges a learned distribution $Q$ over hypotheses for its distance from a prior $P$. Which distance is used, and when must $P$ be fixed?

**Worked example.** For a finite set $A$ of vectors in $R^m$ define $R(A) = \frac{1}{m} E_\sigma \max_{a \in A} \sum_i \sigma_i a_i$ with independent uniform signs $\sigma_i$. Compute $R(A)$ exactly for $A = \{(1,1), (1,-1)\}$.

1. For signs $(\sigma_1,\sigma_2)$ the two inner products are $\sigma_1 + \sigma_2$ and $\sigma_1 - \sigma_2$.
2. Their maximum is $\sigma_1 + |\sigma_2| = \sigma_1 + 1$.
3. Its expectation is $0 + 1 = 1$. Divide by $m = 2$.

Answer: $R(A) = 1/2$.

**Now you, with some steps given.** With the same definition, compute $R(A)$ exactly for $A = \{(1,1,1), (-1,1,1), (1,1,-1)\}$ in $R^3$.

1. The three inner products are $\sigma_1+\sigma_2+\sigma_3$, $-\sigma_1+\sigma_2+\sigma_3$ and $\sigma_1+\sigma_2-\sigma_3$; all contain $\sigma_2$, which has mean zero and can be pulled out of the maximum.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how a data-dependent complexity measure (Rademacher complexity) and a PAC-Bayes bound each turn a training error into a statement about the true error.

Sit it: `make sit UNIT=QNT-801/uml/u03`
