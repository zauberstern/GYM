# Introduction to the Theory of Computation: Test Forms

`THY-801` · [assignment sheets](sipser.md) · [answer key](sipser.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Finite automata, regular expressions and the pumping lemma

`THY-801/sipser/u01`

**Form A**

- **a1.** Give a DFA over $\{a,b\}$ for the strings that contain $aba$ as a substring. State how many states the minimal DFA has and give the sequence of states on input $abbaba$.
- **a2.** Prove that $L = \{a^i b^j : i > j \ge 0\}$ is not regular. List the key steps.

**Form B**

- **b1.** Give a DFA over $\{a,b\}$ for the strings that contain $abb$ as a substring. State how many states the minimal DFA has and give the sequence of states on input $ababab$.
- **b2.** Prove that $L = \{a^i b^j : 0 \le i < j\}$ is not regular. List the key steps.

**Explain (both forms).** Explain closed-book how the subset construction turns an NFA into a DFA, why the result is correct, and what it costs.

## u02: Context-free grammars, pushdown automata and the pumping lemma for context-free languages

`THY-801/sipser/u02`

**Form A**

- **a1.** Give a context-free grammar for $\{a^i b^j c^k : k = i + j\}$ and a derivation of $aabccc$.
- **a2.** Prove that $L = \{a^n b^n c^m : m \ge n \ge 0\}$ is not context-free. List the key steps, including the case split.

**Form B**

- **b1.** Give a context-free grammar for $\{a^i b^j c^k : j = i + k\}$ and a derivation of $abbbcc$.
- **b2.** Prove that $L = \{a^m b^n c^n : 0 \le m \le n\}$ is not context-free. List the key steps, including the case split.

**Explain (both forms).** Explain closed-book why the pumping lemma for context-free languages holds: where the two pumped pieces come from and where the bound on $|vxy|$ comes from.

## u03: Turing machines, decidable languages and diagonalization

`THY-801/sipser/u03`

**Form A**

- **a1.** Decidable or undecidable, with justification: $\{\langle G \rangle : G$ is a context-free grammar over $\{0,1\}$ that generates at least one string of length exactly 5$\}$.
- **a2.** Let $D = \{\langle M \rangle : M$ is a Turing machine that does not accept $\langle M \rangle\}$. Prove that $D$ is not Turing-recognisable. List the key steps.

**Form B**

- **b1.** Decidable or undecidable, with justification: $\{\langle A, k \rangle : A$ is a DFA that accepts exactly $k$ strings$\}$.
- **b2.** Prove that the complement of $A_{TM} = \{\langle M, w \rangle : M$ accepts $w\}$ is not Turing-recognisable, using that $A_{TM}$ is undecidable. List the key steps.

**Explain (both forms).** Explain closed-book why $A_{TM}$ is undecidable, using the diagonal argument.

## u04: Reducibility and undecidable problems

`THY-801/sipser/u04`

**Form A**

- **a1.** Decidable or undecidable, with justification: $\{\langle M \rangle : M$ halts within 100 steps on every input$\}$.
- **a2.** Give a mapping reduction that proves $ALL = \{\langle M \rangle : L(M) = \Sigma^*\}$ undecidable. State the direction, the construction and both directions of correctness.

**Form B**

- **b1.** Decidable or undecidable, with justification: $\{\langle M, w \rangle : M$ on input $w$ never moves its head beyond the first $|w| + 3$ tape cells$\}$.
- **b2.** Give a mapping reduction that proves $ONE = \{\langle M \rangle : L(M)$ contains exactly one string$\}$ undecidable. State the direction, the construction and both directions of correctness.

**Explain (both forms).** Explain closed-book what a mapping reduction is and why its direction matters when you prove a problem undecidable.

## u05: Time complexity, NP and NP-completeness

`THY-801/sipser/u05`

**Form A**

- **a1.** Apply the reduction from 3SAT to CLIQUE to $\varphi = (x \lor y \lor \lnot z) \land (\lnot x \lor y \lor z) \land (x \lor \lnot y \lor z) \land (\lnot x \lor \lnot y \lor \lnot z)$. Give the number of nodes, the number of edges, $k$, and a clique that comes from a satisfying assignment.
- **a2.** Let $CI = \{\langle G, k \rangle : G$ has a clique of size $k$ and an independent set of size $k\}$. Prove that $CI$ is NP-complete. State the direction of the reduction and the correctness steps.

**Form B**

- **b1.** Apply the reduction from 3SAT to CLIQUE to $\varphi = (w \lor x \lor \lnot y) \land (\lnot w \lor y \lor z) \land (\lnot x \lor \lnot z \lor w)$. Give the number of nodes, the number of edges, $k$, and a clique that comes from a satisfying assignment.
- **b2.** Let $VI = \{\langle G, k \rangle : G$ has a vertex cover of size at most $k$ and an independent set of size at least $k\}$. Prove that $VI$ is NP-complete. State the direction of the reduction and the correctness steps.

**Explain (both forms).** Explain closed-book the idea of the proof of the Cook-Levin theorem: how an accepting computation of a nondeterministic polynomial-time machine becomes a satisfiable formula.

## u06: Space complexity: Savitch, PSPACE-completeness, L and NL

`THY-801/sipser/u06`

**Form A**

- **a1.** Decide whether $\exists x \, \forall y \, \exists z \, [(x \lor \lnot y \lor z) \land (\lnot x \lor y \lor \lnot z) \land (y \lor z)]$ is true. Justify with the winning choices.
- **a2.** Show that $CYCLE = \{\langle G \rangle : G$ is a directed graph that contains a directed cycle$\}$ is in NL. State what the machine stores.

**Form B**

- **b1.** Decide whether $\forall x \, \exists y \, \forall z \, [(x \lor y \lor z) \land (\lnot x \lor \lnot y \lor z) \land (\lnot y \lor \lnot z)]$ is true. Justify with the winning choices.
- **b2.** Show that $SC = \{\langle G \rangle : G$ is a strongly connected directed graph$\}$ is in NL. State what the machine stores.

**Explain (both forms).** Explain closed-book why PSPACE is contained in EXPTIME and why NL is contained in P.

## u07: Hierarchy theorems, relativization and probabilistic algorithms

`THY-801/sipser/u07`

**Form A**

- **a1.** For each pair say whether the containment is known to be strict or is open, and name the theorem: (a) $TIME(n^2) \subseteq TIME(n^4)$; (b) $L \subseteq PSPACE$; (c) $P \subseteq PSPACE$; (d) $PSPACE \subseteq EXPSPACE$.
- **a2.** A probabilistic algorithm gives the wrong answer with probability $1/4$ on each independent run. What is the probability that the majority of 5 runs is wrong? Give an exact fraction.

**Form B**

- **b1.** For each pair say whether the containment is known to be strict or is open, and name the theorem: (a) $SPACE(n) \subseteq SPACE(n \log n)$; (b) $NL \subseteq PSPACE$; (c) $NP \subseteq PSPACE$; (d) $P \subseteq EXPTIME$.
- **b2.** A probabilistic algorithm gives the wrong answer with probability $1/3$ on each independent run. What is the probability that the majority of 5 runs is wrong? Give an exact fraction.

**Explain (both forms).** Explain closed-book how the proof of the space hierarchy theorem builds a language that needs space $f(n)$.
