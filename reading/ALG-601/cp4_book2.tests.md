# Competitive Programming 4: Book 2: Test Forms

`ALG-601` · [assignment sheets](cp4_book2.md) · [answer key](cp4_book2.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Number theory and counting: modular inverses, divisor functions, binomial coefficients

`ALG-601/cp4_book2/u01`

**Form A**

- **a1.** For $N = 7560$ give the prime factorisation, the number of positive divisors, and Euler's function $\varphi(N)$.
- **a2.** A path on the integer grid goes from $(0,0)$ to $(6,5)$ in unit steps right or up. How many such paths avoid the point $(3,2)$? Show the count as a difference of products of binomial coefficients.

**Form B**

- **b1.** For $N = 9900$ give the prime factorisation, the number of positive divisors, and Euler's function $\varphi(N)$.
- **b2.** A path on the integer grid goes from $(0,0)$ to $(7,4)$ in unit steps right or up. How many such paths avoid the point $(2,3)$? Show the count as a difference of products of binomial coefficients.

**Explain (both forms).** Explain how to answer many queries for $\binom{n}{r} \bmod p$ with $n$ up to $10^6$ and $p = 10^9 + 7$.

## u02: String matching: the prefix function, hashing and suffix arrays

`ALG-601/cp4_book2/u02`

**Form A**

- **a1.** Compute the prefix function of abcabcabca. From it, give the smallest $p$ such that every character equals the one $p$ places later, and say whether the string is a whole number of copies of its first $p$ characters.
- **a2.** For the string senses give the suffix array (starting positions from 0 in sorted order of the suffixes), the array of longest common prefixes of neighbouring suffixes, and from these the number of distinct non-empty substrings.

**Form B**

- **b1.** Compute the prefix function of abaababaab. From it, give the smallest $p$ such that every character equals the one $p$ places later, and say whether the string is a whole number of copies of its first $p$ characters.
- **b2.** For the string cocoon give the suffix array (starting positions from 0 in sorted order of the suffixes), the array of longest common prefixes of neighbouring suffixes, and from these the number of distinct non-empty substrings.

**Explain (both forms).** Explain why matching with the prefix function takes $O(n + m)$ time even though a single text character can cause several fallbacks.

## u03: Network flow, minimum cuts and bipartite matching

`ALG-601/cp4_book2/u03`

**Form A**

- **a1.** A network has the directed edges with capacities $s \to a$ 7, $s \to b$ 9, $a \to c$ 4, $a \to d$ 5, $b \to a$ 2, $b \to d$ 3, $c \to t$ 8, $d \to c$ 3, $d \to t$ 6. Give the value of a maximum flow, the set of vertices reachable from $s$ in the final residual graph, and the edges of the corresponding minimum cut with their capacities.
- **a2.** Six tasks must each be given to one machine. Task 1, task 2 and task 3 can only run on machine 1; task 4 on machine 1 or 2; task 5 on machine 2 or 3; task 6 only on machine 3. Each machine takes at most 2 tasks. Describe a flow network that decides whether all tasks can be placed, give the largest number that can, and name a set of tasks that proves the shortfall.

**Form B**

- **b1.** A network has the directed edges with capacities $s \to a$ 6, $s \to b$ 5, $s \to c$ 4, $a \to d$ 3, $a \to b$ 2, $b \to d$ 4, $b \to e$ 2, $c \to e$ 5, $d \to t$ 8, $e \to t$ 4, $e \to d$ 1. Give the value of a maximum flow, the set of vertices reachable from $s$ in the final residual graph, and the edges of the corresponding minimum cut with their capacities.
- **b2.** A directed graph has the edges $s \to a$, $s \to b$, $s \to f$, $a \to c$, $a \to f$, $b \to c$, $f \to c$, $c \to d$, $c \to e$, $d \to t$, $e \to t$, $f \to t$. Describe flow networks that give the largest number of $s$ to $t$ paths sharing no edge, and the largest number sharing no vertex other than $s$ and $t$. Give both numbers.

**Explain (both forms).** Explain why the residual graph needs reverse edges, and why a flow is maximum once the sink is unreachable in it.
