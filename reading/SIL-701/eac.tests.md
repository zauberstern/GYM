# Engineering a Compiler: Test Forms

`SIL-701` · [assignment sheets](eac.md) · [answer key](eac.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Live variables and iterative data-flow analysis

`SIL-701/eac/u01`

**Form A**

- **a1.** Parameters are p and k. B0: `i = 0; s = 0; n = p`, then B1. B1: `if i < n goto B2 else B5`. B2: `t = i * i; if t < k goto B3 else B4`. B3: `s = s + t`, then B4. B4: `i = i + 1; goto B1`. B5: `return s`. Give LiveOut of B2 and of B4, and the set of names live on entry to B0.
- **a2.** Straight-line code, with only f live at the end: (1) `a = x + 1` (2) `b = a * 2` (3) `c = a + x` (4) `d = b - 3` (5) `b = c * c` (6) `e = d + 1` (7) `f = b + c`. Using liveness, list the statements that dead-code elimination removes, in the order in which they become removable, and the statements that remain.

**Form B**

- **b1.** The only parameter is q. B0: `x = q; y = 0; m = 0`, then B1. B1: `if x > 0 goto B2 else B5`. B2: `r = x % 2; if r == 0 goto B3 else B4`. B3: `y = y + x; x = x - 1; goto B1`. B4: `x = x - 1; m = r; goto B1`. B5: `return y + m + z`. Give LiveOut of B2, the set live on entry to B4, and the set live on entry to B0. What does the last set reveal?
- **b2.** Straight-line code, with only t live at the end: (1) `p = u + 4` (2) `q = p * u` (3) `r = p - 1` (4) `p = q + q` (5) `s = r * 2` (6) `t = p + q` (7) `q = s + 1`. Using liveness, list the statements that dead-code elimination removes, in the order in which they become removable, and the statements that remain.

**Explain (both forms).** Explain why the iterative live-variable algorithm terminates and why its result does not depend on the order in which blocks are visited.

## u02: Dominance and construction of SSA form

`SIL-701/eac/u02`

**Form A**

- **a1.** A control-flow graph has edges B0 to B1; B1 to B2 and B3; B2 to B4; B3 to B4 and B5; B4 to B6; B5 to B6; B6 to B1 and B7. Give the immediate dominator of B4, B5 and B6, and the dominance frontier of every block that has a non-empty one.
- **a2.** In the graph of the previous problem (edges B0 to B1; B1 to B2 and B3; B2 to B4; B3 to B4 and B5; B4 to B6; B5 to B6; B6 to B1 and B7), variable v is assigned in B0 and B5, and variable w in B0 and B2. Which blocks need a phi function for v and which for w in minimal SSA? How many operands does the phi in B1 have?

**Form B**

- **b1.** A control-flow graph has edges B0 to B1 and B2; B1 to B3; B2 to B3 and B4; B3 to B5; B4 to B5; B5 to B6 and B2. Give the immediate dominator of B3, B4 and B5, and the dominance frontier of every block that has a non-empty one.
- **b2.** In the graph of the previous problem (edges B0 to B1 and B2; B1 to B3; B2 to B3 and B4; B3 to B5; B4 to B5; B5 to B6 and B2), variable v is assigned in B0 and B4, and variable w in B0 and B1. Which blocks need a phi function for v and which for w in minimal SSA? How many operands does the phi in B2 have?

**Explain (both forms).** Explain what the renaming pass does after phi functions have been placed, and how SSA form is turned back into executable code.

## u03: Register allocation by graph colouring

`SIL-701/eac/u03`

**Form A**

- **a1.** Straight-line code, with only g live at the end: (1) `a = 1` (2) `b = 2` (3) `c = a + 3` (4) `d = a + b` (5) `e = c + d` (6) `f = b + e` (7) `g = f + c`. List the edges of the interference graph and give the smallest number of registers that colours it, with a reason for the lower bound.
- **a2.** An interference graph is the cycle p-q, q-r, r-s, s-p, with spill costs p 10, q 8, r 4, s 6, and k = 2 registers. Chaitin's allocator spills the node with the smallest cost divided by degree whenever no node has degree below k. Briggs's optimistic allocator pushes that node on the stack and decides at colouring time. Which nodes does each allocator spill?

**Form B**

- **b1.** Straight-line code, with v and s live at the end: (1) `p = 7` (2) `q = p + 1` (3) `r = p * 2` (4) `s = q + 5` (5) `t = q + r` (6) `u = s + t` (7) `v = u + r`. List the edges of the interference graph and give the smallest number of registers that colours it, with a reason for the lower bound.
- **b2.** An interference graph has nodes a, b, c, d that are all mutually connected, and a node e connected to a, b and c. Spill costs are a 20, b 6, c 16, d 9, e 3, and k = 3 registers. Chaitin's allocator spills the node with the smallest cost divided by current degree whenever no node has degree below k. Briggs's optimistic allocator pushes that node on the stack and decides at colouring time. Which nodes does each allocator spill?

**Explain (both forms).** Explain the phases of a Chaitin-Briggs graph-colouring register allocator and what happens after a spill.
