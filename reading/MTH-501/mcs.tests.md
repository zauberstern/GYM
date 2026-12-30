# Mathematics for Computer Science: Test Forms

`MTH-501` · [assignment sheets](mcs.md) · [answer key](mcs.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Proof methods: contradiction, the well ordering principle and induction

`MTH-501/mcs/u01`

**Form A**

- **a1.** Prove by induction that $\sum_{k=1}^{n} (2k-1)^2 = \frac{n(2n-1)(2n+1)}{3}$ for every integer $n \ge 1$. List the key steps.
- **a2.** Prove by strong induction that every integer amount of postage of 18 cents or more can be made from 4-cent and 7-cent stamps. List the key steps, and state the largest amount that cannot be made.

**Form B**

- **b1.** Prove by induction that $\sum_{k=1}^{n} k(k+1) = \frac{n(n+1)(n+2)}{3}$ for every integer $n \ge 1$. List the key steps.
- **b2.** Prove by strong induction that every integer amount of postage of 14 cents or more can be made from 3-cent and 8-cent stamps. List the key steps, and state the largest amount that cannot be made.

**Explain (both forms).** Explain why strong induction is a valid proof method, using the well ordering principle.

## u02: Number theory: greatest common divisors, modular arithmetic and RSA

`MTH-501/mcs/u02`

**Form A**

- **a1.** An RSA key uses the primes 11 and 13 and the public exponent $e = 7$. Find the modulus, the private exponent $d$, and the encryption of the message $m = 5$.
- **a2.** Find the smallest non-negative $x$ with $x \equiv 4 \pmod{9}$ and $x \equiv 5 \pmod{11}$. Then find the last two digits of $3^{2027}$.

**Form B**

- **b1.** An RSA key uses the primes 7 and 17 and the public exponent $e = 5$. Find the modulus, the private exponent $d$, and the encryption of the message $m = 10$.
- **b2.** Find the smallest non-negative $x$ with $x \equiv 3 \pmod{8}$ and $x \equiv 7 \pmod{11}$. Then find the last two digits of $7^{1003}$.

**Explain (both forms).** Explain why RSA decryption recovers the message: what the keys are and which theorem makes $m^{ed} \equiv m$ hold.

## u03: Graphs: degrees, trees and counting arguments

`MTH-501/mcs/u03`

**Form A**

- **a1.** A tree has exactly 4 vertices of degree 3 and 2 vertices of degree 4, and every other vertex is a leaf. How many leaves does it have? Show the counting argument.
- **a2.** How many cycles of length 4 does the complete graph $K_6$ contain as subgraphs, and how many does the complete bipartite graph $K_{3,4}$ contain?

**Form B**

- **b1.** A tree has exactly 3 vertices of degree 4 and 5 vertices of degree 3, and every other vertex is a leaf. How many leaves does it have? Show the counting argument.
- **b2.** How many cycles of length 5 does the complete graph $K_7$ contain as subgraphs, and how many cycles of length 4 does the complete bipartite graph $K_{4,4}$ contain?

**Explain (both forms).** Explain the handshaking lemma and two consequences of it that you use in counting problems on graphs.

## u04: Sums, asymptotics and recurrences

`MTH-501/mcs/u04`

**Form A**

- **a1.** Solve the recurrence $a_n = a_{n-1} + 6a_{n-2}$ with $a_0 = 2$ and $a_1 = 1$, and give $a_6$.
- **a2.** $T(1) = 1$ and $T(n) = 4T(n/2) + n$ for $n$ a power of 2. Find an exact closed form for $T(n)$, give $T(64)$, and state the order of growth.

**Form B**

- **b1.** Solve the recurrence $a_n = 2a_{n-1} + 8a_{n-2}$ with $a_0 = 3$ and $a_1 = 0$, and give $a_5$.
- **b2.** $T(1) = 1$ and $T(n) = 9T(n/3) + n$ for $n$ a power of 3. Find an exact closed form for $T(n)$, give $T(81)$, and state the order of growth.

**Explain (both forms).** Explain the characteristic equation method for a linear recurrence with constant coefficients and why it produces every solution.
