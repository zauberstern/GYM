# Computational Complexity: A Modern Approach: Answer Key

`THY-801` · [assignment sheets](arora_barak.md) · [test forms](arora_barak.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Interactive proofs: definitions, private coins and public coins

**Opening questions**

1. The prover can predict every question of a deterministic verifier, so the whole transcript can be written down in advance as a certificate and checked in polynomial time.
2. Completeness: for $x$ in the language some prover makes the verifier accept with probability at least $2/3$. Soundness: for $x$ outside the language no prover, however powerful, makes the verifier accept with probability above $1/3$.

**The steps left to you**

1. State the success probability for one round.
2. Find the smallest $k$ with that probability to the power $k$ below $10^{-6}$.

Answer: One round succeeds with probability exactly $1/2$. $2^{-19} \approx 1.9 \cdot 10^{-6}$ and $2^{-20} \approx 9.5 \cdot 10^{-7}$, so 20 rounds.

**Form A**

- **a1.** $2^{-7} = 1/128$. A random relabelling of $G_0$ and a random relabelling of $G_1$ have the same distribution when the graphs are isomorphic, so the message carries no information about $b$ and any answer is right with probability exactly $1/2$ per round. $2^{-10} = 1/1024 \le 0.001$ while $2^{-9} > 0.001$, so 10 rounds.
- **a2.** $k = 8$, since $64 < 100 \le 128$. $p = 100/256 \approx 0.391$. If $|S| \ge K$ the target has a preimage in $S$ with probability at least $\frac{3}{4} p \approx 0.293$ (inclusion and exclusion with pairwise independence). If $|S| \le K/2$ the probability is at most $p/2 \approx 0.195$ (union bound). The gap is then amplified by repetition.

**Form B**

- **b1.** The squares modulo 23 are 1, 2, 3, 4, 6, 8, 9, 12, 13, 16, 18. The number 15 is not among them, so it must be $a r^2$ (indeed $5 \cdot 49 = 245 \equiv 15$) and the prover answers that the bit was 1. If $a$ were a square, both kinds of message would be uniformly random squares, so each answer is right with probability $1/2$ and 8 rounds pass with probability $2^{-8} = 1/256$.
- **b2.** $k = 11$, since $512 < 1000 \le 1024$. $p = 1000/2048 \approx 0.488$. If $|S| \ge K$ the acceptance probability is at least $\frac{3}{4} p \approx 0.366$. If $|S| \le K/2$ it is at most $p/2 \approx 0.244$.

**Explanation: one point for each**

- The verifier hides a bit $b$ and sends a random relabelling of $G_b$.
- If the graphs are not isomorphic, an all-powerful prover can tell which graph the message came from, so it always answers correctly.
- If they are isomorphic, the message has the same distribution for both bits, so any prover is right with probability one half per round.
- With public coins the prover sees the randomness, so hiding a bit is impossible and this protocol breaks.
- The public-coin version instead has the prover show that a set built from the two graphs is large, using a random hash function and the set lower bound protocol.

## u02: The sum-check protocol and IP = PSPACE

**Opening questions**

1. Replacing the formula by a polynomial that agrees with it on 0 and 1: $x \land y$ becomes $xy$, $\lnot x$ becomes $1 - x$, and $x \lor y$ becomes $1 - (1-x)(1-y)$. The polynomial can then be evaluated at any field element.
2. If a cheating prover sends a polynomial different from the true one, a random evaluation point exposes the difference except with probability at most $d$ divided by the field size.

**The steps left to you**

1. Sum $P$ over $x_2, x_3 \in \{0,1\}$ with $x_1$ left as the variable $X$.
2. Check that the message at 0 plus the message at 1 gives the count.

Answer: For $x_2 = 0$ the polynomial is $x_3$, which sums to 1; for $x_2 = 1$ it is $X$, counted twice. So $s_1(X) = 1 + 2X$, and $s_1(0) + s_1(1) = 1 + 3 = 4$ satisfying assignments.

**Form A**

- **a1.** Sum 7. $s_1(X) = 5X + 1$ (check $1 + 6 = 7$); claim $s_1(4) = 21 \bmod 11 = 10$. $s_2(X) = 6X + 2$ (check $2 + 8 = 10$); claim $s_2(6) = 38 \bmod 11 = 5$. $s_3(X) = 6X + 5$ (check $5 + 0 = 5$); claim $s_3(9) = 59 \bmod 11 = 4$. Final check: $g(4, 6, 9) = 48 + 54 + 12 = 114 \bmod 11 = 4$, accept.
- **a2.** At most $nd/p = 60/p$. Facts: in the first round where the prover's polynomial differs from the true one, the two agree at the random point with probability at most $d/p$ (a nonzero polynomial of degree $d$ has at most $d$ roots); a union bound over the $n$ rounds gives $nd/p$. $60/p \le 0.01$ needs $p \ge 6000$; the smallest such prime is 6007.

**Form B**

- **b1.** Sum 15. $s_1(X) = 3X + 6$ (check $6 + 9 = 15$); claim $s_1(5) = 21 \bmod 17 = 4$. $s_2(X) = 11X + 5$ (check $5 + 16 = 21 \equiv 4$); claim $s_2(2) = 27 \bmod 17 = 10$. $s_3(X) = 15X + 6$ (check $6 + 21 = 27 \equiv 10$); claim $s_3(11) = 171 \bmod 17 = 1$. Final check: $g(5, 2, 11) = 55 + 6 + 110 = 171 \bmod 17 = 1$, accept.
- **b2.** At most $nd/p = 100/p$. Facts: two different polynomials of degree at most $d$ agree at a random point with probability at most $d/p$, so a false claim survives a round only with that probability; a union bound over the $n$ rounds gives $nd/p$. $100/p \le 0.001$ needs $p \ge 100000$; the smallest such prime is 100003.

**Explanation: one point for each**

- Arithmetize the matrix, and turn each existential quantifier into a sum over 0 and 1 and each universal quantifier into a product over 0 and 1; the formula is true iff the resulting number is nonzero.
- Each product can double the degree, so after many quantifiers the polynomials a prover would have to send have exponential degree.
- A linearization operator on a variable replaces the polynomial by one of degree 1 in that variable that agrees with it on 0 and 1; inserting these before each quantifier keeps every degree small.
- The protocol removes one operator per round: the prover sends a low-degree univariate polynomial, the verifier checks it against the current claim and replaces the variable by a random field element.
- Soundness follows from the root bound and a union bound over the rounds; the other inclusion holds because an optimal prover strategy can be computed in polynomial space.
