# Computational Complexity: A Modern Approach: Assignment Sheets

`THY-801` · Sanjeev Arora and Boaz Barak · Cambridge University Press, 2009, first edition (the authors' draft on the book's site has the same chapter 8) · [course reading page](README.md) · [test forms](arora_barak.tests.md) · [answer key](arora_barak.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Interactive proofs: definitions, private coins and public coins

`THY-801/arora_barak/u01` · read: Chapter 8, the opening sections: interactive proofs with a deterministic verifier, the class IP, the protocol for graph nonisomorphism, public coins and AM, the set lower bound protocol · 4 hours

**Before reading, attempt these two questions.**

1. Why does an interactive proof with a deterministic verifier recognise nothing beyond NP?
2. State completeness and soundness for the class IP.

**Worked example.** In the private-coin protocol for graph nonisomorphism the verifier picks a secret bit $b$, sends a random relabelling $H$ of $G_b$, and accepts if the prover returns $b$. With $G_0$ the cycle 1-2-3-4-1 and $G_1$ the path 1-2-3-4 with the extra edge 1-3, the verifier sends $H$ with edges 1-3, 3-2, 2-4, 4-1. What does the honest prover answer, and why can it always answer correctly here?

1. $G_0$ has degree sequence 2, 2, 2, 2; $G_1$ has degrees 2, 2, 3, 1, so the graphs are not isomorphic.
2. $H$ is the cycle 1-3-2-4-1: every node has degree 2.
3. So $H$ is isomorphic to $G_0$ and not to $G_1$; the prover answers $b = 0$.
4. Whenever the two graphs are not isomorphic, $H$ is isomorphic to exactly one of them, and an unbounded prover can find which.

Answer: The prover answers 0; completeness is perfect because a relabelling of $G_b$ is isomorphic to only one of two nonisomorphic graphs.

**Now you, with some steps given.** Suppose the two graphs in the protocol are in fact isomorphic. How many independent rounds make the chance that a cheating prover passes all of them fall below $10^{-6}$?

1. When the graphs are isomorphic, $H$ has the same distribution for $b = 0$ and $b = 1$, so the prover's answer is independent of $b$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain closed-book why the private-coin protocol for graph nonisomorphism convinces the verifier, and what changes when the coins must be public.

Sit it: `make sit UNIT=THY-801/arora_barak/u01`

<a id="u02"></a>

## u02: The sum-check protocol and IP = PSPACE

`THY-801/arora_barak/u02` · read: Chapter 8, the section proving IP = PSPACE: arithmetization, the sum-check protocol, and the protocol for TQBF · 5 hours

**Before reading, attempt these two questions.**

1. What is arithmetization of a Boolean formula?
2. Why is it useful for an interactive proof that two different polynomials of degree at most $d$ over a field agree on at most $d$ points?

**Worked example.** Run the sum-check protocol over $\mathbb{F}_{13}$ for $g(x_1, x_2, x_3) = x_1 x_2 + 2 x_3$ summed over $\{0,1\}^3$, with the verifier's random points $r_1 = 3$, $r_2 = 5$, $r_3 = 7$. Give every message and every check.

1. Claimed sum: $x_1 x_2$ contributes 2 and $2x_3$ contributes $2 \cdot 4 = 8$, so the claim is 10.
2. Round 1: $s_1(X) = \sum_{x_2, x_3} (X x_2 + 2 x_3) = 2X + 4$. Check: $s_1(0) + s_1(1) = 4 + 6 = 10$.
3. The verifier sends $r_1 = 3$; the new claim is $s_1(3) = 10$.
4. Round 2: $s_2(X) = \sum_{x_3} (3X + 2x_3) = 6X + 2$. Check: $s_2(0) + s_2(1) = 2 + 8 = 10$. New claim $s_2(5) = 32 \bmod 13 = 6$.
5. Round 3: $s_3(X) = 15 + 2X = 2 + 2X$. Check: $s_3(0) + s_3(1) = 2 + 4 = 6$. New claim $s_3(7) = 16 \bmod 13 = 3$.
6. Final check: the verifier evaluates $g(3, 5, 7) = 15 + 14 = 29 \bmod 13 = 3$ itself, which matches.

Answer: Sum 10; messages $2X + 4$, $6X + 2$, $2X + 2$; intermediate claims 10, 6, 3; the final evaluation $g(3,5,7) = 3$ matches and the verifier accepts.

**Now you, with some steps given.** Arithmetize $\varphi = (x_1 \lor \lnot x_2) \land (x_2 \lor x_3)$, give the number of satisfying assignments, and give the prover's first sum-check message for that count.

1. $P(x_1, x_2, x_3) = (1 - (1 - x_1) x_2)(1 - (1 - x_2)(1 - x_3))$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain closed-book the outline of the proof that TQBF has an interactive proof, including why plain arithmetization is not enough.

Sit it: `make sit UNIT=THY-801/arora_barak/u02`
