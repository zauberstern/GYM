# Competitive Programming 4: Book 1: Test Forms

`ALG-601` · [assignment sheets](cp4_book1.md) · [answer key](cp4_book1.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Sizing a solution, and the three structures written by hand: union-find, Fenwick tree, segment tree

`ALG-601/cp4_book1/u01`

**Form A**

- **a1.** A union-find structure holds elements 0 to 7, each alone at first, with all ranks 0. `union(x, y)` computes `rx = find(x)` and `ry = find(y)`; if `rank[rx] < rank[ry]` it sets `parent[rx] = ry`, otherwise it sets `parent[ry] = rx` and, when the two ranks were equal, adds 1 to `rank[rx]`. `find` uses full path compression. Run `union(0,1)`, `union(2,3)`, `union(1,3)`, `union(4,5)`, `union(6,7)`, `union(5,7)`, `union(3,7)`, `find(7)`. Give the parent array after `union(3,7)`, the parent array after `find(7)`, and the rank of the final root.
- **a2.** An array of $n = 2 \cdot 10^5$ integers receives $q = 2 \cdot 10^5$ operations of two kinds: add $v$ to every element in positions $l$ to $r$, and report the current value at position $i$. Choose the simplest structure that fits in one second, say how each operation maps onto it, and give the bound per operation.

**Form B**

- **b1.** A union-find structure holds elements 0 to 7, each alone at first, with all ranks 0. `union(x, y)` computes `rx = find(x)` and `ry = find(y)`; if `rank[rx] < rank[ry]` it sets `parent[rx] = ry`, otherwise it sets `parent[ry] = rx` and, when the two ranks were equal, adds 1 to `rank[rx]`. `find` uses full path compression. Run `union(1,2)`, `union(3,4)`, `union(5,6)`, `union(2,4)`, `union(6,7)`, `union(4,7)`, `find(6)`. Give the parent array after `union(4,7)`, the parent array after `find(6)`, the number of sets, and the rank of the root of the large set.
- **b2.** An array of $n = 2 \cdot 10^5$ non-negative integers receives $q = 2 \cdot 10^5$ operations of two kinds: add $v \ge 0$ to the element at position $i$, and report the smallest position $p$ whose prefix sum is at least $k$. Choose a structure that fits in one second, say how the second operation is carried out, and give the bound per operation.

**Explain (both forms).** Explain why a Fenwick tree answers a prefix-sum query and performs a point update in $O(\log n)$ time.

## u02: Complete search, divide and conquer, and binary search on the answer

`ALG-601/cp4_book1/u02`

**Form A**

- **a1.** Five ropes have lengths 47, 85, 62, 110 and 39. You must cut at least 9 pieces of one common integer length $L$, and leftovers are thrown away. Find the largest possible $L$, state the monotone test you search on, and show that $L + 1$ fails.
- **a2.** For $a = [2, 3, 5, 5, 5, 8, 13, 21, 34]$ (indices 0 to 8) a search for the first index with $a[i] \ge 5$ starts with `lo = 0`, `hi = 9` and repeats: `mid = (lo + hi) // 2`; if `a[mid] < 5` then `lo = mid + 1`, otherwise `hi = mid`. List the pairs (`lo`, `hi`) after each step and state the loop invariant.

**Form B**

- **b1.** Seven stalls stand at positions 1, 4, 9, 15, 22, 30 and 31 on a line. Place 4 items in distinct stalls so that the smallest distance between two items is as large as possible. Give that distance, state the monotone test you search on, and show that the next larger distance fails.
- **b2.** For $a = [1, 4, 4, 6, 6, 6, 9, 12, 15, 20]$ (indices 0 to 9) a search for the first index with $a[i] > 6$ starts with `lo = 0`, `hi = 10` and repeats: `mid = (lo + hi) // 2`; if `a[mid] <= 6` then `lo = mid + 1`, otherwise `hi = mid`. List the pairs (`lo`, `hi`) after each step and state the loop invariant.

**Explain (both forms).** Explain when binary search on the answer applies and how you argue that it returns the optimum.

## u03: Greedy choices with exchange arguments, and dynamic programming

`ALG-601/cp4_book1/u03`

**Form A**

- **a1.** Run the $O(n \log n)$ method for the longest strictly increasing subsequence on $[7, 3, 8, 4, 6, 10, 5, 9, 12, 11]$: keep an array whose entry $k$ is the smallest possible last value of an increasing subsequence of length $k + 1$, and for each new value replace the first entry that is greater than or equal to it, or append. Give the final array and the answer.
- **a2.** Five jobs with processing times 6, 2, 9, 4 and 3 run one after another on one machine, starting at time 0. Find the order that minimises the sum of the five completion times, give that sum, and prove the rule with an exchange argument.

**Form B**

- **b1.** Run the $O(n \log n)$ method for the longest non-decreasing subsequence (equal neighbours allowed) on $[5, 2, 5, 3, 3, 7, 4, 4, 8, 6]$: keep an array whose entry $k$ is the smallest possible last value of such a subsequence of length $k + 1$, and for each new value replace the first entry that is strictly greater than it, or append. Give the final array and the answer, and say what the answer would be if the subsequence had to be strictly increasing.
- **b2.** Five jobs run one after another on one machine from time 0. Their (length, deadline) pairs are (3, 4), (2, 9), (4, 6), (1, 12) and (5, 13). The lateness of a job is its completion time minus its deadline. Find an order that minimises the largest lateness, give that value, and prove the rule with an exchange argument.

**Explain (both forms).** Explain how an exchange argument proves a greedy algorithm optimal, using interval scheduling by earliest finish time as the example.

## u04: Depth-first search, strongly connected components and minimum spanning trees

`ALG-601/cp4_book1/u04`

**Form A**

- **a1.** An undirected graph on vertices A to G has the weighted edges AB 7, AD 1, BD 4, BC 3, BE 9, CE 8, DE 2, DF 11, EF 6, EG 5, FG 10, CG 12. Run Kruskal's algorithm. List the accepted edges in order, name the first rejected edge with the reason, and give the total weight.
- **a2.** Prove: if all edge weights of a connected graph are distinct, its minimum spanning tree is unique.

**Form B**

- **b1.** An undirected graph on vertices A to G has the weighted edges AB 6, AC 3, BC 1, BD 8, CD 5, CE 9, DE 2, DF 4, EF 7, AG 11, FG 10, EG 12. Run Kruskal's algorithm. List the accepted edges in order, name the first rejected edge with the reason, and give the total weight.
- **b2.** Prove: in a connected graph with distinct edge weights, the heaviest edge of any cycle belongs to no minimum spanning tree.

**Explain (both forms).** Explain why Kruskal's algorithm returns a minimum spanning tree and what it costs.

## u05: Shortest paths and graphs with special structure

`ALG-601/cp4_book1/u05`

**Form A**

- **a1.** An undirected graph has the edges SA 4, SB 9, AB 3, AC 10, BC 2, BD 8, CD 5, CE 12, DE 1, SE 20. Run Dijkstra's algorithm from S. Give the order in which vertices are finished, their distances, and the edge by which each vertex is reached in the shortest-path tree.
- **a2.** A directed acyclic graph has the edges $S \to A$ 3, $S \to B$ 2, $A \to B$ 4, $A \to C$ 6, $B \to C$ 1, $B \to D$ 7, $C \to D$ 2, $C \to T$ 8, $D \to T$ 5. Count the distinct paths from $S$ to $T$ and find the weight of the heaviest one. Name the order in which you process the vertices.

**Form B**

- **b1.** An undirected graph has the edges SA 6, SB 1, AB 3, AC 7, BD 11, AD 5, CD 2, CE 4, DE 8, BC 12. Run Dijkstra's algorithm from S. Give the order in which vertices are finished, their distances, and the edge by which each vertex is reached in the shortest-path tree.
- **b2.** A directed acyclic graph has the edges $S \to A$ 5, $S \to B$ 3, $S \to C$ 1, $A \to C$ 2, $B \to C$ 6, $A \to D$ 9, $C \to D$ 4, $C \to E$ 3, $D \to E$ 2, $D \to T$ 1, $E \to T$ 7. Count the distinct paths from $S$ to $T$ and find the weight of the heaviest one. Name the order in which you process the vertices.

**Explain (both forms).** Explain why Dijkstra's algorithm is correct when all weights are non-negative, and point to the step of the proof that a negative edge breaks.
