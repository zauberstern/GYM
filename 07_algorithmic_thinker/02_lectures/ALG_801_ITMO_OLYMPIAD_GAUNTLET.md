<img src="../../assets/sigils/accademia_euclidea.jpg" align="right" width="92" alt="Accademia Euclidea" />

# ⚔️ `ALG-801`: The ITMO / St. Petersburg Olympiad Gauntlet
### *Hardcore Russian ICPC & Codeforces Grandmaster (`2400+`) Training Architecture*

> **Philosophy (ITMO / Um_nik / `e-maxx.ru`):** Contests measure your skill; **upsolving builds it**. Never grind easy problems. Train strictly at **`Current Rating + 200 to +400`**, verify every non-trivial solution with a local C++20 **stress-testing harness (`stress.sh`)**, and log every missed observation into FSRS (`<!-- Q: ... --><!-- A: ... -->`).

---

## I. Two-Phase Sustainable Progression (Zero Burnout, Zero Sabotage)

| Phase | Season | Target Band | Core Spine | Weekly Cadence |
| :--- | :---: | :---: | :--- | :--- |
| **Phase I (`ALG-601`)** | Seasons I–II | `1600 → 1950 CF` (Expert / CM) | **CSES Core (150)** + **ITMO Academy EDU** (BinSearch, 2-Ptr, DSU, SegTree) + HackerRank Hard OAs | `3×45m` Zone A drills + `1×90m` OA/Contest + `+2` Upsolve (protects AWS `#2` & job hunt) |
| **Phase II (`ALG-801`)** | Season III+ | `1950 → 2400+ CF` (Master → GM) | **Complete CSES 300** + **`cp-algorithms` (`e-maxx.ru`)** + **AtCoder ARC/AGC** + **30× 5-Hr Virtual ICPC / ASC** | `2` Rated Contests/wk + `24h` `+2` Upsolve + `1×5h` Virtual ICPC + `10` Rating+200 problems/wk |

---

## II. The Russian ICPC / `e-maxx.ru` Mandatory Canon

Every topic below must be implemented **from scratch in C++20**, verified with `stress.sh`, and applied on `>= 5` rated problems:

1. **Range Queries & Tree Decompositions:** Segment Tree w/ Lazy Propagation · Persistent Segment Tree · Fenwick (BIT) · **Treap (Cartesian Tree)** · **Heavy-Light Decomposition (HLD)** · **Centroid Decomposition** · Li Chao Tree · Mo's Algorithm · Offline Dynamic Connectivity (DSU Rollback).
2. **Advanced DP & Optimizations:** Bitmask & **SOS DP** · Rerooting Tree DP · **Convex Hull Trick (CHT)** · **Divide-and-Conquer DP Optimization** · Knuth Optimization · **WQS Binary Search (*Alien's Trick*)**.
3. **Flows & Hard Graphs:** **Dinic's Max-Flow / Min-Cut** · **Min-Cost Max-Flow (MCMF)** · **2-SAT** · Bridges, Articulation Points & Block-Cut Trees · Hopcroft-Karp Bipartite Matching · Eulerian Circuits.
4. **Strings, Algebra & Geometry:** **Suffix Automaton (SAM)** · Suffix Array + Kasai LCP · Aho-Corasick · Manacher · **FFT / NTT** · Gaussian Elimination $\bmod p$ · Möbius Inversion & Dirichlet Convolution · **Sprague-Grundy Game Theory** · Convex Hull & Half-Plane Intersection.

---

## III. The 4 Non-Negotiable ITMO / Um_nik Sustainability Laws
1. **The `+200` Sweet Spot:** Filter Codeforces/AtCoder strictly to `[YourRating + 200, YourRating + 400]`. Struggle 60–90m on paper before peeking at *only* the first sentence of the editorial. Never copy editorial code.
2. **The 24-Hour `+2` Upsolve Law:** Within 24 hours of every contest, upsolve at least **2 problems** above your live solve count. Convert every key trick into an inline Mnemonic Medium card (`scripts/gym_mnemonic.py sync`).
3. **Zero Blind Debugging (`stress.sh`):** If you get `WA` and cannot spot the bug in 3 minutes, immediately run [`../04_assignments/stress_kit/stress.sh`](../04_assignments/stress_kit/stress.sh) against an $O(N^2)$ brute-force solver to isolate the minimal counterexample in seconds.
4. **Embrace Rating Variance & Deloads:** A `±150` rating swing is normal noise — track **Upsolves & CSES Completion** as your true KPI. Alternate **Speed Contests** (Div. 2/3) with **Deep Proof Contests** (AtCoder ARC/AGC) and take a 5-day CP deload after every 4th Hell Week.
