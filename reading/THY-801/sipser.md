# Introduction to the Theory of Computation: Assignment Sheets

`THY-801` · Michael Sipser · Cengage Learning, 2013, third edition · [course reading page](README.md) · [test forms](sipser.tests.md) · [answer key](sipser.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Finite automata, regular expressions and the pumping lemma

`THY-801/sipser/u01` · read: Chapter 1 (finite automata, nondeterminism, regular expressions, nonregular languages) · 6 hours

The edition's own exercises: Chapter 1 exercises on building DFAs and NFAs, and the problems on the pumping lemma

**Before reading, attempt these two questions.**

1. Does nondeterminism let a finite automaton recognise more languages than a DFA can? What does it change?
2. What can the pumping lemma for regular languages prove, and what can it never prove?

**Worked example.** Design a DFA over $\{0,1\}$ that accepts exactly the binary strings whose value is divisible by 3 (most significant bit first; the empty string counts as 0). Show that no DFA with fewer states exists.

1. Keep the remainder of the value read so far: states $r_0, r_1, r_2$, start state and only accept state $r_0$.
2. Reading bit $b$ in state $r_i$ doubles the value and adds $b$, so move to $r_{(2i+b) \bmod 3}$.
3. Transitions: $r_0$ on 0 to $r_0$, on 1 to $r_1$; $r_1$ on 0 to $r_2$, on 1 to $r_0$; $r_2$ on 0 to $r_1$, on 1 to $r_2$.
4. Lower bound: the strings empty, 1 and 10 are pairwise distinguishable. Empty is accepted and the other two are not; appending 1 to 1 gives 11 (value 3, accepted) while appending 1 to 10 gives 101 (value 5, rejected).
5. Three pairwise distinguishable strings force at least three states.

Answer: Three states $r_0, r_1, r_2$ with transition $r_i \to r_{(2i+b) \bmod 3}$; it is minimal.

**Now you, with some steps given.** Use the same remainder idea for divisibility by 5. Give the transition rule, then trace the input 110111 and say whether it is accepted.

1. States $r_0, \dots, r_4$, start and accept state $r_0$, and reading bit $b$ in $r_i$ leads to $r_{(2i+b) \bmod 5}$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain closed-book how the subset construction turns an NFA into a DFA, why the result is correct, and what it costs.

Sit it: `make sit UNIT=THY-801/sipser/u01`

<a id="u02"></a>

## u02: Context-free grammars, pushdown automata and the pumping lemma for context-free languages

`THY-801/sipser/u02` · read: Chapter 2 (context-free grammars, pushdown automata, non-context-free languages) · 6 hours

The edition's own exercises: Chapter 2 exercises on writing grammars, and the problems on the pumping lemma for context-free languages

**Before reading, attempt these two questions.**

1. What can a pushdown automaton remember that a finite automaton cannot, and what is the limit of that memory?
2. Under which of union, concatenation, star, intersection and complement are the context-free languages closed?

**Worked example.** Give a context-free grammar for $L = \{a^i b^j c^k : i = j$ or $j = k\}$ and show that your grammar is ambiguous.

1. Split into the two cases: $S \to XC \mid AY$.
2. Case $i = j$: $X \to aXb \mid \varepsilon$ and $C \to cC \mid \varepsilon$.
3. Case $j = k$: $A \to aA \mid \varepsilon$ and $Y \to bYc \mid \varepsilon$.
4. The string $abc$ satisfies both cases, so it has one leftmost derivation starting with $S \Rightarrow XC$ and another starting with $S \Rightarrow AY$.
5. Two leftmost derivations of the same string mean the grammar is ambiguous.

Answer: $S \to XC \mid AY$, $X \to aXb \mid \varepsilon$, $C \to cC \mid \varepsilon$, $A \to aA \mid \varepsilon$, $Y \to bYc \mid \varepsilon$; the string $abc$ has two leftmost derivations.

**Now you, with some steps given.** Give a context-free grammar for $\{a^i b^j : i \le j \le 2i\}$ and derive $aabbb$ with it.

1. Each $a$ must be paired with either one or two letters $b$, and the pairing can be nested from the outside in.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain closed-book why the pumping lemma for context-free languages holds: where the two pumped pieces come from and where the bound on $|vxy|$ comes from.

Sit it: `make sit UNIT=THY-801/sipser/u02`

<a id="u03"></a>

## u03: Turing machines, decidable languages and diagonalization

`THY-801/sipser/u03` · read: Chapter 3 (Turing machines and their variants) and Chapter 4 (decidable languages, undecidability of the acceptance problem) · 6 hours

The edition's own exercises: Chapter 3 exercises on machine descriptions; Chapter 4 problems on decidability of questions about DFAs and grammars

**Before reading, attempt these two questions.**

1. What is the difference between a Turing machine that recognises a language and one that decides it?
2. Why is the acceptance problem decidable for DFAs but not for Turing machines?

**Worked example.** Show that $SUB = \{\langle A, B \rangle : A, B$ are DFAs and $L(A) \subseteq L(B)\}$ is decidable.

1. $L(A) \subseteq L(B)$ holds exactly when $L(A) \cap \overline{L(B)}$ is empty.
2. Build a DFA $C$ for that intersection: swap accepting and non-accepting states of $B$, then take the product automaton with $A$.
3. Test emptiness of $C$: mark the start state, repeatedly mark states reachable from marked states, and see whether an accept state is marked.
4. Accept if no accept state of $C$ is marked, otherwise reject. Every stage is a finite computation, so the machine always halts.

Answer: Decidable: build the product DFA for $L(A) \cap \overline{L(B)}$ and run the emptiness test for DFAs.

**Now you, with some steps given.** Show that $INF = \{\langle A \rangle : A$ is a DFA and $L(A)$ is infinite$\}$ is decidable.

1. If $A$ has $n$ states, $L(A)$ is infinite exactly when $A$ accepts some string of length at least $n$ and less than $2n$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain closed-book why $A_{TM}$ is undecidable, using the diagonal argument.

Sit it: `make sit UNIT=THY-801/sipser/u03`

<a id="u04"></a>

## u04: Reducibility and undecidable problems

`THY-801/sipser/u04` · read: Chapter 5 (undecidable problems from language theory, mapping reducibility) and Section 6.1 (the recursion theorem), read lightly · 6 hours

The edition's own exercises: Chapter 5 problems that ask for a reduction or a classification of a language about Turing machines

**Before reading, attempt these two questions.**

1. Suppose $A \le_m B$. What follows if $B$ is decidable, and what follows if $A$ is undecidable?
2. What does Rice's theorem say about properties of the language of a Turing machine?

**Worked example.** Show that $L = \{\langle M \rangle : M$ accepts the string 101$\}$ is undecidable, and say whether it is recognisable.

1. Reduce from $A_{TM}$, so the direction is $A_{TM} \le_m L$.
2. Given $\langle M, w \rangle$, build $M'$: on any input $x$, ignore $x$, run $M$ on $w$, and accept if $M$ accepts.
3. The map from $\langle M, w \rangle$ to $\langle M' \rangle$ is computable: it only writes a description.
4. If $M$ accepts $w$ then $M'$ accepts every input, in particular 101. If $M$ does not accept $w$ then $M'$ accepts nothing.
5. So $\langle M, w \rangle \in A_{TM}$ iff $\langle M' \rangle \in L$, and $L$ is undecidable. It is recognisable: simulate $M$ on 101.

Answer: Undecidable by $A_{TM} \le_m L$; recognisable by direct simulation.

**Now you, with some steps given.** Classify $TWO = \{\langle M \rangle : L(M)$ contains at least two strings$\}$ as decidable, recognisable but undecidable, or not recognisable.

1. The machine $M'$ that ignores its input and runs $M$ on $w$ has language $\Sigma^*$ if $M$ accepts $w$ and the empty language otherwise.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain closed-book what a mapping reduction is and why its direction matters when you prove a problem undecidable.

Sit it: `make sit UNIT=THY-801/sipser/u04`

<a id="u05"></a>

## u05: Time complexity, NP and NP-completeness

`THY-801/sipser/u05` · read: Chapter 7 (measuring complexity, P, NP, NP-completeness, the Cook-Levin theorem, further NP-complete problems) · 7 hours

The edition's own exercises: Chapter 7 exercises on membership in P and NP, and the problems that ask for an NP-completeness proof

**Before reading, attempt these two questions.**

1. Define NP in terms of verifiers.
2. To prove a new problem $B$ NP-hard, in which direction must the polynomial-time reduction go?

**Worked example.** Apply the standard reduction from 3SAT to CLIQUE to $\varphi = (x \lor y \lor \lnot z) \land (\lnot x \lor \lnot y \lor z) \land (x \lor \lnot y \lor z)$. Give the number of nodes, the number of edges, the target $k$, and a clique that comes from a satisfying assignment.

1. One node per literal occurrence: 3 clauses of 3 literals give 9 nodes, and $k = 3$.
2. Join two nodes iff they lie in different clauses and are not contradictory ($x$ against $\lnot x$).
3. There are $3 \cdot 9 = 27$ pairs of nodes in different clauses.
4. Contradictory pairs: clauses 1 and 2 give 3 (on $x$, $y$, $z$), clauses 1 and 3 give 2 (on $y$, $z$), clauses 2 and 3 give 1 (on $x$): 6 in total.
5. Edges: $27 - 6 = 21$.
6. The assignment $x = 1, y = 0, z = 0$ satisfies $\varphi$; pick the true literals $x$ in clause 1, $\lnot y$ in clause 2 and $x$ in clause 3.

Answer: 9 nodes, 21 edges, $k = 3$; one clique is $x$ (clause 1), $\lnot y$ (clause 2), $x$ (clause 3).

**Now you, with some steps given.** Apply the standard reduction from 3SAT to VERTEX-COVER to the same formula $\varphi$ (3 variables, 3 clauses). Give the number of nodes, the number of edges and the target $k$.

1. Each variable becomes two nodes joined by an edge; each clause becomes a triangle; each triangle node is joined to the variable node with the same label.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain closed-book the idea of the proof of the Cook-Levin theorem: how an accepting computation of a nondeterministic polynomial-time machine becomes a satisfiable formula.

Sit it: `make sit UNIT=THY-801/sipser/u05`

<a id="u06"></a>

## u06: Space complexity: Savitch, PSPACE-completeness, L and NL

`THY-801/sipser/u06` · read: Chapter 8 (Savitch's theorem, PSPACE, PSPACE-completeness of TQBF, L and NL, NL-completeness, NL equals coNL) · 7 hours

The edition's own exercises: Chapter 8 problems on membership in PSPACE and NL and on PSPACE-completeness of games

**Before reading, attempt these two questions.**

1. Why is SAT solvable in linear space although no polynomial-time algorithm for it is known?
2. State Savitch's theorem and one consequence.

**Worked example.** The recursive reachability procedure behind Savitch's theorem asks whether $v$ is reachable from $u$ in at most $t$ steps by trying every midpoint $w$ and recursing twice with $t/2$. For a graph with $n = 1024$ nodes and $t = 1024$, give the recursion depth, the space used, and the order of the number of calls.

1. Each level halves $t$, so from 1024 down to 1 there are $\log_2 1024 = 10$ levels.
2. A stack frame holds $u$, $v$ and the current midpoint $w$: three node names of 10 bits each, about 30 bits plus a small counter.
3. Space is depth times frame size: about $10 \cdot 30 = 300$ bits, which is $O(\log^2 n)$.
4. Each level multiplies the number of calls by about $2n$, so the running time is about $(2n)^{\log_2 n}$, here $2048^{10} = 2^{110}$ calls.
5. The procedure saves space by spending time: breadth-first search would use 1024 bits and polynomial time.

Answer: Depth 10, about 300 bits of stack, and on the order of $2^{110}$ calls.

**Now you, with some steps given.** Decide whether $\forall x \, \exists y \, \forall z \, [(x \lor y) \land (\lnot y \lor z \lor \lnot x)]$ is true, and say how much space the recursive evaluation of a quantified formula with $m$ variables needs.

1. The formula is true iff the player who picks $y$ has a reply to each value of $x$ that makes the matrix true for both values of $z$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain closed-book why PSPACE is contained in EXPTIME and why NL is contained in P.

Sit it: `make sit UNIT=THY-801/sipser/u06`

<a id="u07"></a>

## u07: Hierarchy theorems, relativization and probabilistic algorithms

`THY-801/sipser/u07` · read: Chapter 9, the sections on the hierarchy theorems and on relativization; Chapter 10, the section on probabilistic algorithms (BPP) · 5 hours

The edition's own exercises: Chapter 9 problems on which class separations follow from the hierarchy theorems

**Before reading, attempt these two questions.**

1. In one sentence each, what do the space and time hierarchy theorems prove?
2. Why can the error bound $1/3$ in the definition of BPP be replaced by $2^{-n}$ without changing the class?

**Worked example.** Does the time hierarchy theorem separate $TIME(2^n)$ from $TIME(2^{2n})$? Does it separate $TIME(2^n)$ from $TIME(n 2^n)$?

1. The theorem separates $TIME(s(n))$ from $TIME(t(n))$ when $s(n) = o(t(n)/\log t(n))$.
2. First pair: $t(n)/\log t(n) = 2^{2n}/(2n)$, and $2^n \cdot 2n / 2^{2n} = 2n/2^n \to 0$, so the condition holds.
3. Second pair: $t(n)/\log t(n) = n 2^n/(n + \log n)$, which is about $2^n$, so $2^n$ is not little-o of it.
4. So the theorem in this form says nothing about the second pair.

Answer: $TIME(2^n) \subsetneq TIME(2^{2n})$ follows; for $TIME(n 2^n)$ the theorem as stated gives no separation.

**Now you, with some steps given.** Does the time hierarchy theorem separate $TIME(n^2)$ from $TIME(n^2 \log^2 n)$? From $TIME(n^2 \log n)$?

1. For $t(n) = n^2 \log^2 n$, $\log t(n)$ is about $2 \log n$, so $t(n)/\log t(n)$ is about $\frac{1}{2} n^2 \log n$.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain closed-book how the proof of the space hierarchy theorem builds a language that needs space $f(n)$.

Sit it: `make sit UNIT=THY-801/sipser/u07`
