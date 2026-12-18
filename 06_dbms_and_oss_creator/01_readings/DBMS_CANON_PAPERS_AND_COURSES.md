# 📚 DBMS Canon — Scientifically Curated Papers, Books & Lectures

> **Rule:** Never read a paper passively. Before opening any PDF, write 3 questions it must answer. After reading, close it and write a 1-page Feynman summary in `../02_lectures/`.

## Core Textbooks & Local Anchors
1. **Alex Petrov — *Database Internals*** (Storage engines, B-Trees, LSM-Trees, distributed consensus)
2. **Martin Kleppmann — *DDIA*** (Already in `../../05_system_design_and_eng/01_readings/`) — Ch. 3, 7, 8, 9
3. **Google Spanner Paper** (Already in `../../05_system_design_and_eng/01_readings/Spanner- Google’s Globally-Distributed Database.pdf`)
4. **CMU 15-445 (Intro to Database Systems)** & **CMU 15-721 (Advanced Database Systems)** — Andy Pavlo

## Essential Research Papers (Read in Order)

| # | Area | Paper | Core Invariant / Takeaway |
| :-: | :--- | :--- | :--- |
| 1 | **Storage (LSM)** | O'Neil et al. (1996) — *The Log-Structured Merge-Tree* + **WiscKey** (Lu et al., FAST '16) | Separate keys from values to slash write amplification on SSDs |
| 2 | **Storage (Modern Trees)** | **LeanStore** (Leis et al., ICDE '18) / **Bw-Tree** / **Bε-Tree** | Pointer swizzling eliminates buffer-pool hash table overhead |
| 3 | **Recovery** | Mohan et al. (1992) — *ARIES: A Transaction Recovery Method* | Steal/No-Force, Repeating History, Physiological Logging, CLRs |
| 4 | **Concurrency** | Cahill et al. (SIGMOD '08) — *Serializable Isolation for Snapshot Databases* (SSI) | Detect dangerous `rw-antidependency` cycles without 2PL locks |
| 5 | **Execution** | Boncz et al. (CIDR '05) — *MonetDB/X100: Hyper-Pipelining Query Execution* | Vectorized columnar batches fit in L1/L2 cache and unlock SIMD |
| 6 | **Compilation** | Neumann (VLDB '11) — *Efficiently Compiling Efficient Query Plans for Modern Hardware* (HyPer) | Push-based data-centric codegen keeps tuples in CPU registers |
| 7 | **Distributed & DST** | Ongaro & Ousterhout (2014) — *Raft* + **FoundationDB** (SIGMOD '21) — *Testing Distributed Systems w/ Deterministic Simulation* | Single-threaded simulated event loop + seeded PRNG finds 1-in-a-million bugs in seconds |
