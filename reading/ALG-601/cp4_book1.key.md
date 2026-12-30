# Competitive Programming 4: Book 1: Answer Key

`ALG-601` · [assignment sheets](cp4_book1.md) · [test forms](cp4_book1.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Sizing a solution, and the three structures written by hand: union-find, Fenwick tree, segment tree

**Opening questions**

1. $n^2 = 4 \cdot 10^{10}$ does not fit. $n\sqrt{n} \approx 8.9 \cdot 10^7$ fits, but only just. $n \log_2^2 n \approx 6.2 \cdot 10^7$ fits.
2. The loops move by the lowest set bit, `i & -i`. For index 0 that value is 0, so an update starting at 0 would never advance and the loop would not end.

**The steps left to you**

1. Add 5 to each of the three cells on that path.
2. Compute the prefix query for 5 (cells 5 and 4) and for 2 (cell 2), then subtract.

Answer: Cells 3, 4 and 8 become 9, 14 and 36. Prefix(5) $= 5 + 14 = 19$, prefix(2) $= 4$, so the range sum is 15.

**Form A**

- **a1.** After `union(3,7)`: `[0, 0, 0, 0, 0, 4, 4, 4]` (the call compresses 3 to 0 and 7 to 4, then hangs 4 under 0). After `find(7)`: `[0, 0, 0, 0, 0, 4, 4, 0]`. The root 0 has rank 3. One set remains.
- **a2.** A Fenwick tree over the difference array. A range add is two point updates: $+v$ at $l$ and $-v$ at $r + 1$. The value at $i$ is the prefix sum up to $i$ plus the initial value. Both cost $O(\log n)$, about 18 steps, so the total is near $7 \cdot 10^6$ steps. A lazy segment tree also works but is more code than the task needs.

**Form B**

- **b1.** After `union(4,7)`: `[0, 1, 1, 1, 1, 1, 5, 5]` (the call compresses 4 to 1 and 7 to 5, then hangs 5 under 1). After `find(6)`: `[0, 1, 1, 1, 1, 1, 1, 5]`. Two sets remain: element 0 alone and the other seven. The root 1 has rank 2.
- **b2.** A Fenwick tree. Because all values are non-negative the prefix sums are non-decreasing, so the position can be found by descending the tree: walk the powers of two from the largest down, and step forward by $2^j$ whenever the cell at the new position keeps the running sum below $k$; the answer is the final position plus 1. Both operations cost $O(\log n)$. A binary search that calls the prefix query costs $O(\log^2 n)$, which also fits.

**Explanation: one point for each**

- Cell $i$ covers the block of length $i \,\&\, (-i)$ that ends at $i$.
- A query strips the lowest set bit each step, so the blocks it reads are disjoint and together cover exactly positions 1 to $i$.
- An index has at most $\lfloor \log_2 n \rfloor + 1$ set bits, so a query reads that many cells at most.
- An update adds the lowest set bit each step, which visits exactly the cells whose block contains the index.
- Each such step at least doubles the lowest set bit, so an update also touches $O(\log n)$ cells.

## u02: Complete search, divide and conquer, and binary search on the answer

**Opening questions**

1. $n = 22$: $22 \cdot 2^{22} \approx 9.2 \cdot 10^7$, while $23 \cdot 2^{23} \approx 1.9 \cdot 10^8$.
2. It must be monotone: once it is true for a value it is true for every larger value (or every smaller one). Without that, halving the range can discard the true boundary.

**The steps left to you**

1. Probe 14 and count the parts; it now passes because 4 parts are allowed.
2. Probe 13, then read off the split the greedy test produced.

Answer: 13, with the split $[4, 9]$, $[3, 7]$, $[6, 2]$, $[8]$ (sums 13, 10, 8, 8).

**Form A**

- **a1.** Test: the number of pieces $\sum \lfloor \ell_i / L \rfloor$ is at least 9; it can only fall as $L$ grows. $L = 31$ gives $1 + 2 + 2 + 3 + 1 = 9$ pieces. $L = 32$ gives $1 + 2 + 1 + 3 + 1 = 8$. The answer is 31.
- **a2.** (0, 4), then (0, 2), then (2, 2); the result is index 2. Invariant: every index below `lo` holds a value less than 5, and every index from `hi` upward holds a value of at least 5 (index 9 counts as plus infinity).

**Form B**

- **b1.** Test: placing greedily from the left, always taking the first stall at least $d$ beyond the last one used, fits at least 4 items; it can only get harder as $d$ grows. $d = 8$ works with stalls 1, 9, 22, 30. $d = 9$ fits only 3 items (1, 15, 30). The answer is 8.
- **b2.** (6, 10), then (6, 8), then (6, 7), then (6, 6); the result is index 6. Invariant: every index below `lo` holds a value of at most 6, and every index from `hi` upward holds a value greater than 6 (index 10 counts as plus infinity).

**Explanation: one point for each**

- The optimisation problem is turned into a decision problem: is a value $x$ achievable?
- The decision must be monotone in $x$, so the answers form a block of no followed by a block of yes (or the reverse).
- The loop keeps an invariant: one end is known feasible, the other side is known infeasible.
- Each probe halves the range, so the cost is the cost of one test times $\log$ of the range.
- The test itself needs its own proof, usually a greedy argument that it finds a witness whenever one exists.

## u03: Greedy choices with exchange arguments, and dynamic programming

**Opening questions**

1. Amount 6: largest-first uses $4 + 1 + 1$, three coins; the optimum is $3 + 3$, two coins.
2. State: $L(i)$ is the length of the longest increasing subsequence that ends at index $i$. Transition: $L(i) = 1 + \max \{ L(j) : j < i, a_j < a_i \}$, or 1 if there is no such $j$. The answer is the largest $L(i)$.

**The steps left to you**

1. Fill the row for the third item (weight 5, value 60).
2. Fill the row for the fourth item (weight 2, value 15) and read the last cell.
3. Trace back which items were taken.

Answer: 110, from the items of weight 4 and 5. The third row is 0, 0, 0, 30, 50, 60, 60, 80, 90, 110 and the fourth item does not improve the last cell.

**Form A**

- **a1.** Final array `[3, 4, 5, 9, 11]`; the length is 5 (for example 3, 4, 6, 9, 12). The array is not itself a subsequence of the input: 5 comes after 6 in the input.
- **a2.** Shortest first: 2, 3, 4, 6, 9 with completion times 2, 5, 9, 15, 24 and sum 55. Proof: take any order with two adjacent jobs where the longer one, of length $p$, runs just before the shorter one, of length $q < p$. Swapping them leaves every other completion time unchanged, leaves the later completion of the pair unchanged, and lowers the earlier one by $p - q$. So an order with such a pair is not optimal, and an order without one is sorted.

**Form B**

- **b1.** Final array `[2, 3, 3, 4, 4, 6]`; the length is 6 (2, 3, 3, 4, 4, then 8 or 6). With strict increase the answer is 4 (for example 2, 3, 4, 8).
- **b2.** Earliest deadline first: (3, 4), (4, 6), (2, 9), (1, 12), (5, 13) with completion times 3, 7, 9, 10, 15 and lateness $-1, 1, 0, -2, 2$. The largest lateness is 2. Proof: take adjacent jobs $i$ then $j$ with $d_i > d_j$, and let $C$ be the time at which $j$ finishes. After the swap $j$ finishes earlier, and $i$ finishes at $C$ with lateness $C - d_i < C - d_j$, which was the lateness of $j$ before. No other job moves, so the largest lateness does not grow; removing all such pairs gives the deadline order.

**Explanation: one point for each**

- Start from an arbitrary optimal solution and compare it with the greedy one at the first place where they differ.
- Show that the optimal solution's choice there can be swapped for the greedy choice and the result is still feasible.
- Show that the swap does not make the solution worse (here: the count stays the same).
- For intervals: the greedy interval finishes no later than the one it replaces, so it cannot collide with what follows.
- Repeat, or use induction, until the optimal solution has become the greedy one; so greedy is optimal.

## u04: Depth-first search, strongly connected components and minimum spanning trees

**Opening questions**

1. Reversed, it is a topological order: for every edge from $u$ to $v$, $v$ finishes before $u$.
2. For any split of the vertices into two non-empty sides, a lightest edge that crosses the split belongs to some minimum spanning tree (to every one, if that edge is strictly lightest).

**The steps left to you**

1. Reverse every edge.
2. Start searches in decreasing finishing time (0, then the first unvisited vertex in the order 7, 1, 2, 3, 4, 5, 6) and record what each search reaches.

Answer: Three components: $\{0, 7\}$, $\{1, 2, 3\}$, $\{4, 5, 6\}$.

**Form A**

- **a1.** Accepted: AD 1, DE 2, BC 3, BD 4, EG 5, EF 6. Total 21. The first rejected edge is AB 7, because A and B are already joined through D.
- **a2.** Suppose there are two different minimum spanning trees $T_1$ and $T_2$. Let $e$ be the lightest edge that lies in exactly one of them, say in $T_1$. Adding $e$ to $T_2$ closes a cycle, and that cycle has an edge $f$ not in $T_1$, because $T_1$ has no cycle. Then $f$ lies in exactly one tree too, so $w(f) > w(e)$ by the choice of $e$ and distinctness. Replacing $f$ by $e$ in $T_2$ gives a lighter spanning tree, a contradiction.

**Form B**

- **b1.** Accepted: BC 1, DE 2, AC 3, DF 4, CD 5, FG 10. Total 25. The first rejected edge is AB 6, because A and B are already joined through C.
- **b2.** Let $e$ be the heaviest edge of a cycle $C$ and suppose a minimum spanning tree $T$ contains it. Removing $e$ splits $T$ into two parts. The rest of $C$ is a path between the endpoints of $e$, so some edge $f$ of $C$ other than $e$ joins the two parts. $w(f) < w(e)$, so $T$ with $e$ replaced by $f$ is a lighter spanning tree, a contradiction.

**Explanation: one point for each**

- Edges are considered in non-decreasing weight; an edge is kept exactly when its endpoints lie in different components.
- When an edge is kept, take the cut between the component of one endpoint and the rest: no lighter edge crosses it, or it would have been kept earlier and merged them.
- By the cut property that edge is safe, so the kept edges always extend to a minimum spanning tree.
- A rejected edge would close a cycle, so nothing needed is thrown away, and the result is connected and has $V - 1$ edges.
- Sorting costs $O(E \log E)$; the union-find tests cost almost constant time each, so sorting dominates.

## u05: Shortest paths and graphs with special structure

**Opening questions**

1. Edges $s \to a$ with weight 2, $s \to b$ with weight 3, $b \to a$ with weight $-2$. The vertex $a$ is finished at distance 2, but the true distance is $3 - 2 = 1$.
2. Yes: $400^3 = 6.4 \cdot 10^7$.

**The steps left to you**

1. Run pass 3 and pass 4 in the same edge order.
2. Run one more pass and check that nothing changes, which also shows there is no negative cycle.

Answer: Pass 3: $B = 9$, $C = 5$, $D = 8$, $T = 9$. Pass 4: $D = 7$, $T = 8$. Pass 5 changes nothing. Four passes change something; the final distances are $A = 3$, $B = 9$, $C = 5$, $D = 7$, $T = 8$.

**Form A**

- **a1.** Order S, A, B, C, D, E with distances 0, 4, 7, 9, 14, 15. Tree edges: SA, AB, BC, CD, DE.
- **a2.** Process in topological order $S, A, B, C, D, T$. Path counts: $A$ 1, $B$ 2, $C$ 3, $D$ 5, $T$ 8. Heaviest path weights: $A$ 3, $B$ 7, $C$ 9, $D$ 14, $T$ 19. So 8 paths, and the heaviest weighs 19 ($S, A, B, D, T$).

**Form B**

- **b1.** Order S, B, A, D, C, E with distances 0, 1, 4, 9, 11, 15. Tree edges: SB, BA, AD, AC, CE.
- **b2.** Process in topological order $S, A, B, C, D, E, T$. Path counts: $A$ 1, $B$ 1, $C$ 3, $D$ 4, $E$ 7, $T$ 11. Heaviest path weights: $A$ 5, $B$ 3, $C$ 9, $D$ 14, $E$ 16, $T$ 23. So 11 paths, and the heaviest weighs 23 ($S, A, D, E, T$).

**Explanation: one point for each**

- Claim: when a vertex is taken from the queue, its tentative distance is its true distance.
- Suppose not, and look at a true shortest path to it: let $y$ be the first vertex on that path that is not yet finished.
- The predecessor of $y$ is finished and correct, so $y$ already carries its true distance after that relaxation.
- Because the rest of the path has non-negative weight, the true distance of $y$ is no larger than that of the vertex taken, so $y$ would have been taken first or the tentative value is already optimal.
- With a negative edge the rest of the path can lower the total, so that comparison fails and a finished vertex may still improve.
