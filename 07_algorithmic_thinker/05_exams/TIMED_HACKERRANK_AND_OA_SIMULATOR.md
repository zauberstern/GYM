# ⏱️ Timed HackerRank SWE & Staff Coding Exam Simulator

## Simulation Modes
1. **HackerRank SWE Online Assessment (OA) Mode:** `3` unseen problems (1 Medium, 1 Medium-Hard, 1 Hard) in **`90 minutes`**. No autocomplete, no external search, clean complexity analysis.
2. **Live Staff Coding Mode:** `1` ambiguous real-world problem in **`45 minutes`** with Jarvis interrupting to change constraints mid-way (e.g., *"Now it doesn't fit in RAM — stream it"* or *"Make it thread-safe"*).

## Go / No-Go Readiness Gate
- **Pass Bar:** `>= 2.5 / 3` problems passing `100%` of hidden test cases across **4 consecutive timed 90-min OAs**, with zero silly off-by-one bugs.

| Exam # | Date | Mode | Problems Solved (Full Pass) | Time Used | Bottleneck / Bug Class | Gate Passed? |
| :-: | :--- | :--- | :---: | :---: | :--- | :---: |
| 1 | `YYYY-MM-DD` | `HackerRank 90m` | `— / 3` | `—m` | — | `NO` |
| 2 | `YYYY-MM-DD` | `Staff Live 45m` | `— / 1` | `—m` | — | `NO` |

---

## Mode 3: `ALG-801` Russian / ICPC Hard-Wall Boss Exam (*CP4 Book 2*)
- **Format:** `3` unseen Codeforces Div. 1 / ICPC Regional problems in **`180 minutes`**: (1) Dinic Max-Flow / Min-Cut reduction, (2) Suffix Array / Aho-Corasick Stringology, (3) Heavy-Light Decomposition / Centroid or Computational Geometry.
- **Verification Gate:** Every solution must pass `04_assignments/stress_kit/stress.sh` (1,000 randomized tests vs. brute force under `-fsanitize=address,undefined`) with zero UB and zero TLE.
