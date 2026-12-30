# Competitive Programming 4: Book 2: Assignment Sheets

`ALG-601` · Steven Halim, Felix Halim, Suhendry Effendy · Fourth edition, Book 2 (Chapters 5 to 9), published by the authors through Lulu, 2020 · [course reading page](README.md) · [test forms](cp4_book2.tests.md) · [answer key](cp4_book2.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Number theory and counting: modular inverses, divisor functions, binomial coefficients

`ALG-601/cp4_book2/u01` · read: Chapter 5, Sections 5.3 and 5.4, with Section 5.8 on matrix power · 6 hours

The edition's own exercises: The written exercises of Sections 5.3 and 5.4; solutions to the non-starred ones are in Section 5.9

**Before reading, attempt these two questions.**

1. Compute $3^{200} \bmod 13$ without a calculator.
2. What does the sieve of Eratosthenes cost for all primes up to $n$, and does $n = 10^7$ fit in a second?

**Worked example.** Find the inverse of 43 modulo 1000 with the extended Euclidean algorithm.

1. $1000 = 23 \cdot 43 + 11$, $43 = 3 \cdot 11 + 10$, $11 = 1 \cdot 10 + 1$. The greatest common divisor is 1, so an inverse exists.
2. Back-substitute: $1 = 11 - 10 = 11 - (43 - 3 \cdot 11) = 4 \cdot 11 - 43$.
3. $= 4 \cdot (1000 - 23 \cdot 43) - 43 = 4 \cdot 1000 - 93 \cdot 43$.
4. So $43 \cdot (-93) \equiv 1$, and $-93 \equiv 907 \pmod{1000}$. Check: $43 \cdot 907 = 39001$.

Answer: 907.

**Now you, with some steps given.** Find all $x$ with $0 \le x < 91$ and $21x \equiv 14 \pmod{91}$.

1. $\gcd(21, 91) = 7$ and 7 divides 14, so there are exactly 7 solutions modulo 91.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how to answer many queries for $\binom{n}{r} \bmod p$ with $n$ up to $10^6$ and $p = 10^9 + 7$.

Sit it: `make sit UNIT=ALG-601/cp4_book2/u01`

<a id="u02"></a>

## u02: String matching: the prefix function, hashing and suffix arrays

`ALG-601/cp4_book2/u02` · read: Chapter 6, Sections 6.4 to 6.6 · 6 hours

The edition's own exercises: The written exercises of Sections 6.4 to 6.6; solutions to the non-starred ones are in Section 6.8

**Before reading, attempt these two questions.**

1. Give a text of length $n$ and a pattern of length $m$ on which the naive matcher does about $n \cdot m$ character comparisons.
2. With prefix hashes $h$ of a string under base $b$, where $h[i]$ is the hash of the first $i$ characters, how do you get the hash of the characters at positions $l$ to $r - 1$ in constant time?

**Worked example.** Compute the prefix function of the string abacabab: for each position $i$ (from 0), the length of the longest proper prefix of the first $i + 1$ characters that is also a suffix of them.

1. Positions 0 and 1: 0 and 0 (b does not match a).
2. Position 2 (a): matches the first character, value 1. Position 3 (c): c against b fails, fall back to 0, c against a fails, value 0.
3. Positions 4, 5, 6 (a, b, a): each extends the previous border, values 1, 2, 3.
4. Position 7 (b): the border aba would need c next; fall back to the border of aba, which has length 1; the character after it is b, which matches, value 2.

Answer: `[0, 0, 1, 0, 1, 2, 3, 2]`.

**Now you, with some steps given.** Compute the prefix function of the pattern aabaaab, then use it to find every position (from 0) at which the pattern starts in the text aabaabaaabaaab.

1. The prefix function of aabaaab is `[0, 1, 0, 1, 2, 2, 3]`.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why matching with the prefix function takes $O(n + m)$ time even though a single text character can cause several fallbacks.

Sit it: `make sit UNIT=ALG-601/cp4_book2/u02`

<a id="u03"></a>

## u03: Network flow, minimum cuts and bipartite matching

`ALG-601/cp4_book2/u03` · read: Chapter 8, Sections 8.4 and 8.5 · 6 hours

The edition's own exercises: The written exercises of Sections 8.4 and 8.5; solutions to the non-starred ones are in Section 8.8

**Before reading, attempt these two questions.**

1. State the max-flow min-cut theorem.
2. A bipartite graph has 500 vertices on each side and $10^5$ edges. Is the simple augmenting-path matching algorithm, at $O(V \cdot E)$, fast enough for $10^8$ simple operations?

**Worked example.** A network has the directed edges with capacities $s \to a$ 10, $s \to b$ 8, $a \to b$ 3, $a \to c$ 6, $b \to d$ 7, $c \to b$ 2, $c \to t$ 9, $d \to c$ 4, $d \to t$ 5. Find a maximum flow from $s$ to $t$ and a minimum cut.

1. Augment along $s, a, c, t$ by 6 (limited by $a \to c$).
2. Augment along $s, b, d, t$ by 5 (limited by $d \to t$).
3. Augment along $s, b, d, c, t$ by 2 (limited by what is left on $b \to d$). Total 13.
4. In the residual graph $s$ still reaches $a$ (4 left) and $b$ (1 left, and via $a \to b$), but $a \to c$ and $b \to d$ are full, so nothing else is reachable.
5. The cut $\{s, a, b\}$ has leaving edges $a \to c$ 6 and $b \to d$ 7, capacity 13, equal to the flow, so both are optimal.

Answer: Maximum flow 13; minimum cut $\{s, a, b\}$ against $\{c, d, t\}$.

**Now you, with some steps given.** In the same network lower the capacity of $b \to d$ from 7 to 3. Find the new maximum flow and a minimum cut.

1. Augment along $s, a, c, t$ by 6 as before.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why the residual graph needs reverse edges, and why a flow is maximum once the sink is unreachable in it.

Sit it: `make sit UNIT=ALG-601/cp4_book2/u03`
