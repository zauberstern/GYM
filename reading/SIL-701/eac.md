# Engineering a Compiler: Assignment Sheets

`SIL-701` · Keith D. Cooper and Linda Torczon · Morgan Kaufmann, 2011, second edition · [course reading page](README.md) · [test forms](eac.tests.md) · [answer key](eac.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Live variables and iterative data-flow analysis

`SIL-701/eac/u01` · read: Chapter 8, section 8.6.1 (live information), and chapter 9, section 9.2 (iterative data-flow analysis) · 4 hours

The edition's own exercises: The chapter 9 exercises on live-variable sets, done on your own control-flow graphs

**Before reading, attempt these two questions.**

1. State the equation for LiveOut of a block in terms of its successors.
2. Liveness is a backward problem. In what order should blocks be visited so that the iteration converges in few passes?

**Worked example.** Compute LiveOut for every block. B0: `a = 1; b = 2`, then B1. B1: `c = a + b; if c < 10 goto B2 else B3`. B2: `a = c * 2; b = b + 1; goto B1`. B3: `d = a + c; return d`.

1. UEVar (used before any definition in the block) and VarKill: B0 has none and kills a, b; B1 uses a, b and kills c; B2 uses c, b and kills a, b; B3 uses a, c and kills d.
2. B3 has no successor, so LiveOut(B3) is empty and what B3 needs on entry is a, c.
3. B2's only successor is B1. Start with LiveOut(B2) = UEVar(B1) = a, b; what B2 needs on entry is then b, c.
4. LiveOut(B1) is the union of what B2 and B3 need on entry: a, b, c. So B1 needs a, b on entry, which confirms LiveOut(B2).
5. LiveOut(B0) is what B1 needs on entry: a, b. A second pass changes nothing.

Answer: LiveOut: B0 = a, b; B1 = a, b, c; B2 = a, b; B3 = empty.

**Now you, with some steps given.** Change the program: B2 becomes `a = c * 2; goto B1` and B3 becomes `return c`. B0 and B1 are as before. Compute LiveOut for every block and say which variable is no longer live out of B1.

1. UEVar and VarKill: B0 none, kills a, b; B1 uses a, b, kills c; B2 uses c, kills a; B3 uses c, kills nothing.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why the iterative live-variable algorithm terminates and why its result does not depend on the order in which blocks are visited.

Sit it: `make sit UNIT=SIL-701/eac/u01`

<a id="u02"></a>

## u02: Dominance and construction of SSA form

`SIL-701/eac/u02` · read: Chapter 5, section 5.4.2 (static single-assignment form), and chapter 9, sections 9.2.1 and 9.3 (dominance; building SSA) · 4 hours

The edition's own exercises: The chapter 9 exercises on dominance frontiers and phi placement, done on your own graphs

**Before reading, attempt these two questions.**

1. Define the dominance frontier of a block n.
2. A variable is assigned in block B. Why can a phi function be needed in blocks that are not in the dominance frontier of B?

**Worked example.** A control-flow graph has edges B0 to B1; B1 to B2 and B3; B2 to B4; B3 to B4; B4 to B1 and B5. Give the immediate dominator of each block and the dominance frontier of each block. Variable x is assigned in B0 and B2: which blocks need a phi function for x in minimal SSA?

1. Every path to B2, B3 and B4 passes through B1, and neither B2 nor B3 is on every path to B4. So the immediate dominator of B1 is B0, of B2, B3 and B4 it is B1, and of B5 it is B4.
2. Join points are B4 (predecessors B2, B3) and B1 (predecessors B0, B4).
3. For B4: walk up from each predecessor until reaching B4's immediate dominator B1. B2 and B3 each get B4 in their frontier.
4. For B1: walk up from B4 until reaching B0. B4 and then B1 itself get B1 in their frontier; B0 is the immediate dominator, so the walk from B0 adds nothing.
5. Frontiers: B1 has B1, B2 has B4, B3 has B4, B4 has B1, the others are empty.
6. x is assigned in B0 (empty frontier) and B2 (frontier B4), so B4 gets a phi; that phi is an assignment in B4, whose frontier is B1, so B1 gets one; B1's frontier adds nothing new.

Answer: Immediate dominators: B1 from B0; B2, B3, B4 from B1; B5 from B4. Frontiers: B1: B1; B2: B4; B3: B4; B4: B1. Phi functions for x in B4 and B1.

**Now you, with some steps given.** A control-flow graph has edges B0 to B1; B1 to B2 and B5; B2 to B3 and B4; B3 to B4; B4 to B1. Give the dominance frontier of each block. Variable x is assigned in B0 and B3, variable y in B0 and B4. Which blocks need a phi function for x, and which for y?

1. Immediate dominators: B1 from B0; B2 and B5 from B1; B3 and B4 from B2.
2. Join points are B1 (predecessors B0, B4) and B4 (predecessors B2, B3).

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain what the renaming pass does after phi functions have been placed, and how SSA form is turned back into executable code.

Sit it: `make sit UNIT=SIL-701/eac/u02`

<a id="u03"></a>

## u03: Register allocation by graph colouring

`SIL-701/eac/u03` · read: Chapter 13 (register allocation), the sections on global allocation: live ranges, spill costs, the interference graph, top-down and bottom-up colouring, coalescing · 4 hours

The edition's own exercises: The chapter 13 exercises on building and colouring interference graphs

**Before reading, attempt these two questions.**

1. When do two live ranges interfere?
2. In a bottom-up colouring allocator with k registers, why can a node with fewer than k neighbours be removed from the graph and coloured last?

**Worked example.** Straight-line code, with only f live at the end: (1) `a = 1` (2) `b = 2` (3) `c = a + b` (4) `d = a + c` (5) `e = b + d` (6) `f = c + e`. Build the interference graph and give the smallest number of registers that colours it.

1. Work backward. Live after 6: f. After 5: c, e. After 4: b, c, d. After 3: a, b, c. After 2: a, b. After 1: a.
2. At each definition, add an edge from the defined name to every other name live just after it.
3. Statement 2 gives a-b. Statement 3 gives c-a and c-b. Statement 4 gives d-b and d-c. Statement 5 gives e-c. Statements 1 and 6 give nothing.
4. a, b, c form a triangle, so at least 3 registers are needed.
5. Three suffice: a in r1, b in r2, c in r3, d in r1, e in r1 or r2, f in any.

Answer: Edges a-b, a-c, b-c, b-d, c-d, c-e; 3 registers.

**Now you, with some steps given.** Straight-line code, with only f live at the end: (1) `a = 5` (2) `b = a + 1` (3) `c = a * 2` (4) `d = b + c` (5) `e = a + d` (6) `f = e + c`. Build the interference graph and give the smallest number of registers that colours it.

1. Live after 6: f. After 5: c, e. After 4: a, c, d. After 3: a, b, c. After 2: a, b. After 1: a.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain the phases of a Chaitin-Briggs graph-colouring register allocator and what happens after a spill.

Sit it: `make sit UNIT=SIL-701/eac/u03`
