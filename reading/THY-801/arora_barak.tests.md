# Computational Complexity: A Modern Approach: Test Forms

`THY-801` · [assignment sheets](arora_barak.md) · [answer key](arora_barak.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Interactive proofs: definitions, private coins and public coins

`THY-801/arora_barak/u01`

**Form A**

- **a1.** The graph nonisomorphism protocol is run for 7 independent rounds on two graphs that are isomorphic. What is the largest probability with which any prover passes all rounds, and why can no strategy beat it? How many rounds push it to at most $0.001$?
- **a2.** In the set lower bound protocol the prover claims $|S| \ge K$ with $K = 100$. The verifier hashes into $\{0,1\}^k$ with $2^{k-2} < K \le 2^{k-1}$ using a pairwise independent hash function and a random target $y$. Find $k$ and $p = K/2^k$, and give the bounds on the acceptance probability when $|S| \ge K$ and when $|S| \le K/2$.

**Form B**

- **b1.** In the protocol for quadratic nonresiduosity modulo the prime 23, the claim is that $a = 5$ is not a square. The verifier picks $r = 7$ and a secret bit, and sends $15$, which is either $r^2$ or $a r^2$ modulo 23. What does the honest prover answer and why? If $a$ were a square, what is the largest probability of passing 8 independent rounds?
- **b2.** In the set lower bound protocol the prover claims $|S| \ge K$ with $K = 1000$. The verifier hashes into $\{0,1\}^k$ with $2^{k-2} < K \le 2^{k-1}$ using a pairwise independent hash function and a random target $y$. Find $k$ and $p = K/2^k$, and give the bounds on the acceptance probability when $|S| \ge K$ and when $|S| \le K/2$.

**Explain (both forms).** Explain closed-book why the private-coin protocol for graph nonisomorphism convinces the verifier, and what changes when the coins must be public.

## u02: The sum-check protocol and IP = PSPACE

`THY-801/arora_barak/u02`

**Form A**

- **a1.** Run the sum-check protocol over $\mathbb{F}_{11}$ for $g(x_1, x_2, x_3) = 2 x_1 x_2 + x_2 x_3 + 3 x_1$ summed over $\{0,1\}^3$, with random points $r_1 = 4$, $r_2 = 6$, $r_3 = 9$. Give the claimed sum, the three messages, the claim after each round and the final check.
- **a2.** A sum-check instance has $n = 20$ variables and degree at most $d = 3$ in each variable. Bound the probability that a prover with a false claim is accepted over a field of size $p$, name the two facts the bound rests on, and find the smallest prime $p$ that makes the bound at most 1 percent.

**Form B**

- **b1.** Run the sum-check protocol over $\mathbb{F}_{17}$ for $g(x_1, x_2, x_3) = x_1 x_3 + 3 x_2 + x_1 x_2 x_3$ summed over $\{0,1\}^3$, with random points $r_1 = 5$, $r_2 = 2$, $r_3 = 11$. Give the claimed sum, the three messages, the claim after each round and the final check.
- **b2.** A sum-check instance has $n = 50$ variables and degree at most $d = 2$ in each variable. Bound the probability that a prover with a false claim is accepted over a field of size $p$, name the two facts the bound rests on, and find the smallest prime $p$ that makes the bound at most $0.001$.

**Explain (both forms).** Explain closed-book the outline of the proof that TQBF has an interactive proof, including why plain arithmetization is not enough.
