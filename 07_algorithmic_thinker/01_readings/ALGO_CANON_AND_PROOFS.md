# 📖 Algorithmic Thinker — Core Readings & Proof Canon

## Local Books Already in Your Library (`05_system_design_and_eng/01_readings/`)
- **Marcello La Rocca** — *Advanced Algorithms and Data Structures* (Probabilistic structures, spatial trees, cache-aware DS)
- **Aziz, Lee, Prakash** — *Elements of Programming Interviews in Python* (High-signal interview calibration)

## Essential Theory & Lecture Series
1. **MIT 6.006 (Introduction to Algorithms)** & **MIT 6.046 (Design and Analysis of Algorithms)** — Amortized analysis, hashing, DP, network flow, randomized algorithms.
2. **Kleinberg & Tardos — *Algorithm Design*** — Best book in existence for *how* to recognize greedy exchange arguments, divide-and-conquer, and NP-reductions.
3. **Antti Laaksonen — *Competitive Programmer's Handbook*** (Free PDF) — Crisp, implementation-first reference for HackerRank/ICPC speed.

## The 4-Step Proof-Before-Code Protocol
Before typing a single line of code on any recitation problem:
1. **Constraint Budget:** Check `N` (`10^5` → `O(N log N)`, `10^3` → `O(N^2)`, `20` → `O(2^N)` bitmask).
2. **Invariant Statement:** Write 1 sentence defining what stays true after every loop iteration or recursive call.
3. **Adversarial Edge Cases:** Empty input, `N=1`, duplicates, negative numbers, integer overflow, disconnected graph.
4. **Dry-Run Trace:** Trace 1 small tricky example by hand *before* hitting Run.
