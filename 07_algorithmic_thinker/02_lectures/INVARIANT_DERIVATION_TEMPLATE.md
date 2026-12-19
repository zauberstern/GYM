<img src="../../assets/sigils/accademia_euclidea.jpg" align="right" width="84" alt="Accademia Euclidea" />

# `ALG-601` — Day-1 Placement Diagnostic & Proof-Before-Code Invariant Template

## Day-1 Rating Calibration (Establish Your True `+200` Baseline)
Before starting Week 1 drills, sit a **90-minute closed-book placement diagnostic** on Codeforces (`1` × `1400`, `1` × `1700`, `1` × `2000`):
- **Solved `1/3`:** Start Phase I at **`1500–1600`** band + CSES Introductory/Sorting.
- **Solved `2/3`:** Start Phase I at **`1800–1900`** band + ITMO EDU Segment Trees/DSU.
- **Solved `3/3`:** Fast-track straight into **`ALG-801` (`2100+` band)** + `stress.sh` + AtCoder ARC!

## Mandatory Proof-Before-Code Header (Top of Every Solution)
```text
// Constraint: N <= 2e5 -> Target O(N log N)
// Invariant : After iteration i, dp[i] holds the optimal cost over prefix [0..i]
// Edge Cases: N=1, all-equal, negative overflow (use int64), disconnected components
```

---

## Core Algorithmic Invariants (Mnemonic Medium — Auto-Harvested to FSRS)

<!-- Q: Why does dynamic array resizing achieve O(1) amortized cost when halving at 1/4 capacity, but degrades to Theta(N) thrashing when halving at 1/2 capacity? -->
<!-- A: At 1/2 capacity, alternating push/pop at the boundary triggers O(N) reallocation every step; halving at 1/4 ensures at least N/4 operations occur between any two resizes, paying for the copy via potential Phi = |2*size - cap|. -->

<!-- Q: What is the exact I/O complexity of External-Memory k-Way Merge Sort for dataset size N, RAM M, and disk block size B? -->
<!-- A: Theta((N / B) * log_{M/B}(N / B)) block I/Os, achieved by creating N/M sorted runs and merging M/B - 1 runs per pass. -->

<!-- Q: What are the optimal bit-array size m and hash count k for a Bloom filter storing n keys with false-positive rate p? -->
<!-- A: m = -(n * ln(p)) / (ln 2)^2 bits (~10 bits/key for 1% FP) and k = (m / n) * ln 2 (~7 hashes for 1% FP). -->

<!-- Q: Why does enumerating all bushy SQL join trees over n tables take O(3^n) in Selinger DP vs O(n * 2^n) for left-deep trees? -->
<!-- A: Bushy DP iterates over every non-empty proper subset S' of each subset S (sum of C(n,k)*2^k = 3^n), whereas left-deep DP only appends one of n single tables to each of the 2^n subsets. -->
