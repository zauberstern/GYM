# Introduction to the Theory of Computation: Answer Key

`THY-801` · [assignment sheets](sipser.md) · [test forms](sipser.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Finite automata, regular expressions and the pumping lemma

**Opening questions**

1. No. Every NFA with $n$ states has an equivalent DFA with at most $2^n$ states (subset construction). Nondeterminism can make the machine exponentially smaller, not more powerful.
2. It can prove that a language is not regular, by exhibiting a long string that cannot be pumped. It can never prove that a language is regular, because some nonregular languages satisfy the pumping property.

**The steps left to you**

1. Apply the rule to each of the six bits in turn and write down the state after each bit.
2. Compare the final state with the accept state and check against the value of the string.

Answer: States visited after each bit: $r_1, r_3, r_1, r_3, r_2, r_0$. The string is accepted; its value is 55, which is divisible by 5.

**Form A**

- **a1.** Four states. $q_0$ (no progress): $a \to q_1$, $b \to q_0$. $q_1$ (seen $a$): $a \to q_1$, $b \to q_2$. $q_2$ (seen $ab$): $a \to q_3$, $b \to q_0$. $q_3$ (accept): loops on both letters. Run on $abbaba$: $q_1, q_2, q_0, q_1, q_2, q_3$, accepted. Minimal because the empty string, $a$, $ab$ and $aba$ are pairwise distinguishable (by the suffixes $ba$, $a$ and the empty suffix).
- **a2.** (1) Assume $L$ is regular with pumping length $p$. (2) Choose $s = a^{p+1} b^p \in L$, $|s| \ge p$. (3) For any split $s = xyz$ with $|xy| \le p$ and $|y| \ge 1$, $y = a^k$ with $k \ge 1$. (4) Pump down: $xz = a^{p+1-k} b^p$ has $p+1-k \le p$ letters $a$, so $xz \notin L$. (5) Contradiction, so $L$ is not regular. Pumping up does not work here; a marker checks that $i = 0$ is used.

**Form B**

- **b1.** Four states. $q_0$: $a \to q_1$, $b \to q_0$. $q_1$ (seen $a$): $a \to q_1$, $b \to q_2$. $q_2$ (seen $ab$): $a \to q_1$, $b \to q_3$. $q_3$ (accept): loops on both letters. Run on $ababab$: $q_1, q_2, q_1, q_2, q_1, q_2$, rejected. Minimal because the empty string, $a$, $ab$ and $abb$ are pairwise distinguishable (by the suffixes $bb$, $b$ and the empty suffix).
- **b2.** (1) Assume $L$ is regular with pumping length $p$. (2) Choose $s = a^p b^{p+1} \in L$. (3) For any split $s = xyz$ with $|xy| \le p$ and $|y| \ge 1$, $y = a^k$ with $k \ge 1$. (4) Pump up: $xy^2z = a^{p+k} b^{p+1}$ has $p+k \ge p+1$ letters $a$, so it is not in $L$. (5) Contradiction, so $L$ is not regular. Pumping down does not work here; a marker checks that $i \ge 2$ is used.

**Explanation: one point for each**

- Each DFA state is a set of NFA states: the set of all states the NFA could be in after the input read so far.
- The start state is the set reachable from the NFA start state by empty moves alone.
- The transition on a letter takes the union of the NFA moves from every state in the set, then closes under empty moves.
- A set is accepting exactly when it contains an accepting NFA state, so the DFA accepts iff some NFA computation accepts.
- An NFA with $n$ states gives at most $2^n$ DFA states, and for some languages this blow-up cannot be avoided.

## u02: Context-free grammars, pushdown automata and the pumping lemma for context-free languages

**Opening questions**

1. An unbounded stack, so it can match one count against another, as in $a^n b^n$. Access is last-in first-out only, so it cannot compare three counts, as in $a^n b^n c^n$.
2. Closed under union, concatenation and star. Not closed under intersection or complement. The intersection of a context-free language with a regular language is context-free.

**The steps left to you**

1. Write one rule that adds an $a$ with one $b$, one that adds an $a$ with two, and a rule that stops.
2. Derive $aabbb$ by using each of the two growing rules once.

Answer: $S \to aSb \mid aSbb \mid \varepsilon$. Derivation: $S \Rightarrow aSb \Rightarrow aaSbbb \Rightarrow aabbb$.

**Form A**

- **a1.** $S \to aSc \mid T$, $T \to bTc \mid \varepsilon$. Derivation: $S \Rightarrow aSc \Rightarrow aaScc \Rightarrow aaTcc \Rightarrow aabTccc \Rightarrow aabccc$.
- **a2.** (1) Assume pumping length $p$ and take $s = a^p b^p c^p$. (2) In any split $s = uvxyz$ with $|vxy| \le p$ and $|vy| \ge 1$, the part $vxy$ cannot contain both an $a$ and a $c$. (3) Case $vxy$ has no $c$: pump up to $uv^2xy^2z$. Either the letters fall out of order, or the counts of $a$ and $b$ differ, or both grew to more than $p$ while there are still $p$ letters $c$; in each case the string is not in $L$. (4) Case $vxy$ has no $a$: if $v$ or $y$ contains a $b$, pumping changes the number of $b$ but not of $a$; otherwise $v$ and $y$ are all $c$ and pumping down leaves fewer than $p$ letters $c$. (5) Every case leaves $L$, a contradiction.

**Form B**

- **b1.** $S \to XY$, $X \to aXb \mid \varepsilon$, $Y \to bYc \mid \varepsilon$. Derivation: $S \Rightarrow XY \Rightarrow aXbY \Rightarrow abY \Rightarrow abbYc \Rightarrow abbbYcc \Rightarrow abbbcc$.
- **b2.** (1) Assume pumping length $p$ and take $s = a^p b^p c^p$. (2) In any split $s = uvxyz$ with $|vxy| \le p$ and $|vy| \ge 1$, the part $vxy$ cannot contain both an $a$ and a $c$. (3) Case $vxy$ has no $a$: pump down to $uxz$. Either the counts of $b$ and $c$ differ, or both dropped below $p$ while there are still $p$ letters $a$; in each case the string is not in $L$. (4) Case $vxy$ has no $c$: if $v$ or $y$ contains a $b$, pumping changes the number of $b$ but not of $c$; otherwise $v$ and $y$ are all $a$ and pumping up gives more than $p$ letters $a$. (5) Every case leaves $L$, a contradiction.

**Explanation: one point for each**

- A long enough string has a parse tree so tall that some root-to-leaf path is longer than the number of variables.
- By the pigeonhole principle a variable $R$ repeats on that path.
- The subtree under the upper $R$ can be replaced by the subtree under the lower $R$ (pump down) or the other way round repeatedly (pump up), which gives the pieces $v$ and $y$.
- Choosing the repetition among the lowest variables on the path bounds the height of the upper subtree, which gives $|vxy| \le p$.
- Taking a smallest parse tree for the string guarantees that $v$ and $y$ are not both empty.

## u03: Turing machines, decidable languages and diagonalization

**Opening questions**

1. A recogniser accepts every string in the language but may loop forever on strings outside it. A decider halts on every input, accepting the members and rejecting the rest.
2. Simulating a DFA on $w$ always ends after $|w|$ steps. Simulating a Turing machine may never end, and the diagonal argument shows that no other method can decide acceptance either.

**The steps left to you**

1. Justify the fact in one line each way with the pumping lemma.
2. Turn the fact into a procedure that halts.

Answer: Decidable. A string of length at least $n$ can be pumped up, giving infinitely many members; conversely an infinite language has a member of length at least $n$, and pumping down a shortest such member puts its length below $2n$. Procedure: simulate $A$ on every string of length $n$ to $2n-1$ and accept iff one is accepted.

**Form A**

- **a1.** Decidable. There are only $2^5 = 32$ candidate strings. For each, run the decider for the acceptance problem of context-free grammars (convert $G$ to Chomsky normal form and try all derivations of $2 \cdot 5 - 1 = 9$ steps, or use the dynamic programming parser). Accept iff some string is generated. Each call halts, so the whole procedure halts.
- **a2.** (1) Suppose a machine $R$ recognises $D$. (2) Ask whether $R$ accepts $\langle R \rangle$. (3) If it does, then $\langle R \rangle \in L(R) = D$, so by the definition of $D$ the machine $R$ does not accept $\langle R \rangle$. (4) If it does not, then $\langle R \rangle \in D = L(R)$, so $R$ accepts $\langle R \rangle$. (5) Both cases contradict themselves, so no such $R$ exists.

**Form B**

- **b1.** Decidable. First decide whether $L(A)$ is infinite (does $A$ with $n$ states accept a string of length $n$ to $2n-1$); if so, reject. Otherwise every accepted string is shorter than $n$, so simulate $A$ on all strings of length less than $n$, count the accepted ones and accept iff the count equals $k$. All steps are finite.
- **b2.** (1) $A_{TM}$ is recognisable: the universal machine simulates $M$ on $w$ and accepts if $M$ does. (2) Suppose the complement were recognisable too, by a machine $R'$. (3) Run the two recognisers in parallel on $\langle M, w \rangle$, one step each in turn. (4) Every input is in exactly one of the two languages, so one of them accepts after finitely many steps; answer accordingly. (5) That would be a decider for $A_{TM}$, contradicting its undecidability.

**Explanation: one point for each**

- Assume a decider $H$ that accepts $\langle M, w \rangle$ if $M$ accepts $w$ and rejects otherwise.
- Build $D$: on input $\langle M \rangle$, run $H$ on $\langle M, \langle M \rangle \rangle$ and output the opposite answer.
- $D$ is a decider because $H$ is.
- Run $D$ on its own description: $D$ accepts $\langle D \rangle$ exactly when $D$ does not accept $\langle D \rangle$.
- The contradiction shows $H$ cannot exist; this is diagonalization over the table of machines against descriptions.

## u04: Reducibility and undecidable problems

**Opening questions**

1. If $B$ is decidable then $A$ is decidable. If $A$ is undecidable then $B$ is undecidable. The same holds with recognisable in place of decidable.
2. Every nontrivial property of the language recognised by a machine (one that holds for some recognisable languages and fails for others, and depends only on the language) is undecidable.

**The steps left to you**

1. State the reduction and its direction, and check both directions of correctness.
2. Give a recogniser for $TWO$ that cannot get stuck on one looping simulation.

Answer: Recognisable but undecidable. $A_{TM} \le_m TWO$ through $M'$: $\Sigma^*$ has at least two strings and the empty language has none. Recogniser: for $t = 1, 2, \dots$ run $M$ for $t$ steps on each of the first $t$ strings and accept once two different strings have been accepted.

**Form A**

- **a1.** Decidable. In 100 steps the head can read only the first 100 tape cells, so the behaviour on a long input is the same as on its prefix of length 100. Simulate $M$ for 100 steps on every string of length at most 100 (finitely many) and accept iff all of them halt. Rice's theorem does not apply: the property is about the machine's running time, not about its language.
- **a2.** Direction: $A_{TM} \le_m ALL$. Construction: from $\langle M, w \rangle$ build $M'$ that on input $x$ ignores $x$, runs $M$ on $w$ and accepts if $M$ accepts. If $M$ accepts $w$, then $L(M') = \Sigma^*$, so $\langle M' \rangle \in ALL$. If $M$ does not accept $w$, then $L(M')$ is empty, so $\langle M' \rangle \notin ALL$. The map is computable, and $A_{TM}$ is undecidable, so $ALL$ is undecidable.

**Form B**

- **b1.** Decidable. While the head stays inside the first $n + 3$ cells, with $n = |w|$, there are at most $|Q| \cdot (n+3) \cdot |\Gamma|^{n+3}$ configurations. Simulate $M$ on $w$: reject if the head leaves the region; accept if $M$ halts inside it; accept if the number of steps exceeds the bound, because then a configuration has repeated and $M$ loops inside the region forever. Rice's theorem does not apply: the property is not a property of $L(M)$.
- **b2.** Direction: $A_{TM} \le_m ONE$. Construction: from $\langle M, w \rangle$ build $M'$ that on input $x$ rejects if $x \ne 0$, and otherwise runs $M$ on $w$ and accepts if $M$ accepts. If $M$ accepts $w$, then $L(M') = \{0\}$, exactly one string. If $M$ does not accept $w$, then $L(M')$ is empty. The map is computable, and $A_{TM}$ is undecidable, so $ONE$ is undecidable.

**Explanation: one point for each**

- $A \le_m B$ means there is a computable function $f$ with $x \in A$ iff $f(x) \in B$ for every $x$.
- The function must halt on every input and it only transforms the instance; it does not solve it.
- A decider for $B$ composed with $f$ would decide $A$, so $A$ is no harder than $B$.
- To prove $B$ undecidable you reduce a known undecidable problem to $B$, never $B$ to the known problem.
- Both directions of the iff must be checked: members map to members and non-members map to non-members.

## u05: Time complexity, NP and NP-completeness

**Opening questions**

1. A language is in NP if there is a polynomial-time verifier $V$ such that $x$ is in the language exactly when some certificate $c$ of length polynomial in $|x|$ makes $V$ accept $\langle x, c \rangle$.
2. From a known NP-complete problem $A$ to $B$, that is $A \le_p B$. Reducing $B$ to $A$ only shows that $B$ is no harder than $A$.

**The steps left to you**

1. Count nodes and edges for $m$ variables and $l$ clauses.
2. State $k$ and say which nodes a satisfying assignment puts into the cover.

Answer: Nodes $2m + 3l = 15$, edges $m + 3l + 3l = 21$, $k = m + 2l = 9$. The cover takes the true literal of each variable gadget and, in each triangle, the two nodes other than one chosen true literal.

**Form A**

- **a1.** 12 nodes and $k = 4$. Pairs in different clauses: $6 \cdot 9 = 54$. Each of the 6 pairs of clauses differs in the sign of exactly two variables, so there are 12 contradictory pairs and $54 - 12 = 42$ edges. A satisfying assignment is $x = y = z = 0$; a clique is $\lnot z$ (clause 1), $\lnot x$ (clause 2), $\lnot y$ (clause 3), $\lnot x$ (clause 4). Other correct cliques exist; a marker checks that the four literals are pairwise consistent and one comes from each clause.
- **a2.** (1) In NP: the certificate is the two vertex sets; check sizes, all edges present in the first and none in the second. (2) Hardness by $CLIQUE \le_p CI$. (3) Map $\langle G, k \rangle$ with $k \ge 2$ to $\langle G', k \rangle$ where $G'$ is $G$ plus $k$ new isolated vertices (instances with $k \le 1$ are solved directly and mapped to a fixed yes or no instance). (4) $G'$ always has an independent set of size $k$, the new vertices. (5) A clique of size $k \ge 2$ cannot use an isolated vertex, so $G'$ has a $k$-clique iff $G$ has one. The map takes polynomial time.

**Form B**

- **b1.** 9 nodes and $k = 3$. Pairs in different clauses: 27. Contradictory pairs: clauses 1 and 2 give 2 (on $w$, $y$), clauses 1 and 3 give 1 (on $x$), clauses 2 and 3 give 2 (on $w$, $z$): 5 in total, so $27 - 5 = 22$ edges. A satisfying assignment is $w = 1, y = 1$ with $x, z$ arbitrary; a clique is $w$ (clause 1), $y$ (clause 2), $w$ (clause 3). Other correct cliques exist; a marker checks that the three literals are pairwise consistent and one comes from each clause.
- **b2.** (1) In NP: the certificate is the two vertex sets; check sizes, that every edge has an endpoint in the first and that no edge lies inside the second. (2) Hardness by $VERTEX\,COVER \le_p VI$. (3) Map $\langle G, k \rangle$ to $\langle G', k \rangle$ where $G'$ is $G$ plus $k$ new isolated vertices. (4) $G'$ always has an independent set of size $k$, the new vertices. (5) Isolated vertices touch no edge, so a set covers all edges of $G'$ iff its part inside $G$ covers all edges of $G$; hence $G'$ has a cover of size at most $k$ iff $G$ has one. The map takes polynomial time.

**Explanation: one point for each**

- An accepting computation on an input of length $n$ is written as a tableau of $n^k$ rows by $n^k$ cells, one configuration per row.
- There is a Boolean variable for each cell and each possible symbol, saying that the cell holds that symbol.
- One part of the formula says every cell holds exactly one symbol, one says the first row is the start configuration on the input, and one says some cell holds the accept state.
- The move part says every window of 2 by 3 cells is one that the transition function allows, which forces each row to follow legally from the one above.
- The formula has polynomial size, is built in polynomial time, and is satisfiable iff the machine has an accepting computation on the input.

## u06: Space complexity: Savitch, PSPACE-completeness, L and NL

**Opening questions**

1. Space can be reused: try the assignments one after another, keeping only the current assignment, and erase the work between tries. Time cannot be reused, and there are $2^n$ assignments.
2. For $f(n) \ge \log n$, every language decided nondeterministically in space $f(n)$ is decided deterministically in space $f(n)^2$. Consequences: NPSPACE equals PSPACE, and NL is contained in deterministic space $\log^2 n$.

**The steps left to you**

1. Find the reply $y$ for $x = 0$ and for $x = 1$ and check both values of $z$.
2. Count the recursion depth and the size of one frame.

Answer: True. For $x = 0$ choose $y = 1$ (the second clause holds through $\lnot x$); for $x = 1$ choose $y = 0$ (the second clause holds through $\lnot y$). The recursion has depth $m$ and stores one bit per level plus the formula, so it uses linear space.

**Form A**

- **a1.** True. Choose $x = 0$; then the second clause holds and the rest is $(\lnot y \lor z) \land (y \lor z)$, which $z = 1$ satisfies for both values of $y$. (The choice $x = 1$ fails: for $y = 0$ the second clause forces $z = 0$ and the third clause forces $z = 1$.)
- **a2.** Guess a start node $v$. Then repeatedly guess an edge out of the current node and follow it, counting steps; accept if the walk returns to $v$ after at least one step, reject when the counter exceeds the number of nodes $n$. The machine stores $v$, the current node and the counter, each of $O(\log n)$ bits, so it runs in nondeterministic logarithmic space. An accepting branch exists iff some cycle exists.

**Form B**

- **b1.** False. Take $x = 0$. If $y = 1$, the third clause fails for $z = 1$. If $y = 0$, the first clause fails for $z = 0$. So no reply $y$ works for $x = 0$. (For $x = 1$ the reply $y = 0$ would work, but the universal player moves first.)
- **b2.** Loop deterministically over all ordered pairs $(u, v)$ of nodes. For each pair, guess a path from $u$ one edge at a time, counting steps; if $v$ is not reached within $n$ steps, reject; otherwise go on to the next pair. Accept after the last pair. The machine stores $u$, $v$, the current node and a counter, each of $O(\log n)$ bits. An accepting branch exists iff every pair is connected by a path.

**Explanation: one point for each**

- A configuration is the state, the head positions and the contents of the work tape.
- A machine that uses space $f(n)$ has at most $2^{O(f(n))}$ configurations when $f(n) \ge \log n$.
- A deterministic machine that halts never repeats a configuration, so its running time is at most the number of configurations.
- For polynomial $f$ this gives time $2^{n^{O(1)}}$, so PSPACE is contained in EXPTIME.
- For a nondeterministic machine with logarithmic space the configuration graph has polynomially many nodes, and acceptance is reachability in that graph, which takes polynomial time; so NL is contained in P.

## u07: Hierarchy theorems, relativization and probabilistic algorithms

**Opening questions**

1. Space: for space constructible $f$, some language is decidable in space $O(f(n))$ but not in space $o(f(n))$. Time: for time constructible $t$, some language is decidable in time $O(t(n))$ but not in time $o(t(n)/\log t(n))$.
2. Run the algorithm polynomially many times independently and take the majority answer. By a Chernoff bound the probability that the majority is wrong falls exponentially in the number of runs.

**The steps left to you**

1. Compare $n^2$ with that bound.
2. Repeat the calculation for $t(n) = n^2 \log n$.

Answer: Yes for $n^2 \log^2 n$, since $n^2 = o(n^2 \log n)$. No conclusion for $n^2 \log n$: there $t(n)/\log t(n)$ is about $\frac{1}{2} n^2$, and $n^2$ is not little-o of it.

**Form A**

- **a1.** (a) Strict, time hierarchy theorem ($n^2 = o(n^4/\log n)$). (b) Strict, space hierarchy theorem ($\log n = o(n)$). (c) Open. (d) Strict, space hierarchy theorem.
- **a2.** The majority is wrong when at least 3 runs are wrong: $\binom{5}{3}(1/4)^3(3/4)^2 + \binom{5}{4}(1/4)^4(3/4) + (1/4)^5 = (90 + 15 + 1)/1024 = 53/512 \approx 0.104$.

**Form B**

- **b1.** (a) Strict, space hierarchy theorem. (b) Strict: Savitch's theorem puts NL inside $SPACE(\log^2 n)$, and the space hierarchy theorem separates that from $SPACE(n)$. (c) Open. (d) Strict, time hierarchy theorem.
- **b2.** The majority is wrong when at least 3 runs are wrong: $\binom{5}{3}(1/3)^3(2/3)^2 + \binom{5}{4}(1/3)^4(2/3) + (1/3)^5 = (40 + 10 + 1)/243 = 17/81 \approx 0.210$.

**Explanation: one point for each**

- A machine $D$ first marks off $f(n)$ tape cells, which is possible because $f$ is space constructible.
- On an input of the form $\langle M \rangle 10^*$ it simulates $M$ on that same input inside the marked space.
- If the simulation tries to leave the marked space, or runs for more than $2^{f(n)}$ steps, $D$ rejects, so $D$ always halts.
- Otherwise $D$ gives the opposite answer to $M$, so $D$ differs from every machine it can simulate to the end.
- The padding $10^*$ is needed because a machine using $o(f(n))$ space fits inside the bound only for long enough inputs, and the simulation costs a constant factor.
