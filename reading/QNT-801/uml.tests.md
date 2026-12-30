# Understanding Machine Learning: From Theory to Algorithms: Test Forms

`QNT-801` · [assignment sheets](uml.md) · [answer key](uml.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: PAC learning and finite hypothesis classes

`QNT-801/uml/u01`

**Form A**

- **a1.** The class is all conjunctions of literals over 10 Boolean variables (each variable appears plain, negated or not at all). Under realizability, how many examples make every ERM hypothesis have true error at most $0.1$ with probability at least $0.95$? State the size of the class and the bound you use.
- **a2.** A model is chosen by ERM from $2^{20}$ candidate configurations using $m = 5000$ held-out examples and the 0-1 loss; nothing is assumed about realizability. With probability at least $0.99$, how far can the training error of any candidate be from its true error, and how far can the chosen one be from the best candidate? Give both numbers and the reason for the factor between them.

**Form B**

- **b1.** The class is every Boolean function of 4 binary features. Under realizability, how many examples make every ERM hypothesis have true error at most $0.02$ with probability at least $0.99$? State the size of the class and the bound you use.
- **b2.** A rule is chosen by ERM from the $3^{15}$ conjunctions over 15 Boolean variables using $m = 20000$ examples and the 0-1 loss; nothing is assumed about realizability. With probability at least $0.95$, how far can the training error of any conjunction be from its true error, and how far can the chosen one be from the best conjunction? Give both numbers and the reason for the factor between them.

**Explain (both forms).** Explain, without notes, why empirical risk minimisation over a finite class generalises, and why the agnostic case needs more data.

## u02: VC dimension and the growth function

`QNT-801/uml/u02`

**Form A**

- **a1.** Let $H$ be the class of indicators of unit-length intervals $[a, a+1]$ on the real line, with $a$ real. Find the VC dimension and prove both directions.
- **a2.** A class has VC dimension 3. By Sauer's lemma, at most how many distinct labellings can it produce on 10 points, and what fraction of all labellings is that? Then say in one sentence why this polynomial count is what makes learning possible.

**Form B**

- **b1.** Let $H$ be the class of functions $h_c(x) = 1$ if $|x - c| \ge 1$ and $0$ otherwise on the real line, with $c$ real (everything outside an open window of width 2). Find the VC dimension and prove both directions.
- **b2.** A class has VC dimension 4. By Sauer's lemma, at most how many distinct labellings can it produce on 12 points, and what fraction of all labellings is that? Then say in one sentence why a class of infinite VC dimension cannot be PAC learned.

**Explain (both forms).** Explain what the VC dimension measures and how it replaces the size of the class in a generalisation bound.

## u03: Rademacher complexity and PAC-Bayes bounds

`QNT-801/uml/u03`

**Form A**

- **a1.** With $R(A) = \frac{1}{m} E_\sigma \max_{a \in A} \sum_i \sigma_i a_i$, compute $R(A)$ exactly for $A = \{(1,1,1), (1,-1,-1)\}$ in $R^3$. Show the reduction you use.
- **a2.** A stochastic classifier draws weights from $Q = N(w, \sigma^2 I)$; the prior is $P = N(0, \sigma^2 I)$. Given $\|w\|^2 = 50$, $\sigma = 0.5$, $m = 50000$ training examples, $\delta = 0.05$ and empirical error $L_S(Q) = 0.08$, evaluate the bound $L_D(Q) \le L_S(Q) + \sqrt{(KL(Q\|P) + \ln(m/\delta))/(2(m-1))}$. Is it vacuous?

**Form B**

- **b1.** With $R(A) = \frac{1}{m} E_\sigma \max_{a \in A} \sum_i \sigma_i a_i$, compute $R(A)$ exactly for the three unit coordinate vectors $A = \{(1,0,0), (0,1,0), (0,0,1)\}$ in $R^3$. Show the reduction you use.
- **b2.** A stochastic classifier draws weights from $Q = N(w, \sigma^2 I)$; the prior is $P = N(0, \sigma^2 I)$. Given $\|w\|^2 = 36$, $\sigma = 0.2$, $m = 20000$ training examples, $\delta = 0.01$ and empirical error $L_S(Q) = 0.05$, evaluate the bound $L_D(Q) \le L_S(Q) + \sqrt{(KL(Q\|P) + \ln(m/\delta))/(2(m-1))}$. Which single change to the setup shrinks the bound fastest, and why?

**Explain (both forms).** Explain how a data-dependent complexity measure (Rademacher complexity) and a PAC-Bayes bound each turn a training error into a statement about the true error.
