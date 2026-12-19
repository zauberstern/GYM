"""
Bespoke, 100% original transformative knowledge catalog for the 9 nuclear-grade Frontier
Systems, Database Internals, Formal Verification, Low-Level Concurrency & ICPC books
across DBS-701, ALG-601/801, and SIL-701. Zero verbatim excerpts, zero shadow-library tags.
"""

from __future__ import annotations

DBMS_CATALOG: list[dict] = [
    {
        "match": "database internals",
        "title": "Database Internals: A Deep-Dive into How Distributed Data Systems Work",
        "authors": "Alex Petrov",
        "course": "DBS-701",
        "role": "Primary engineering blueprint for storage engines (B+Trees, LSM-Trees, Slotted Pages, WAL) & distributed consensus",
        "problem": [
            "Using PostgreSQL or RocksDB as a black box leaves engineers unable to write a real storage engine, diagnose write/space amplification, design crash-safe page layouts, or reason rigorously about distributed consensus and anti-entropy.",
        ],
        "solution": [
            "**Part I — Storage Engine Mechanics:** Master on-disk binary page layouts (slotted pages, overflow pages), B-Tree split/merge + latch crabbing, LSM-Tree MemTables/SSTables/Bloom filters/compaction strategies (Size-Tiered vs. Leveled), and ARIES-style Write-Ahead Logging (WAL).",
            "**Part II — Distributed Systems Internals:** Master failure detectors (Phi Accrual), leader election (Bully/Raft), atomic commitment (2PC/3PC), consensus (Paxos, Raft, Zab), and anti-entropy (Merkle trees, gossip, hinted handoff).",
        ],
        "tradeoffs": [
            ("Size-Tiered (STCS) vs. Leveled Compaction (LCS) in LSM-Trees", "STCS maximizes write throughput with lower write amplification; LCS bounds read and space amplification cleanly.", "STCS suffers severe space amplification (up to 50% disk overhead) and slower point reads; LCS incurs higher background compaction I/O.", "Choose LCS for read/space-sensitive OLTP (RocksDB default) and STCS/Time-Window for append-heavy time-series logs."),
            ("Latch Crabbing (B-Tree) vs. B-Link Trees", "Latch crabbing is conceptually simple and preserves strict B-Tree invariants.", "Holding parent write-latches during splits serializes concurrent traversals at the root.", "B-Link trees (Lehman-Yao, used by PostgreSQL) add high-keys and sibling right-pointers to eliminate parent latch holding."),
        ],
        "units": [
            "On-Disk Binary Formats, Slotted Pages & Buffer Pool Management",
            "B-Trees & B+Trees: Splits, Merges, Latch Crabbing & B-Link Optimization",
            "LSM-Trees: MemTables, SSTables, Compaction & RUM Conjecture Trade-Offs",
            "Write-Ahead Logging (WAL), Steal/Force Policies & ARIES Crash Recovery",
            "Distributed Failure Detection, Gossip & Anti-Entropy (Merkle Trees)",
            "Atomic Broadcast, Paxos, Raft & Distributed Transactions (2PC/Percolator)",
        ],
        "qa": [
            ("State the RUM Conjecture in storage-engine design and its implication for B-Trees vs. LSM-Trees.",
             "You can optimize at most two of Read Overhead, Update (Write) Overhead, and Memory/Space Overhead. B-Trees optimize Read + Space at the cost of random Write overhead; LSM-Trees optimize Write + Space (or Read with Leveled compaction) at the cost of Read/Compaction overhead."),
            ("Why does PostgreSQL use Lehman-Yao B-Link Trees instead of textbook B+Tree latch crabbing?",
             "B-Link trees store a `high-key` and a right-sibling pointer on every page, allowing concurrent readers and writers to release parent latches immediately and 'move right' if a split occurred concurrently—dramatically scaling multi-core concurrency."),
        ],
    },
    {
        "match": "duckdb in action",
        "title": "DuckDB in Action",
        "authors": "Mark Needham, Michael Hunger & Michael Simons",
        "course": "DBS-701",
        "role": "Modern in-process vectorized columnar OLAP engine architecture & single-node analytical supremacy",
        "problem": [
            "Data teams spin up expensive, high-latency distributed Spark/Snowflake clusters for 10GB–500GB analytical datasets that a single modern NVMe/multi-core machine can process 10–100× faster in-process.",
        ],
        "solution": [
            "**Vectorized Columnar Execution + Morsel-Driven Parallelism:** Understand why DuckDB processes cache-resident data chunks (vectors of ~2,048 values) across columnar Parquet/Arrow buffers with SIMD-friendly tight loops and zero network serialization.",
            "**Embedded Lakehouse Ergonomics:** Query Parquet/CSV/JSON/Iceberg directly via SQL, integrate zero-copy with Apache Arrow/Polars/Python, and benchmark your custom `DBS-701` storage/execution engine against DuckDB's vectorized pipeline.",
        ],
        "tradeoffs": [
            ("In-Process Vectorized OLAP (DuckDB) vs. Distributed Cluster (Spark)", "Zero cluster ops, millisecond startup, zero network shuffle, and blistering single-node throughput on datasets up to hundreds of GBs.", "Bounded by single-node RAM/NVMe (even with out-of-core spilling) and single-writer concurrency semantics (not designed for high-concurrency multi-writer OLTP).", "Use DuckDB for local/CI/edge/single-node OLAP; ClickHouse/Snowflake/Spark only when data genuinely exceeds single-machine scale or demands multi-tenant concurrency."),
        ],
        "units": [
            "Columnar Storage, Compression & Vectorized Execution Engines",
            "Morsel-Driven Parallelism & Out-of-Core Spill-to-Disk Mechanics",
            "Zero-Copy Interop: Apache Arrow, Parquet Pushdown & Python/Rust Integration",
            "Analytical SQL Mastery: Window Functions, ASOF Joins & Nested Types",
            "Benchmarking OLAP Engines: DuckDB vs. Row-Oriented OLTP Stores",
        ],
        "qa": [
            ("Why is vectorized execution (~2,048-value column chunks) orders of magnitude faster for OLAP than classic Volcano tuple-at-a-time execution?",
             "Volcano incurs virtual function-call overhead and branch mispredictions on every single row; vectorized execution amortizes dispatch over 2,048 contiguous column values, maximizing L1/L2 CPU cache locality and enabling compiler auto-vectorization (SIMD)."),
        ],
    },
    {
        "match": "rust atomics and locks",
        "title": "Rust Atomics and Locks: Low-Level Concurrency in Practice",
        "authors": "Mara Bos",
        "course": "DBS-701 / SIL-701",
        "role": "Hardware memory models, lock-free algorithms & building synchronization primitives from scratch in Rust",
        "problem": [
            "Writing high-throughput database buffer pools, lock-free queues, or OS kernels in Rust with blind `Ordering::SeqCst` or `Arc<Mutex<T>>` everywhere either destroys multi-core scalability through cache-line bouncing or introduces catastrophic undefined behavior (`unsafe` data races) on weakly ordered ARM64/Apple Silicon hardware.",
        ],
        "solution": [
            "**Hardware-Grounded Memory Ordering:** Master `Relaxed`, `Release`/`Acquire` (happens-before edges), `AcqRel`, and `SeqCst`, plus `compare_exchange` vs. `compare_exchange_weak` (LL/SC spurious failures on ARM).",
            "**Build Primitives From Scratch:** Implement Spinlocks, Channels, Arc (with weak counts), Futex-backed Mutexes/Condvars/RwLocks, and cache-line padded (`#[repr(align(64))]`) counters to eliminate false sharing.",
        ],
        "tradeoffs": [
            ("Lock-Free Atomics vs. Futex-Backed Mutexes", "Lock-free algorithms guarantee system-wide progress and avoid kernel sleep/wake latency on uncontended hot paths.", "Extreme verification complexity (ABA problem, memory reclamation/epoch-based GC) and worse throughput than a clean sharded Mutex under heavy contention due to CAS retry storms.", "Default to sharded `Mutex`/`RwLock` (parking_lot); deploy custom atomics only on profiled hot paths verified under Loom/Miri."),
        ],
        "units": [
            "Rust Concurrency Safety: `Send`, `Sync`, Interior Mutability & `UnsafeCell`",
            "Atomics Operations: Load/Store, Fetch-Modify & CAS Loops",
            "Memory Ordering Physics: Relaxed, Release-Acquire & SeqCst Happens-Before",
            "Building a Spinlock, One-Shot Channel & Reference-Counted `Arc`",
            "CPU Hardware Realities: Cache Coherence (MESI), False Sharing & ARM vs. x86",
            "OS Primitives: Linux `futex`, macOS `ulock`, Mutex, Condvar & RwLock",
        ],
        "qa": [
            ("Why can a buggy `Ordering::Relaxed` lock-free algorithm pass 100% of tests on x86-64 Intel/AMD yet silently corrupt data on Apple Silicon (ARM64)?",
             "x86-64 implements Total Store Ordering (TSO), which hardware-enforces acquire/release semantics on almost all loads/stores; ARM64 is weakly ordered and freely reorders independent loads/stores unless explicit `Acquire`/`Release` memory barriers are emitted."),
            ("What is False Sharing and how do you eliminate it in a multi-threaded Rust database engine?",
             "False Sharing occurs when two threads mutate logically independent variables that happen to reside on the same 64-byte CPU cache line, forcing continuous MESI cache-line invalidation traffic between cores. Eliminate it by padding/aligning hot per-thread atomics with `#[repr(align(64))]`."),
        ],
    },
    {
        "match": "practical tla",
        "title": "Practical TLA+: Planning Driven Development",
        "authors": "Hillel Wayne",
        "course": "DBS-701 / SYS-601",
        "role": "Formal specification & TLC exhaustive model checking for concurrency, Raft & MVCC protocols",
        "problem": [
            "Subtle distributed-systems and concurrency bugs (lost locks, split-brain leader leases, MVCC write skew, livelocks) occur only on 1-in-10,000,000 interleavings that unit tests never hit until production data is corrupted.",
        ],
        "solution": [
            "**Design-Time Exhaustive Model Checking:** Express state machines in PlusCal / TLA+ (`Init`, `Next`, temporal invariants `[]Safety`, liveness `<>Termination` under weak/strong fairness) and run the TLC model checker to explore *every* reachable interleaving before writing Rust/Go implementation code.",
        ],
        "tradeoffs": [
            ("TLA+ Formal Specification Before Coding", "Catches lethal protocol flaws in hours instead of months of production debugging; massive credibility signal at AWS, Datadog, CockroachDB, and Quant shops.", "State-space explosion requires careful abstraction (small symmetry sets of 2–3 nodes); verifies the *design*, not typos in the final Rust implementation.", "Specify the core protocol (Raft election, 2PC, lock manager) in TLA+, then pair with deterministic simulation testing (FoundationDB/MadSim style) in Rust."),
        ],
        "units": [
            "State Machines, Sets, Functions & PlusCal Syntax",
            "Invariants (Safety) vs. Temporal Properties (Liveness & Fairness)",
            "Modeling Concurrency, Message Loss, Duplication & Node Crashes",
            "Taming State-Space Explosion with Symmetry Sets & Abstraction",
            "Capstone Gate: TLA+ Spec for `DBS-701` Raft / MVCC Protocol",
        ],
        "qa": [
            ("Why do you need Fairness assumptions (`WF` / `SF`) in TLA+ to verify Liveness properties, but NOT Safety properties?",
             "A Safety property ('nothing bad ever happens') is violated by a finite bad trace; a Liveness property ('something good eventually happens') can be trivially violated by infinite stuttering (the scheduler never stepping a process) unless Weak or Strong Fairness guarantees enabled actions eventually execute."),
        ],
    },
]

ALG_CATALOG: list[dict] = [
    {
        "match": "competitive programming 4 - book 1",
        "title": "Competitive Programming 4 — Book 1 (The Lower Bound of Programming Contests)",
        "authors": "Steven Halim, Felix Halim & Suhendry Effendy",
        "course": "ALG-601 / ALG-801",
        "role": "Systematic IOI/ICPC core repertoire — linear structures, trees, divide & conquer, DP & core graphs",
        "problem": [
            "Random LeetCode grinding produces brittle pattern-matching: candidates recognize memorized prompts but crumble on unseen ICPC/Codeforces/Quant-OA problems requiring exact asymptotic sizing, Fenwick/Segment Trees, or state-compressed DP.",
        ],
        "solution": [
            "**Complexity-First Classification:** Map problem constraints (`N <= 10^5` → `O(N log N)`, `N <= 20` → `O(2^N)` bitmask DP) immediately to battle-tested templates: Union-Find, Fenwick (BIT), Segment Trees with Lazy Propagation, Complete Search with Pruning, Classic DP, and Graph Traversals (SCC, Articulation Points, MST, Dijkstra/Bellman-Ford/Floyd-Warshall).",
        ],
        "tradeoffs": [
            ("Structured ICPC Compendium (CP4 Book 1) vs. Random Problem Grinding", "Eliminates blind spots systematically across every foundational ICPC topic with verified worst-case bounds.", "High volume; passively reading templates without coding + stress-testing against brute force yields zero contest speed.", "Implement every structure from blank file + verify with `stress_kit/stress.sh` (ASan/UBSan)."),
        ],
        "units": [
            "Asymptotic Sizing, I/O Discipline & Ad-Hoc Implementation Rigor",
            "Non-Linear & Custom Structures: UFDS, Fenwick Tree & Segment Tree",
            "Complete Search, Bitmask Pruning, Divide & Conquer & Binary Search on Answer",
            "Dynamic Programming: Knapsack, LIS, Range DP, Bitmask DP & DAG DP",
            "Graph Foundations: Tarjan SCC, Bridges/Articulation Points, MST & Shortest Paths",
        ],
        "qa": [
            ("When should you choose a Fenwick Tree (Binary Indexed Tree) over a Segment Tree in timed contests?",
             "Choose a Fenwick Tree when you only need point updates and invertible prefix range queries (like sum/XOR)—it is ~10 lines of code with tiny constant factor. Use a Segment Tree for non-invertible range queries (min/max/GCD) or lazy range updates."),
        ],
    },
    {
        "match": "competitive programming 4 - book 2",
        "title": "Competitive Programming 4 — Book 2 (Advanced Topics)",
        "authors": "Steven Halim, Felix Halim & Suhendry Effendy",
        "course": "ALG-801",
        "role": "Grandmaster/ICPC World Finals arsenal — Flows, Number Theory, Stringology, Geometry & NP-Hard",
        "problem": [
            "Reaching Russian/ITMO-caliber algorithmic dominance (Codeforces 2100+ / top quant interviews) requires mastering the 'hard wall' topics that separate standard SWEs from true algorithmic thinkers: Max-Flow/Min-Cut reductions, Suffix Arrays, Computational Geometry, and Game Theory.",
        ],
        "solution": [
            "**Advanced Reductions & Mathematical Machinery:** Master Dinic's Max-Flow & Min-Cost Max-Flow, Sieve/Miller-Rabin/CRT/Combinatorics, KMP/Z-Algorithm/Aho-Corasick/Suffix Automaton, Convex Hull & Line-Sweep Geometry, Sprague-Grundy Nim Games, Heavy-Light Decomposition (HLD), and Meet-in-the-Middle.",
        ],
        "tradeoffs": [
            ("Advanced ICPC Arsenal (CP4 Book 2)", "Unlocks the top 0.5% of contest problems and proves undeniable mathematical maturity.", "Lower direct frequency in routine CRUD engineering interviews compared to Book 1; requires disciplined time-boxing so it doesn't starve `SYS-601` / `CLD-502`.", "Deploy in Season II–III (`ALG-801` Hell Weeks) with strict 25-minute derivation + stress-test discipline."),
        ],
        "units": [
            "Mathematics: Prime Sieves, Modular Inverse, CRT, Matrix Exponentiation & Combinatorics",
            "String Processing: KMP, Rolling Hash, Suffix Arrays, LCP & Aho-Corasick",
            "Computational Geometry: Cross Products, Convex Hull & Line Sweep",
            "Network Flow: Dinic's Algorithm, Bipartite Matching & Min-Cut Reductions",
            "Advanced Trees & Graphs: LCA, Heavy-Light Decomposition (HLD) & Centroid Decomposition",
            "Combinatorial Game Theory (Sprague-Grundy), Meet-in-the-Middle & NP-Hard Pruning",
        ],
        "qa": [
            ("Why is Max-Flow / Min-Cut considered one of the most powerful modeling tools in competitive programming?",
             "By the Max-Flow Min-Cut Theorem, any binary-partitioning optimization with unary assignment costs and pairwise disagreement penalties (e.g., Project Selection / Closure Problem) reduces directly to an `s-t` Min-Cut solvable in polynomial time via Dinic's algorithm."),
        ],
    },
]

SIL_CATALOG: list[dict] = [
    {
        "match": "operating systems three easy pieces",
        "title": "Operating Systems: Three Easy Pieces (OSTEP)",
        "authors": "Remzi H. Arpaci-Dusseau & Andrea C. Arpaci-Dusseau",
        "course": "SIL-701",
        "role": "The modern OS triad (Virtualization, Concurrency, Persistence) paired directly with Tsinghua rCore/xv6",
        "problem": [
            "Engineers treat processes, virtual memory, threads, and filesystems as magic OS abstractions — leading to catastrophic tail-latency spikes from page-cache thrashing, TLB shootdowns, lock convoys, and un-`fsync`ed crash corruption.",
        ],
        "solution": [
            "**Piece 1 — Virtualization:** CPU scheduling (MLFQ, CFS/Stride), Limited Direct Execution (trap/syscall), address translation, multi-level page tables, TLBs, and page replacement (Clock/LRU).",
            "**Piece 2 — Concurrency:** Thread scheduling, hardware atomic locks, condition variables (Mesa semantics — always `while`, never `if`), semaphores, and deadlock prevention.",
            "**Piece 3 — Persistence:** Disk/SSD I/O physics, inode-based filesystems (FFS), crash consistency (`fsck`, Journaling/WAL, Copy-on-Write), and Log-Structured File Systems (LFS).",
        ],
        "tradeoffs": [
            ("Journaling (WAL) vs. Copy-on-Write (CoW) Filesystems", "Journaling (ext4) gives predictable in-place reads and fast crash recovery; CoW (ZFS/Btrfs) enables instant atomic snapshots and end-to-end checksums.", "Data journaling doubles write I/O; CoW suffers write amplification and fragmentation on random small overwrites (like databases).", "Match filesystem to workload and disable double-journaling/CoW where the DBMS already manages WAL."),
        ],
        "units": [
            "CPU Virtualization: Processes, Traps, Syscalls & Scheduling (MLFQ / CFS)",
            "Memory Virtualization: Paging, Multi-Level Page Tables, TLBs & Swapping",
            "Concurrency: Locks, Futexes, Condition Variables & Deadlock Theory",
            "I/O Devices, NVMe/SSD Internals & RAID Trade-Offs",
            "Filesystem Architecture: Inodes, Directories & Fast File System (FFS)",
            "Crash Consistency: `fsync`, Journaling (Ordered vs. Data) & Log-Structured FS",
        ],
        "qa": [
            ("Why must a thread waiting on a Condition Variable ALWAYS re-check its predicate inside a `while` loop rather than an `if` statement?",
             "Under Mesa semantics (POSIX/Rust/C++), another thread can sneak in and invalidate the condition between `signal()` and the woken thread re-acquiring the mutex—plus OS kernels allow spurious wakeups. Always loop with `while (!ready) cond.wait(lock)`."),
            ("Why does calling `write()` on a file NOT guarantee durability after a power loss?",
             "`write()` only copies bytes into the OS kernel's volatile page cache; durability requires calling `fsync()` on the file descriptor AND `fsync()` on the parent directory if the file was newly created or renamed."),
        ],
    },
    {
        "match": "systems performance",
        "title": "Systems Performance: Enterprise and the Cloud (2nd Ed.)",
        "authors": "Brendan Gregg",
        "course": "SIL-701 / SYS-601",
        "role": "Scientific performance engineering — USE Method, Flame Graphs, eBPF & kernel-to-CPU profiling",
        "problem": [
            "Most engineers debug production latency by guessing ('maybe add a cache?' or 'bump the instance size'), wasting weeks and millions in cloud spend while missing the actual CPU stall, lock contention, or disk queue saturation.",
        ],
        "solution": [
            "**Methodical Bottleneck Isolation:** Apply the **USE Method** (Utilization, Saturation, Errors) across every hardware/kernel resource, **Flame Graphs** (on-CPU & off-CPU) to visualize stack latency visually, and **eBPF (`bpftrace` / `perf`)** for zero-overhead live production kernel tracing.",
        ],
        "tradeoffs": [
            ("eBPF / `perf` Sampling Profiling vs. App-Level APM Agents", "Kernel-level visibility down to syscalls, page faults, TCP retransmits, and CPU IPC with <1–2% overhead.", "Requires Linux kernel literacy, symbols/frame-pointers (`-fno-omit-frame-pointer`), and elevated capabilities in containers.", "Use OpenTelemetry for distributed request correlation + `perf`/eBPF Flame Graphs for deep single-node bottleneck kills."),
        ],
        "units": [
            "Performance Methodologies: USE Method, RED Method & Workload Characterization",
            "Observability Tooling: `perf`, Flame Graphs (On-CPU & Off-CPU) & eBPF (`bpftrace`)",
            "CPU Architecture: IPC, Cache Misses, Branch Mispredictions & Scheduler Run-Queue Latency",
            "Memory Subsystem: Page Cache, Swapping, NUMA & Allocator Fragmentation",
            "File Systems, Disk/NVMe Queue Depth & Network Stack (TCP/Socket Buffers)",
        ],
        "qa": [
            ("Explain Brendan Gregg's USE Method and what each letter measures.",
             "For every resource (CPU, memory, disk, NIC, locks), inspect **U**tilization (% time busy or capacity used), **S**aturation (extra queued work waiting to be serviced), and **E**rrors (error event count). It systematically uncovers ~80% of server bottlenecks in minutes."),
            ("What does an Off-CPU Flame Graph reveal that a standard On-CPU Flame Graph completely hides?",
             "On-CPU Flame Graphs only sample threads actively executing instructions; Off-CPU Flame Graphs trace threads blocked waiting on mutexes, disk I/O, or network sockets—exposing lock contention and I/O stalls."),
        ],
    },
    {
        "match": "c++ concurrency in action",
        "title": "C++ Concurrency in Action (2nd Ed.)",
        "authors": "Anthony Williams",
        "course": "SIL-701 / ALG-801",
        "role": "Quant-Dev & HFT gold standard for C++17/20 threads, memory model & lock-free data structures",
        "problem": [
            "Ultra-low-latency trading engines, game engines, and C++ databases demand sub-microsecond multi-threaded coordination where a single data race, ABA bug, or cache-coherency stall silently destroys correctness or p99 latency.",
        ],
        "solution": [
            "**C++ Memory Model Mastery:** Master `std::atomic`, memory ordering (`memory_order_relaxed`, `acquire`/`release`, `seq_cst`), RAII locking (`std::scoped_lock` deadlock avoidance), lock-free stacks/queues, hazard pointers / RCU reclamation, and thread-pool work stealing.",
        ],
        "tradeoffs": [
            ("C++ Lock-Free Queues vs. SPSC Ring Buffers", "General MPMC lock-free queues handle arbitrary producer/consumer topologies.", "Severe ABA hazard, complex safe memory reclamation, and CAS contention overhead.", "In HFT / Quant Dev, architect pipelines around cache-aligned **SPSC (Single-Producer Single-Consumer) Ring Buffers** whenever possible—zero locks, zero CAS, pure Acquire/Release."),
        ],
        "units": [
            "Thread Lifecycle, RAII Guards & Exception-Safe Concurrency",
            "Deadlock Avoidance (`std::scoped_lock`), Condition Variables & Futures",
            "The C++ Memory Model, Happens-Before & Atomic Memory Orders",
            "Designing Lock-Based vs. Lock-Free Concurrent Data Structures",
            "Safe Memory Reclamation (Hazard Pointers / Epoch / Split Ref Counts)",
            "Work-Stealing Thread Pools, Parallel Algorithms & Concurrency Testing (TSan)",
        ],
        "qa": [
            ("What is the ABA problem in lock-free CAS data structures, and how is it prevented?",
             "Thread 1 reads pointer `A` and gets preempted; Thread 2 pops `A`, frees it, allocates a new node at the *same* memory address `A`, and pushes it back. Thread 1's CAS sees `A` and succeeds erroneously, corrupting the structure. Prevent via tagged/versioned pointers (double-width CAS) or Hazard Pointers / Epoch-based reclamation."),
        ],
    },
]
