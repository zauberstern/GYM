# Mathematics for Computer Science: Answer Key

`MTH-501` · [assignment sheets](mcs.md) · [test forms](mcs.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Proof methods: contradiction, the well ordering principle and induction

**Opening questions**

1. The base case proves the statement for the first value. The inductive step proves that the statement for $n$ implies the statement for $n + 1$; the hypothesis is the statement for that one arbitrary $n$, not for all $n$.
2. Assume $\sqrt{2} = \frac{a}{b}$ in lowest terms. Then $a^2 = 2b^2$ makes $a$ even, and then $b$ is even too, which contradicts lowest terms.

**The steps left to you**

1. Put $\frac{n}{n+1} + \frac{1}{(n+1)(n+2)}$ over the common denominator and factor the numerator.
2. State the conclusion for $n + 1$ and invoke induction.

Answer: $\frac{n(n+2) + 1}{(n+1)(n+2)} = \frac{(n+1)^2}{(n+1)(n+2)} = \frac{n+1}{n+2}$, which is the formula for $n + 1$.

**Form A**

- **a1.** (1) Base case $n = 1$: $1 = \frac{1 \cdot 1 \cdot 3}{3}$. (2) Assume the formula for $n$. (3) Add $(2n+1)^2$: the sum is $\frac{(2n+1)\left(n(2n-1) + 3(2n+1)\right)}{3}$. (4) $2n^2 + 5n + 3 = (n+1)(2n+3)$, giving $\frac{(n+1)(2n+1)(2n+3)}{3}$. (5) This is the formula with $n + 1$ in place of $n$, so induction completes the proof. One mark per step.
- **a2.** (1) Base cases: $18 = 4 + 7 + 7$, $19 = 4 + 4 + 4 + 7$, $20 = 5 \cdot 4$, $21 = 3 \cdot 7$. (2) Hypothesis: every amount from 18 up to $n$ can be made, for some $n \ge 21$. (3) Then $n + 1 - 4 \ge 18$ can be made by the hypothesis. (4) Adding one 4-cent stamp makes $n + 1$. (5) The largest amount that cannot be made is 17. One mark per step.

**Form B**

- **b1.** (1) Base case $n = 1$: $2 = \frac{1 \cdot 2 \cdot 3}{3}$. (2) Assume the formula for $n$. (3) Add $(n+1)(n+2)$: the sum is $\frac{n(n+1)(n+2) + 3(n+1)(n+2)}{3}$. (4) Factor out $(n+1)(n+2)$ to get $\frac{(n+1)(n+2)(n+3)}{3}$. (5) This is the formula with $n + 1$ in place of $n$, so induction completes the proof. One mark per step.
- **b2.** (1) Base cases: $14 = 3 + 3 + 8$, $15 = 5 \cdot 3$, $16 = 2 \cdot 8$. (2) Hypothesis: every amount from 14 up to $n$ can be made, for some $n \ge 16$. (3) Then $n + 1 - 3 \ge 14$ can be made by the hypothesis. (4) Adding one 3-cent stamp makes $n + 1$. (5) The largest amount that cannot be made is 13. One mark per step.

**Explanation: one point for each**

- The well ordering principle says that every non-empty set of non-negative integers has a smallest element.
- Suppose the statement fails for some value; then the set of counterexamples is non-empty and has a smallest element $m$.
- $m$ is not a base case, because the base cases were proved.
- The statement holds for every value below $m$, so the inductive step proves it for $m$.
- That contradicts the choice of $m$, so there are no counterexamples.

## u02: Number theory: greatest common divisors, modular arithmetic and RSA

**Opening questions**

1. $84 = 2 \cdot 30 + 24$, $30 = 1 \cdot 24 + 6$, $24 = 4 \cdot 6 + 0$. The greatest common divisor is 6.
2. Exactly when $\gcd(a, n) = 1$. The extended Euclidean algorithm writes $1 = sa + tn$, and then $s$ is the inverse of $a$ modulo $n$.

**The steps left to you**

1. Write 100 as a multiple of 6 plus a remainder.
2. Reduce the remaining small power of 3 modulo 7.

Answer: $100 = 6 \cdot 16 + 4$, so $3^{100} \equiv 3^4 = 81 \equiv 4 \pmod{7}$.

**Form A**

- **a1.** $n = 143$ and $\phi(n) = 10 \cdot 12 = 120$. $d = 103$, since $7 \cdot 103 = 721 = 6 \cdot 120 + 1$. $5^2 = 25$, $5^4 = 625 \equiv 53$, $5^6 \equiv 53 \cdot 25 \equiv 38$, $5^7 \equiv 38 \cdot 5 = 190 \equiv 47 \pmod{143}$. The ciphertext is 47.
- **a2.** $x = 49$ (the solution is unique modulo 99). For the power: $3^{20} \equiv 1 \pmod{100}$ and $2027 = 20 \cdot 101 + 7$, so $3^{2027} \equiv 3^7 = 2187$, and the last two digits are 87.

**Form B**

- **b1.** $n = 119$ and $\phi(n) = 6 \cdot 16 = 96$. $d = 77$, since $5 \cdot 77 = 385 = 4 \cdot 96 + 1$. $10^2 = 100$, $10^4 = 10000 \equiv 4$, $10^5 \equiv 40 \pmod{119}$. The ciphertext is 40.
- **b2.** $x = 51$ (the solution is unique modulo 88). For the power: $7^4 = 2401 \equiv 1 \pmod{100}$ and $1003 = 4 \cdot 250 + 3$, so $7^{1003} \equiv 7^3 = 343$, and the last two digits are 43.

**Explanation: one point for each**

- The modulus $n = pq$ is a product of two secret primes, and $\phi(n) = (p-1)(q-1)$.
- The public exponent $e$ is chosen coprime to $\phi(n)$, and the private exponent $d$ is its inverse modulo $\phi(n)$.
- Encryption is $c = m^e \bmod n$ and decryption is $c^d \bmod n$.
- $ed = 1 + k\phi(n)$, so $m^{ed} = m \cdot (m^{\phi(n)})^k \equiv m$ by Euler's theorem when $m$ is coprime to $n$.
- Security rests on the difficulty of factoring $n$, since knowing $p$ and $q$ gives $\phi(n)$ and hence $d$.

## u03: Graphs: degrees, trees and counting arguments

**Opening questions**

1. 6 edges. The handshaking lemma: the degrees add up to twice the number of edges, and $12/2 = 6$.
2. $n - 1$ edges. Adding any edge creates exactly one cycle.

**The steps left to you**

1. Count the choices of the triangle.
2. Count the choices of the fourth edge among the edges not in the triangle, and multiply.

Answer: 210 graphs; $\binom{5}{3} \cdot 7 = 70$ of them contain a triangle.

**Form A**

- **a1.** Let there be $L$ leaves, so $6 + L$ vertices and $5 + L$ edges. Degree sum: $4 \cdot 3 + 2 \cdot 4 + L = 2(5 + L)$, so $20 + L = 10 + 2L$ and $L = 10$.
- **a2.** $K_6$: choose 4 vertices in $\binom{6}{4} = 15$ ways; each set of 4 carries 3 different 4-cycles, giving 45. $K_{3,4}$: a 4-cycle uses 2 vertices from each side and each such choice gives exactly one cycle, so $\binom{3}{2}\binom{4}{2} = 18$.

**Form B**

- **b1.** Let there be $L$ leaves, so $8 + L$ vertices and $7 + L$ edges. Degree sum: $3 \cdot 4 + 5 \cdot 3 + L = 2(7 + L)$, so $27 + L = 14 + 2L$ and $L = 13$.
- **b2.** $K_7$: choose 5 vertices in $\binom{7}{5} = 21$ ways; each set of 5 carries $\frac{4!}{2} = 12$ different 5-cycles, giving 252. $K_{4,4}$: 2 vertices from each side, one cycle per choice, so $\binom{4}{2}\binom{4}{2} = 36$.

**Explanation: one point for each**

- The sum of all vertex degrees equals twice the number of edges.
- The proof counts the ends of edges in two ways: each edge has two ends and each vertex is an end as many times as its degree.
- Consequence: the number of vertices of odd degree is even.
- Consequence: in a tree with $n$ vertices the degrees add up to $2(n - 1)$, which fixes the number of leaves once the other degrees are known.
- An even degree sum is necessary for a degree sequence to exist but not sufficient, so a structural argument may still be needed.

## u04: Sums, asymptotics and recurrences

**Opening questions**

1. $2^{n+1} - 1$, from the geometric sum $\sum_{k=0}^{n} x^k = \frac{x^{n+1} - 1}{x - 1}$ with $x = 2$.
2. $\Theta(n\log n)$: the recursion tree has about $\log_2 n$ levels and each level costs $n$ in total.

**The steps left to you**

1. Add the two parts and use $a_0 = 1$ to find $A$.
2. Check the formula against $a_1$ and $a_2$ computed from the recurrence.

Answer: $a_n = 2 \cdot 3^n - 1$. Check: $a_1 = 5$ and $a_2 = 17$.

**Form A**

- **a1.** Characteristic equation $x^2 - x - 6 = 0$ with roots 3 and $-2$. $A + B = 2$ and $3A - 2B = 1$ give $A = B = 1$. $a_n = 3^n + (-2)^n$ and $a_6 = 729 + 64 = 793$.
- **a2.** Try $T(n) = an^2 + bn$: the recurrence forces $b = 2b + 1$, so $b = -1$, and $T(1) = 1$ gives $a = 2$. $T(n) = 2n^2 - n$, $T(64) = 8128$, and $T(n) = \Theta(n^2)$.

**Form B**

- **b1.** Characteristic equation $x^2 - 2x - 8 = 0$ with roots 4 and $-2$. $A + B = 3$ and $4A - 2B = 0$ give $A = 1$, $B = 2$. $a_n = 4^n + 2(-2)^n$ and $a_5 = 1024 - 64 = 960$.
- **b2.** Try $T(n) = an^2 + bn$: the recurrence forces $b = 3b + 1$, so $b = -\frac{1}{2}$, and $T(1) = 1$ gives $a = \frac{3}{2}$. $T(n) = \frac{3n^2 - n}{2}$, $T(81) = 9801$, and $T(n) = \Theta(n^2)$.

**Explanation: one point for each**

- Substituting $a_n = x^n$ turns the recurrence into a polynomial equation in $x$, the characteristic equation.
- Each root $r$ gives a solution $r^n$, and any linear combination of solutions is again a solution because the recurrence is linear.
- A recurrence of order $k$ is fixed by its first $k$ values, and with $k$ distinct roots the $k$ coefficients can be chosen to match them.
- A root repeated twice contributes $r^n$ and $n r^n$.
- A non-homogeneous term is handled by adding one particular solution to the general homogeneous solution.
