# Mathematics for Computer Science: Assignment Sheets

`MTH-501` · Eric Lehman, F. Thomson Leighton and Albert R. Meyer · MIT OpenCourseWare 6.042J text, revision of 2018 · [course reading page](README.md) · [test forms](mcs.tests.md) · [answer key](mcs.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Proof methods: contradiction, the well ordering principle and induction

`MTH-501/mcs/u01` · read: Chapter 1 (What is a proof?), Chapter 2 (The well ordering principle) and Chapter 5 (Induction), including strong induction · 6 hours

The edition's own exercises: Chapters 1, 2 and 5: the class problems and homework problems on induction and on the well ordering principle

**Before reading, attempt these two questions.**

1. Name the two parts of a proof by ordinary induction and say exactly what the induction hypothesis lets you assume.
2. In the standard proof that $\sqrt{2}$ is irrational, what is assumed and what contradiction is reached?

**Worked example.** Prove by induction that $\sum_{k=1}^{n} k \cdot k! = (n+1)! - 1$ for every integer $n \ge 1$.

1. Statement $P(n)$: the sum up to $n$ equals $(n+1)! - 1$.
2. Base case $n = 1$: the left side is $1 \cdot 1! = 1$ and the right side is $2! - 1 = 1$.
3. Inductive step: assume $P(n)$ for some $n \ge 1$. Add the next term $(n+1)(n+1)!$ to both sides.
4. The right side becomes $(n+1)! - 1 + (n+1)(n+1)! = (n+2)(n+1)! - 1 = (n+2)! - 1$.
5. This is $P(n+1)$, so by induction $P(n)$ holds for all $n \ge 1$.

Answer: Proved: base case $n = 1$, and the step uses $(n+1)! + (n+1)(n+1)! = (n+2)!$.

**Now you, with some steps given.** Prove by induction that $\sum_{k=1}^{n} \frac{1}{k(k+1)} = \frac{n}{n+1}$ for every integer $n \ge 1$.

1. Base case $n = 1$: both sides equal $\frac{1}{2}$.
2. Inductive step: assume the formula for $n$ and add the term $\frac{1}{(n+1)(n+2)}$ to both sides.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why strong induction is a valid proof method, using the well ordering principle.

Sit it: `make sit UNIT=MTH-501/mcs/u01`

<a id="u02"></a>

## u02: Number theory: greatest common divisors, modular arithmetic and RSA

`MTH-501/mcs/u02` · read: Chapter 9 (Number theory): divisibility, the greatest common divisor and the extended Euclidean algorithm, modular arithmetic, multiplicative inverses, Euler's theorem and RSA · 7 hours

The edition's own exercises: Chapter 9: the problems on the extended Euclidean algorithm, modular inverses, Euler's theorem and RSA

**Before reading, attempt these two questions.**

1. Use Euclid's algorithm to find the greatest common divisor of 84 and 30, writing each division step.
2. When does an integer $a$ have a multiplicative inverse modulo $n$, and how is the inverse found?

**Worked example.** Find the multiplicative inverse of 17 modulo 60 with the extended Euclidean algorithm, and use it to solve $17x \equiv 5 \pmod{60}$.

1. $60 = 3 \cdot 17 + 9$, $17 = 1 \cdot 9 + 8$, $9 = 1 \cdot 8 + 1$.
2. Back substitute: $1 = 9 - 8 = 9 - (17 - 9) = 2 \cdot 9 - 17 = 2(60 - 3 \cdot 17) - 17 = 2 \cdot 60 - 7 \cdot 17$.
3. So $17 \cdot (-7) \equiv 1$, and the inverse is $-7 \equiv 53 \pmod{60}$.
4. $x \equiv 53 \cdot 5 = 265 \equiv 25 \pmod{60}$.
5. Check: $17 \cdot 25 = 425 = 7 \cdot 60 + 5$.

Answer: The inverse is 53 and $x \equiv 25 \pmod{60}$.

**Now you, with some steps given.** Find the remainder when $3^{100}$ is divided by 7.

1. 7 is prime and does not divide 3, so Fermat's little theorem gives $3^6 \equiv 1 \pmod{7}$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why RSA decryption recovers the message: what the keys are and which theorem makes $m^{ed} \equiv m$ hold.

Sit it: `make sit UNIT=MTH-501/mcs/u02`

<a id="u03"></a>

## u03: Graphs: degrees, trees and counting arguments

`MTH-501/mcs/u03` · read: Chapter 12 (Simple graphs): vertex degrees and the handshaking lemma, bipartite graphs, connectivity, trees and colouring; with the counting rules of Chapter 15 (Cardinality rules) as needed · 7 hours

The edition's own exercises: Chapter 12: the problems on degrees, bipartite graphs and trees

**Before reading, attempt these two questions.**

1. A simple graph has five vertices with degrees 3, 3, 2, 2 and 2. How many edges does it have, and which fact gives the answer?
2. How many edges does a tree with $n$ vertices have, and what happens if one more edge is added between two of its vertices?

**Worked example.** Is there a simple graph on six vertices with degrees 5, 5, 4, 3, 2, 1? Prove your answer.

1. The degree sum is 20, which is even, so the handshaking lemma does not rule it out.
2. A vertex of degree 5 in a six-vertex simple graph is joined to every other vertex.
3. There are two such vertices, so each of the other four vertices is joined to both of them and has degree at least 2.
4. But one of those four vertices is required to have degree 1, a contradiction.

Answer: No such graph exists.

**Now you, with some steps given.** How many simple graphs on the labelled vertices 1 to 5 have exactly 4 edges, and how many of those contain a triangle?

1. There are $\binom{5}{2} = 10$ possible edges, so there are $\binom{10}{4} = 210$ graphs with 4 edges.
2. Two different triangles share at most one edge and so need at least 5 edges; a graph with 4 edges therefore contains at most one triangle.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain the handshaking lemma and two consequences of it that you use in counting problems on graphs.

Sit it: `make sit UNIT=MTH-501/mcs/u03`

<a id="u04"></a>

## u04: Sums, asymptotics and recurrences

`MTH-501/mcs/u04` · read: Chapter 14 (Sums and asymptotics) and Chapter 22 (Recurrences): geometric sums, asymptotic notation, linear recurrences and divide-and-conquer recurrences · 6 hours

The edition's own exercises: Chapter 14, the problems on sums and asymptotic notation, and Chapter 22, the problems on linear and divide-and-conquer recurrences

**Before reading, attempt these two questions.**

1. Give a closed form for $1 + 2 + 4 + \cdots + 2^n$ and say which general formula it comes from.
2. Merge sort satisfies $T(n) = 2T(n/2) + n$. What is its order of growth, and why?

**Worked example.** Solve the recurrence $a_n = 5a_{n-1} - 6a_{n-2}$ with $a_0 = 1$ and $a_1 = 4$, and give $a_5$.

1. Try $a_n = x^n$: the characteristic equation is $x^2 - 5x + 6 = 0$, with roots 2 and 3.
2. The general solution is $a_n = A \cdot 2^n + B \cdot 3^n$.
3. Initial conditions: $A + B = 1$ and $2A + 3B = 4$, so $B = 2$ and $A = -1$.
4. $a_n = 2 \cdot 3^n - 2^n$, and $a_5 = 486 - 32 = 454$.
5. Check with the recurrence: 1, 4, 14, 46, 146, 454.

Answer: $a_n = 2 \cdot 3^n - 2^n$; $a_5 = 454$.

**Now you, with some steps given.** Solve the recurrence $a_n = 3a_{n-1} + 2$ with $a_0 = 1$.

1. A constant sequence $a_n = c$ satisfies the recurrence when $c = 3c + 2$, that is $c = -1$.
2. The homogeneous part $a_n = 3a_{n-1}$ has solutions $A \cdot 3^n$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain the characteristic equation method for a linear recurrence with constant coefficients and why it produces every solution.

Sit it: `make sit UNIT=MTH-501/mcs/u04`
