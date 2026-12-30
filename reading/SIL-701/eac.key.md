# Engineering a Compiler: Answer Key

`SIL-701` · [assignment sheets](eac.md) · [test forms](eac.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Live variables and iterative data-flow analysis

**Opening questions**

1. LiveOut(n) is the union over successors m of UEVar(m) together with LiveOut(m) minus VarKill(m).
2. In reverse postorder of the reversed graph, which in practice means visiting a block after its successors where possible (postorder of the forward graph).

**The steps left to you**

1. Compute what B3 and B2 need on entry.
2. Take the union for LiveOut(B1).
3. Iterate until nothing changes.

Answer: LiveOut: B0 = a, b; B1 = b, c; B2 = a, b; B3 = empty. The variable a is no longer live out of B1, because B2 overwrites it and B3 does not read it.

**Form A**

- **a1.** LiveOut(B2) = i, k, n, s, t. LiveOut(B4) = i, k, n, s. Live on entry to B0: k and p, which are exactly the parameters, so no variable is used before it is set.
- **a2.** Statement 6 goes first, since e is never read. Then 4, since d was read only by 6. Then 2, since that value of b was read only by 4 and b is redefined at 5. Statements 1, 3, 5, 7 remain.

**Form B**

- **b1.** LiveOut(B2) = m, r, x, y, z. Live on entry to B4 = r, x, y, z (m is overwritten there before any read). Live on entry to B0 = q, z. Since z is not a parameter, it is read without ever being assigned.
- **b2.** Statement 7 goes first, since that value of q is never read. Then 5, since s was read only by 7. Then 3, since r was read only by 5. Statements 1, 2, 4, 6 remain.

**Explanation: one point for each**

- Every LiveOut set starts empty and each update can only add names, never remove one.
- The sets are subsets of a finite set of names, so they can grow only a bounded number of times.
- The algorithm stops when a full pass changes no set, which must therefore happen.
- The equations are monotone over a finite lattice of sets, so there is one least fixed point and every visiting order reaches it.
- Order changes only the number of passes: for a backward problem, visiting successors before predecessors reaches the fixed point fastest.

## u02: Dominance and construction of SSA form

**Opening questions**

1. The set of blocks m such that n dominates a predecessor of m but does not strictly dominate m: the first blocks where n's dominance ends.
2. A phi function is itself a new assignment, so the dominance frontier of every block that receives a phi must be added in turn (the iterated dominance frontier).

**The steps left to you**

1. Walk up from each predecessor of each join point to that join point's immediate dominator.
2. Collect the frontier sets.
3. Iterate the frontier for each variable's assignment blocks.

Answer: Frontiers: B1: B1; B2: B1; B3: B4; B4: B1; B0 and B5 empty. x needs phi functions in B4 and B1; y needs one in B1 only.

**Form A**

- **a1.** Immediate dominators: B4 from B1, B5 from B3, B6 from B1. Frontiers: B1: B1; B2: B4; B3: B4 and B6; B4: B6; B5: B6; B6: B1.
- **a2.** v: B6 (frontier of B5), then B1 (frontier of B6): B6 and B1. w: B4 (frontier of B2), then B6, then B1: B4, B6 and B1. A phi has one operand per predecessor, and B1 has predecessors B0 and B6, so 2.

**Form B**

- **b1.** Immediate dominators: B3 from B0, B4 from B2, B5 from B0. Frontiers: B1: B3; B2: B3 and B5; B3: B5; B4: B5; B5: B2.
- **b2.** v: B5 (frontier of B4), then B2 (frontier of B5), then B3 (frontier of B2): B2, B3 and B5. w: B3 (frontier of B1), then B5, then B2: also B2, B3 and B5. B2 has predecessors B0 and B5, so its phi has 2 operands.

**Explanation: one point for each**

- Renaming walks the dominator tree and keeps, for each variable, a stack of the current SSA name.
- Each definition, including a phi, creates a fresh name and pushes it; each use is rewritten to the name on top of the stack.
- After a block is processed, the phi operands in each successor that correspond to this block are filled in with the current names.
- On leaving a block the names it pushed are popped, so siblings in the dominator tree see the names of their common dominator.
- To leave SSA, each phi is replaced by copies at the end of each predecessor; critical edges must be split first, or copies would run on paths they do not belong to.

## u03: Register allocation by graph colouring

**Opening questions**

1. When one is live at a point where the other is defined, so that both hold values needed at the same time and cannot share a register.
2. Whatever colours its neighbours finally receive, they use at most k - 1 of them, so one colour is always left.

**The steps left to you**

1. At each definition, connect the defined name to the other names live just after it.
2. Find the largest set of mutually connected names.
3. Give a colouring with that many registers.

Answer: Edges a-b, a-c, a-d, b-c, c-d, c-e; 3 registers (for example a r1, b r2, c r3, d r2, e r1, f r1).

**Form A**

- **a1.** Edges a-b, a-c, b-c, b-d, b-e, c-d, c-e, c-f: 8 edges. Three registers: a, b, c are mutually connected, so fewer cannot work, and a r1, b r2, c r3, d r1, e r1, f r1, g any is a valid colouring.
- **a2.** All four nodes have degree 2, so simplification is stuck at once. Cost over degree: p 5, q 4, r 2, s 3, so r is chosen. Chaitin spills r; the rest is a path and colours. Briggs pushes r, colours s, p, q, and finds that r's neighbours q and s have the same colour, so r gets the other one: no spill.

**Form B**

- **b1.** Edges p-q, q-r, q-s, r-s, r-t, r-u, s-t, s-u, s-v: 9 edges. Three registers: q, r, s are mutually connected, so fewer cannot work, and p r1, q r2, r r1, s r3, t r2, u r2, v r1 is a valid colouring.
- **b2.** Degrees a 4, b 4, c 4, d 3, e 3: stuck. Ratios 5, 1.5, 4, 3, 1, so e is chosen. Then all of a, b, c, d have degree 3: ratios 6.67, 2, 5.33, 3, so b is chosen; a, c, d then simplify. Chaitin spills e and b. Briggs colours a, c, d with three colours, finds none left for b and spills it, then gives e the colour of d, since b holds no register: only b is spilled.

**Explanation: one point for each**

- Liveness analysis yields live ranges, and the interference graph gets an edge wherever one range is live at a definition of another.
- Simplify repeatedly removes a node with fewer than k neighbours and pushes it on a stack.
- When every remaining node has at least k neighbours, a spill candidate is chosen by estimated cost over degree; Briggs pushes it optimistically where Chaitin spills at once.
- Select pops the stack and gives each node a colour not used by its already coloured neighbours; a node with no colour left is spilled.
- A spilled range is rewritten with a load before each use and a store after each definition, which creates short new ranges, and the whole process is run again.
