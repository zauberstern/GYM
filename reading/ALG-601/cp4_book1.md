# Competitive Programming 4: Book 1: Assignment Sheets

`ALG-601` · Steven Halim, Felix Halim, Suhendry Effendy · Fourth edition, Book 1 (Chapters 1 to 4), published by the authors through Lulu, 2020 · [course reading page](README.md) · [test forms](cp4_book1.tests.md) · [answer key](cp4_book1.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Sizing a solution, and the three structures written by hand: union-find, Fenwick tree, segment tree

`ALG-601/cp4_book1/u01` · read: Chapter 1, Sections 1.3 and 1.4; Chapter 2, Sections 2.2 to 2.4 · 6 hours

The edition's own exercises: The written exercises of Section 2.4; solutions to the non-starred ones are in Section 2.5

**Before reading, attempt these two questions.**

1. A judge allows about $10^8$ simple operations in the time limit and $n = 2 \cdot 10^5$. Which of $O(n^2)$, $O(n\sqrt{n})$ and $O(n \log^2 n)$ fit? Give the three operation counts.
2. Why is a Fenwick tree indexed from 1 and not from 0?

**Worked example.** A Fenwick tree is built over $a = [3, 1, 4, 1, 5, 9, 2, 6]$ with indices 1 to 8. Give the stored array `ft[1..8]`, and say which cells the prefix query for indices 1 to 7 reads and what it returns.

1. Cell $i$ stores the sum of the $i \,\&\, (-i)$ elements that end at index $i$.
2. Odd cells store one element: `ft[1] = 3`, `ft[3] = 4`, `ft[5] = 5`, `ft[7] = 2`.
3. `ft[2] = 3 + 1 = 4`, `ft[6] = 5 + 9 = 14`, `ft[4] = 3 + 1 + 4 + 1 = 9`, `ft[8] = 31` (the whole array).
4. The query starts at 7 and strips the lowest set bit each time: $7 \to 6 \to 4 \to 0$.
5. It adds `ft[7] + ft[6] + ft[4]` $= 2 + 14 + 9 = 25$.

Answer: `ft = [3, 4, 4, 9, 5, 14, 2, 31]`. The query reads cells 7, 6 and 4 and returns 25.

**Now you, with some steps given.** On the same tree (`ft = [3, 4, 4, 9, 5, 14, 2, 31]`), add 5 to the element at index 3. Which cells change and to what? Then compute the sum of indices 3 to 5 from two prefix queries.

1. An update starts at its index and adds the lowest set bit each time: $3 \to 4 \to 8$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why a Fenwick tree answers a prefix-sum query and performs a point update in $O(\log n)$ time.

Sit it: `make sit UNIT=ALG-601/cp4_book1/u01`

<a id="u02"></a>

## u02: Complete search, divide and conquer, and binary search on the answer

`ALG-601/cp4_book1/u02` · read: Chapter 3, Sections 3.2 and 3.3 · 6 hours

The edition's own exercises: The written exercises of Sections 3.2 and 3.3; solutions to the non-starred ones are in Section 3.6

**Before reading, attempt these two questions.**

1. An algorithm visits every subset of $n$ items and does $O(n)$ work for each. What is the largest $n$ for which $n \cdot 2^n$ stays below $10^8$?
2. What property must the yes/no test have before a binary search on the answer is valid, and what breaks if it does not hold?

**Worked example.** Split $[4, 9, 3, 7, 6, 2, 8]$ into at most 3 contiguous parts so that the largest part sum is as small as possible. Use a binary search on the answer and show every probe.

1. Test for a cap $c$: scan left to right and start a new part whenever adding the next element would exceed $c$; the cap is feasible if at most 3 parts are used. The test is monotone in $c$.
2. The answer lies between the largest element, 9, and the total, 39. Keep the invariant: `hi` is feasible, everything below `lo` is infeasible.
3. Probe 24: 2 parts, feasible, so `hi = 24`. Probe 16: 3 parts, feasible, so `hi = 16`.
4. Probe 12: 5 parts, infeasible, so `lo = 13`. Probe 14: 4 parts, so `lo = 15`. Probe 15: 4 parts, so `lo = 16`.
5. `lo = hi = 16`, reached by the split $[4, 9, 3]$, $[7, 6, 2]$, $[8]$ with sums 16, 15 and 8.

Answer: 16.

**Now you, with some steps given.** Same array $[4, 9, 3, 7, 6, 2, 8]$, now with at most 4 parts. Find the smallest possible largest part sum and give a split that reaches it.

1. The first three probes are the same as before: 24 (2 parts), 16 (3 parts), 12 (5 parts), which leaves `lo = 13`, `hi = 16`.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain when binary search on the answer applies and how you argue that it returns the optimum.

Sit it: `make sit UNIT=ALG-601/cp4_book1/u02`

<a id="u03"></a>

## u03: Greedy choices with exchange arguments, and dynamic programming

`ALG-601/cp4_book1/u03` · read: Chapter 3, Sections 3.4 and 3.5 · 7 hours

The edition's own exercises: The written exercises of Sections 3.4 and 3.5; solutions to the non-starred ones are in Section 3.6

**Before reading, attempt these two questions.**

1. With coins of value 1, 3 and 4, name an amount for which always taking the largest coin first is not optimal, and give both coin counts.
2. Give the state and the transition of the $O(n^2)$ dynamic program for the longest strictly increasing subsequence.

**Worked example.** Ten half-open intervals are given: $[2,5)$, $[1,3)$, $[4,8)$, $[6,7)$, $[3,6)$, $[7,10)$, $[9,11)$, $[5,9)$, $[10,13)$, $[8,12)$. Choose the largest set of pairwise disjoint intervals and say why the rule you use is optimal.

1. Rule: repeatedly take the interval that finishes first among those that start no earlier than the last finish taken.
2. Sorted by finish: $[1,3)$, $[2,5)$, $[3,6)$, $[6,7)$, $[4,8)$, $[5,9)$, $[7,10)$, $[9,11)$, $[8,12)$, $[10,13)$.
3. Take $[1,3)$; skip $[2,5)$; take $[3,6)$; take $[6,7)$; skip $[4,8)$ and $[5,9)$; take $[7,10)$; skip $[9,11)$ and $[8,12)$; take $[10,13)$.
4. Exchange argument: in any optimal set, the first interval can be replaced by the earliest-finishing interval without creating an overlap, and the same holds for the rest by induction, so the greedy set is as large as any other.

Answer: Five intervals: $[1,3)$, $[3,6)$, $[6,7)$, $[7,10)$, $[10,13)$.

**Now you, with some steps given.** Four items have weights 3, 4, 5, 2 and values 30, 50, 60, 15. The knapsack holds weight 9 and each item may be used once. Find the best value and the items that reach it.

1. Let $K(i, c)$ be the best value using the first $i$ items with capacity $c$; then $K(i, c) = \max(K(i-1, c),\; v_i + K(i-1, c - w_i))$ when $w_i \le c$.
2. After the first two items the row for capacities 0 to 9 is 0, 0, 0, 30, 50, 50, 50, 80, 80, 80.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how an exchange argument proves a greedy algorithm optimal, using interval scheduling by earliest finish time as the example.

Sit it: `make sit UNIT=ALG-601/cp4_book1/u03`

<a id="u04"></a>

## u04: Depth-first search, strongly connected components and minimum spanning trees

`ALG-601/cp4_book1/u04` · read: Chapter 4, Sections 4.2 and 4.3 · 6 hours

The edition's own exercises: The written exercises of Sections 4.2 and 4.3; solutions to the non-starred ones are in Section 4.7

**Before reading, attempt these two questions.**

1. What does the order in which a depth-first search finishes vertices tell you about a directed acyclic graph?
2. State the cut property for minimum spanning trees.

**Worked example.** A directed graph on vertices 0 to 7 has the edges $0 \to 1$, $1 \to 2$, $2 \to 0$, $2 \to 3$, $3 \to 4$, $4 \to 5$, $5 \to 3$, $5 \to 6$, $6 \to 7$. Find its strongly connected components with the two-pass method.

1. First pass: depth-first search from 0, visiting neighbours in increasing order. The vertices finish in the order 7, 6, 5, 4, 3, 2, 1, 0.
2. Second pass: on the graph with every edge reversed, start searches in decreasing finishing time: 0 first.
3. From 0 the reversed edges reach 2 and then 1: component $\{0, 1, 2\}$.
4. Next unvisited is 3: the reversed edges reach 5 and 4 (the edge to 2 leads to a visited vertex): component $\{3, 4, 5\}$.
5. Then 6 alone and 7 alone.

Answer: Four components: $\{0, 1, 2\}$, $\{3, 4, 5\}$, $\{6\}$, $\{7\}$.

**Now you, with some steps given.** A directed graph on vertices 0 to 7 has the edges $0 \to 1$, $1 \to 2$, $2 \to 3$, $3 \to 1$, $3 \to 4$, $4 \to 5$, $5 \to 6$, $6 \to 4$, $0 \to 7$, $7 \to 0$. Find its strongly connected components.

1. A first depth-first search from 0, visiting neighbours in increasing order, finishes the vertices in the order 6, 5, 4, 3, 2, 1, 7, 0.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why Kruskal's algorithm returns a minimum spanning tree and what it costs.

Sit it: `make sit UNIT=ALG-601/cp4_book1/u04`

<a id="u05"></a>

## u05: Shortest paths and graphs with special structure

`ALG-601/cp4_book1/u05` · read: Chapter 4, Sections 4.4 to 4.6 · 6 hours

The edition's own exercises: The written exercises of Sections 4.4 to 4.6; solutions to the non-starred ones are in Section 4.7

**Before reading, attempt these two questions.**

1. Give a three-vertex example on which Dijkstra's algorithm, in the version that never reopens a finished vertex, returns a wrong distance because of one negative edge.
2. A graph has 400 vertices and you need the distance between every pair. Is the cubic all-pairs algorithm fast enough at $10^8$ simple operations?

**Worked example.** A directed graph has the edges $S \to A$ 7, $S \to B$ 2, $B \to A$ 3, $A \to C$ 1, $B \to C$ 8, $B \to D$ 5, $C \to D$ 2, $C \to T$ 9, $D \to T$ 4. Run Dijkstra's algorithm from $S$. Give the order in which vertices are finished and their distances.

1. Start: $S = 0$. Relax its edges: $A = 7$, $B = 2$.
2. Finish $B$ (2). Relax: $A = 5$, $C = 10$, $D = 7$.
3. Finish $A$ (5). Relax: $C = 6$.
4. Finish $C$ (6). Relax: $D$ stays 7 (8 is not better), $T = 15$.
5. Finish $D$ (7). Relax: $T = 11$. Finish $T$ (11).

Answer: Order $S, B, A, C, D, T$ with distances 0, 2, 5, 6, 7, 11.

**Now you, with some steps given.** A directed graph has the edges, in this fixed order, $C \to D$ 2, $B \to C$ $-4$, $A \to B$ 6, $S \to A$ 3, $S \to B$ 10, $A \to D$ 9, $D \to T$ 1, $C \to T$ 5. Run Bellman-Ford from $S$, relaxing the edges in the listed order in every pass. Give the distances after each pass and say how many passes change something.

1. After pass 1: $A = 3$, $B = 10$, $C = \infty$, $D = 12$, $T = 13$. $C$ is still unreached because $B \to C$ is examined before $B$ gets a value.
2. After pass 2: $A = 3$, $B = 9$, $C = 6$, $D = 12$, $T = 11$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why Dijkstra's algorithm is correct when all weights are non-negative, and point to the step of the proof that a negative edge breaks.

Sit it: `make sit UNIT=ALG-601/cp4_book1/u05`
