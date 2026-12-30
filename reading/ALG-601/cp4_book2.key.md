# Competitive Programming 4: Book 2: Answer Key

`ALG-601` · [assignment sheets](cp4_book2.md) · [test forms](cp4_book2.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Number theory and counting: modular inverses, divisor functions, binomial coefficients

**Opening questions**

1. $3^3 = 27 \equiv 1 \pmod{13}$, and $200 = 3 \cdot 66 + 2$, so $3^{200} \equiv 3^2 = 9$.
2. $O(n \log \log n)$ time and $O(n)$ memory. For $n = 10^7$ that is a few times $10^7$ steps, which fits.

**The steps left to you**

1. Divide the congruence by 7 to get one modulo 13.
2. Invert 3 modulo 13 and solve.
3. List the 7 lifts modulo 91.

Answer: $3x \equiv 2 \pmod{13}$ gives $x \equiv 5$ (since $3 \cdot 9 = 27 \equiv 1$ and $9 \cdot 2 = 18 \equiv 5$). Solutions: 5, 18, 31, 44, 57, 70, 83.

**Form A**

- **a1.** $7560 = 2^3 \cdot 3^3 \cdot 5 \cdot 7$. Divisors: $4 \cdot 4 \cdot 2 \cdot 2 = 64$. $\varphi(N) = 7560 \cdot \frac{1}{2} \cdot \frac{2}{3} \cdot \frac{4}{5} \cdot \frac{6}{7} = 1728$.
- **a2.** All paths: $\binom{11}{5} = 462$. Paths through $(3,2)$: $\binom{5}{2} \cdot \binom{6}{3} = 10 \cdot 20 = 200$. Answer: 262.

**Form B**

- **b1.** $9900 = 2^2 \cdot 3^2 \cdot 5^2 \cdot 11$. Divisors: $3 \cdot 3 \cdot 3 \cdot 2 = 54$. $\varphi(N) = 9900 \cdot \frac{1}{2} \cdot \frac{2}{3} \cdot \frac{4}{5} \cdot \frac{10}{11} = 2400$.
- **b2.** All paths: $\binom{11}{4} = 330$. Paths through $(2,3)$: $\binom{5}{2} \cdot \binom{6}{1} = 10 \cdot 6 = 60$. Answer: 270.

**Explanation: one point for each**

- Precompute the factorials modulo $p$ up to the largest $n$ in $O(n)$.
- Compute the inverse of the largest factorial once by Fermat's little theorem, as its power $p - 2$, in $O(\log p)$.
- Fill the other inverse factorials downward with one multiplication each.
- Each query is then three table lookups and two multiplications: $n! \cdot (r!)^{-1} \cdot ((n-r)!)^{-1}$.
- This needs $p$ prime and larger than $n$, so that no factorial is divisible by $p$.

## u02: String matching: the prefix function, hashing and suffix arrays

**Opening questions**

1. Text: $n$ copies of the letter a. Pattern: $m - 1$ copies of a followed by b. Every alignment matches $m - 1$ characters before it fails.
2. $h[r] - h[l] \cdot b^{\,r-l}$, reduced modulo the modulus, with the powers of $b$ precomputed.

**The steps left to you**

1. Scan the text once, keeping the length of the longest pattern prefix that ends at the current text position, and fall back through the prefix function on a mismatch.
2. Report a match whenever that length reaches 7, then fall back to 3 and continue.

Answer: The pattern starts at positions 3 and 7. The two occurrences overlap in the three characters aab.

**Form A**

- **a1.** `[0, 0, 0, 1, 2, 3, 4, 5, 6, 7]`. The smallest period is $10 - 7 = 3$. Since 3 does not divide 10, the string is not a whole number of copies of abc; it is three copies and one extra a.
- **a2.** Suffix array `[1, 4, 2, 5, 0, 3]` (enses, es, nses, s, senses, ses). Common prefixes of neighbours: `[1, 0, 0, 1, 2]`. Distinct substrings: $\frac{6 \cdot 7}{2} - (1 + 0 + 0 + 1 + 2) = 21 - 4 = 17$.

**Form B**

- **b1.** `[0, 0, 1, 1, 2, 3, 2, 3, 4, 5]`. The smallest period is $10 - 5 = 5$. Since 5 divides 10, the string is exactly two copies of abaab.
- **b2.** Suffix array `[0, 2, 5, 1, 4, 3]` (cocoon, coon, n, ocoon, on, oon). Common prefixes of neighbours: `[2, 0, 0, 1, 1]`. Distinct substrings: $\frac{6 \cdot 7}{2} - (2 + 0 + 0 + 1 + 1) = 21 - 4 = 17$.

**Explanation: one point for each**

- The scan keeps one number: the length $k$ of the longest pattern prefix that ends at the current text position.
- Each text character raises $k$ by at most 1.
- Each fallback lowers $k$ by at least 1, and $k$ never goes below 0.
- So the total number of fallbacks over the whole scan is at most the total number of increases, which is at most $n$.
- The same argument on the pattern alone bounds the cost of building the prefix function by $O(m)$.

## u03: Network flow, minimum cuts and bipartite matching

**Opening questions**

1. In any network the largest value of a flow from the source to the sink equals the smallest total capacity of the edges leaving a set that contains the source and not the sink.
2. Yes: $500 \cdot 10^5 = 5 \cdot 10^7$ in the worst case, and it rarely gets near that. Hopcroft-Karp at $O(E \sqrt{V})$ is only needed for larger inputs.

**The steps left to you**

1. Augment along $s, b, d, t$ by as much as $b \to d$ now allows.
2. Find the vertices still reachable from $s$ in the residual graph and add up the capacities leaving that set.

Answer: Maximum flow 9. The reachable set is again $\{s, a, b\}$; the edges leaving it are $a \to c$ 6 and $b \to d$ 3.

**Form A**

- **a1.** Maximum flow 12. Reachable set $\{s, b\}$. Cut edges: $s \to a$ 7, $b \to a$ 2, $b \to d$ 3, total 12.
- **a2.** Source to each task with capacity 1; task to each allowed machine with capacity 1; each machine to the sink with capacity 2. All tasks fit exactly when the maximum flow is 6. Here it is 5: tasks 1, 2 and 3 all need machine 1, which takes only 2.

**Form B**

- **b1.** Maximum flow 12. Reachable set $\{s, a, b, c, e\}$. Cut edges: $a \to d$ 3, $b \to d$ 4, $e \to d$ 1, $e \to t$ 4, total 12.
- **b2.** Edge-disjoint: give every edge capacity 1; the maximum flow is the answer, here 3 (through $a, c, d$; through $b, c, e$; through $f$). Vertex-disjoint: also split every inner vertex into an in-copy and an out-copy joined by an edge of capacity 1; the answer is 2, because every path passes through $c$ or $f$, and the paths $s, f, t$ and $s, b, c, d, t$ share no inner vertex.

**Explanation: one point for each**

- A reverse edge with capacity equal to the current flow lets a later augmenting path cancel flow that an earlier path placed badly.
- Without reverse edges a greedy choice of paths can get stuck below the maximum.
- When the sink is unreachable, let $S$ be the set of vertices reachable from the source in the residual graph.
- Every edge leaving $S$ is full and every edge entering $S$ carries no flow, otherwise the residual graph would extend $S$.
- So the flow value equals the capacity of that cut, and no flow can exceed any cut.
