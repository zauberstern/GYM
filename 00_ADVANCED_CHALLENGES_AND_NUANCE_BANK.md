# Advanced Challenges & Nuance Bank (All 11 Credit Tracks)

> **Purpose:** Standard coursework teaches the happy path. Top-0.1% engineers, researchers, and quantitative practitioners are distinguished by how they handle second-order failure modes, hardware realities, adversarial inputs, and subtle trade-offs. Every challenge below is a mandatory depth extension inside its corresponding track.

---

## 1. `SYS-601`: Distributed Systems & Production Engineering

### Challenge SYS-ADV-01: Metastable Failure & Retry-Storm Recovery
- **Problem Space:** In real distributed systems (Bronson et al., HotOS '21), a transient trigger (a 10-second network blip or GC pause) can push a cluster into a **metastable failed state** where retries keep utilization pinned at 100% long after the original trigger disappears.
- **Task:** Build a local client-server load generator (`2,000 QPS`), inject a 10-second downstream slowdown, prove that naive retries leave the service permanently deadlocked after recovery, and then eliminate metastability using **adaptive concurrency limiting (AIMD / Vegas)**, **token-bucket retry budgets (max 10% retry overhead)**, and **priority load shedding**.
- **Nuance & Trade-Offs:** Aggressive timeouts protect caller threads but shorten the window before retries multiply load; hedged requests cut p99 latency during healthy operation yet catastrophically amplify CPU load during cluster-wide saturation unless gated by a strict hedging budget.

<!-- Q: What defines a metastable failure in a distributed system, and why does removing the initial trigger fail to restore service? -->
<!-- A: A metastable failure occurs when an initial overload trigger shifts the system into a self-sustaining high-load equilibrium (typically driven by retry amplification, cache-miss cascades, or lock-queue thrashing) where the sustaining feedback loop keeps latency above timeout thresholds even after external traffic returns to normal. -->

---

## 2. `DBS-701`: Database Internals & Flagship Rust DBMS

### Challenge DBS-ADV-01: `fsyncgate` & Torn-Page Recovery Invariants
- **Problem Space:** On Linux, if `fsync()` fails with `EIO`, the kernel historically marks the dirty page clean and discards it from the page cache, causing a second `fsync()` to falsely return `0` (success) while data is lost (the PostgreSQL *fsyncgate* incident).
- **Task:** Model both torn 4KB/8KB page writes and `fsync` EIO faults inside your Rust DST simulated storage trait. Prove that your engine panics safely (crash-only) on `fsync` error rather than advancing the checkpoint LSN, and recovers cleanly via CRC32C checksums + WAL full-page images.

### Challenge DBS-ADV-02: Zipfian L0 Write-Stall & Predicate-Lock Phantom SSI
- **Problem Space:** Uniform YCSB benchmarks hide the two deadliest real-world DBMS bugs: (1) L0-to-L1 compaction write stalls under heavy Zipfian (`theta = 0.99`) hot-key skew, and (2) phantom write-skew anomalies that bypass row-level SSI because the conflicting row did not yet exist when the range scan executed.
- **Task:** Implement rate-limited background compaction and SIREAD gap/predicate locks on range scans, then verify `0` write-skew anomalies under an adversarial Elle range-insert workload.

<!-- Q: Why can row-level Serializable Snapshot Isolation (SSI) still allow phantom write-skew anomalies on range queries? -->
<!-- A: If Transaction 1 executes `SELECT COUNT(*) WHERE dept = 'eng'` and inserts a row, while Transaction 2 concurrently inserts a *new* row matching `dept = 'eng'`, row-level SIREAD locks miss the newly inserted tuple because it did not exist during T1's scan. Preventing this requires index-range / predicate SIREAD locks. -->

---

## 3. `CLD-502`: AWS Solutions Architect (`SAA-C03` -> `SAP-C02`)

### Challenge CLD-ADV-01: Multi-Account Transitive Inspection & Zero Double-NAT FinOps
- **Problem Space:** Enterprise AWS landing zones routinely burn `$15k to $40k/month` on avoidable NAT Gateway data-processing charges and cross-AZ data transfer, or silently drop packets due to asymmetric routing through centralized inspection VPCs.
- **Task:** Author a Terraform/CDK architecture spanning 4 accounts (`Network`, `Security`, `Shared`, `Prod`) using AWS Transit Gateway with Appliance Mode enabled (solving asymmetric return flows), centralized AWS Network Firewall, and S3/DynamoDB Gateway Endpoints + PrivateLink Interface Endpoints with exact monthly per-GB cost math.

### Challenge CLD-ADV-02: Partial-AZ Gray-Failure & DNS TTL Traps
- **Problem Space:** Standard Route 53 failover relies on DNS TTL expiration and fails slowly during partial AZ brownouts where health checks still return HTTP 200 while database p99 latency spikes to 8 seconds.
- **Task:** Design and defend an architecture using **AWS Route 53 Application Recovery Controller (ARC) Zonal Shift** and **AWS Global Accelerator** (static Anycast IPs bypassing client DNS caching) with explicit RTO/RPO and cost trade-offs.

<!-- Q: Why is enabling Transit Gateway Appliance Mode mandatory when routing cross-AZ traffic through a stateful inspection firewall VPC? -->
<!-- A: Without Appliance Mode, TGW preserves AZ affinity on return packets, causing outbound traffic to traverse Firewall AZ-A while return traffic lands on Firewall AZ-B, which lacks the TCP state entry and drops the connection. Appliance Mode pins the entire flow to a single inspection AZ. -->

---

## 4. `ALG-601` / `ALG-801`: Algorithmic Thinker & ICPC Gauntlet

### Challenge ALG-ADV-01: Cache-Oblivious & Eytzinger Layout Benchmark
- **Problem Space:** Textbook Big-O treats RAM as uniform-cost (`O(1)`). On modern CPUs, an L3 cache miss costs ~200 cycles, so a cache-friendly `O(log N)` layout beats a pointer-chasing BST or naive binary search by 3x to 5x.
- **Task:** Implement an **Eytzinger (BFS-ordered) array binary search** with software prefetching (`__builtin_prefetch`) in C++20 and benchmark throughput and LLC cache misses against `std::lower_bound` on `10^7` sorted 64-bit integers.

### Challenge ALG-ADV-02: Adversarial Anti-Hash Killer Construction
- **Problem Space:** Deterministic polynomial rolling hashes (fixed base/mod) and standard `std::unordered_map` hash functions can be forced into `O(N^2)` worst-case time by adversarial inputs (Thue-Morse collision sequences or prime-bucket attacks), turning an `O(N)` solution into TLE or a production HashDoS outage.
- **Task:** Construct an explicit collision input that degrades `std::unordered_map<long long, int>` to `O(N^2)` on `N = 10^5` inserts, measure the slowdown, and harden both hash maps (custom `splitmix64` seeded by monotonic clock) and string hashing (randomized double-mod).

<!-- Q: Why is an Eytzinger (BFS-ordered) array layout dramatically faster than standard sorted-array binary search for large arrays? -->
<!-- A: The top levels of the implicit binary search tree sit contiguously at the start of the array, staying permanently hot in L1/L2 CPU cache, while child indices `2i` and `2i+1` sit adjacent on the same cache line and can be prefetched deterministically. -->

---

## 5. `GER-402`: Deutsch Excellence (`A2 -> C2 GDS`)

### Challenge GER-ADV-01: Four-Register Precision Matrix
- **Problem Space:** Most advanced learners speak in one flat textbook register, sounding either overly stiff in casual settings or awkwardly blunt in executive Frankfurt negotiations.
- **Task:** Take one technical disagreement (delaying a production database migration due to unresolved SSI write-skew risk) and deliver it cleanly in **four distinct registers**:
  1. Collegial engineering stand-up (natural *Modalpartikeln*: `halt`, `doch`, `eben`, `mal`).
  2. Diplomatic *Sie* boardroom escalation (*Konjunktiv II* hedging and *Passiversatzformen*).
  3. Neutral journalistic summary (*Konjunktiv I* indirect speech, zero editorializing).
  4. Dry, polite Schopenhauerian commentary (*Feuilleton* essay style, 300 words, audited against Duden comma and nominalization norms).

### Challenge GER-ADV-02: Real-Time *Nominalstil* to *Verbalstil* Decompression
- **Task:** Take 10 dense German legal/financial sentences heavy in left-branching participial attributes (*Linksattribute*) and convert them orally in under 60 seconds into clear, idiomatic spoken executive German without dropping a single legal caveat.

<!-- Q: How do German modal particles (`doch`, `ja`, `wohl`, `halt`) alter meaning without changing propositional truth? -->
<!-- A: They encode the speaker's pragmatic stance and shared-knowledge assumptions: `ja` signals assumed shared knowledge, `doch` gently contradicts or reminds the listener, `wohl` expresses epistemic probability/hedging, and `halt`/`eben` mark pragmatic resignation to an unchangeable fact. -->

---

## 6. `FIN-501` & `FIN-501b`: Institutional Financial Modeling & CFA

### Challenge FIN-ADV-01: Discrete-Hedging P&L Attribution & Tail-Risk Bleed (Taleb / Rouah)
- **Problem Space:** Continuous-time Black-Scholes assumes frictionless continuous rebalancing and Gaussian returns. Real desks lose money to discrete hedging variance, bid-ask transaction costs (Leland adjustment), and volatility-of-volatility (Vanna/Volga) during gap openings.
- **Task:** Extend Model `02` in `excel-portfolio/` to simulate daily vs. hourly delta hedging across a jump-diffusion path, decomposing realized P&L into Gamma, Theta, Vega, and discrete-rebalancing slippage.

### Challenge FIN-ADV-02: Multi-Period Brinson-Fachler + Karnosky-Singer FX Attribution (Carl R. Bacon)
- **Task:** Build a live, blank-sheet institutional attribution tab reconciling 12 monthly periods of active equity + FX returns using **Brinson-Fachler**, **Carino multi-period linking**, and **Karnosky-Singer** currency forward-premium decomposition with `0.00 bps` unexplained residual.

<!-- Q: Why does Karnosky-Singer multi-currency attribution subtract the local risk-free rate (or use forward FX premiums) when measuring currency return? -->
<!-- A: Because currency forward rates embed interest-rate differentials (covered interest parity); evaluating spot FX changes without adjusting for the interest-rate differential wrongly credits high-yielding currencies for carry that was already priced into the forward hedge. -->

---

## 7. `MUS-101`: Piano Motor Consolidation

### Challenge MUS-ADV-01: Polyphonic Voice Dominance & Metric Independence
- **Task:** Perform a 2-voice baroque piece (e.g., Bach *Minuet* or *Invention No. 1*) in one unedited take: play Pass 1 bringing out the right-hand melody (`mf`) over a soft left hand (`p`), then immediately on Pass 2 invert dominance (`LH mf` over `RH p`) without losing rhythmic steadiness or collapsing wrist ergonomics.

---

## 8. `SIL-701`: OS Kernels, Compilers, Perf & Lock-Free C++20

### Challenge SIL-ADV-01: ABA Exploitation & Epoch-Based Safe Memory Reclamation (ARM64)
- **Problem Space:** Freeing a popped node in a lock-free stack while another thread holds a stale pointer causes use-after-free crashes or silent ABA corruption.
- **Task:** Reproduce an explicit ABA failure in a naive C++20 lock-free Treiber stack, then fix it with **Epoch-Based Reclamation (EBR)** or **Hazard Pointers**, proving `0` leaks and `0` races under AddressSanitizer and ThreadSanitizer on ARM64.

### Challenge SIL-ADV-02: Compiler Alias-Analysis & Undefined Behavior Audit
- **Task:** In your `minidecaf` / SSA optimizer, document and test how unsound pointer-aliasing or signed-integer-overflow assumptions can silently delete defensive bounds checks, and verify your optimization passes preserve exact observable semantics on all corner cases.

---

## 9. `THY-801`: Complexity, Cryptography, Game Theory & Quantum

### Challenge THY-ADV-01: Frozen-Heart Fiat-Shamir Forgery & Patch
- **Problem Space:** Real production zero-knowledge libraries suffered critical soundness breaks ("Frozen Heart") by hashing only the prover's commitment `R` while omitting the public statement `Y` in the Fiat-Shamir transcript.
- **Task:** In your Rust Schnorr ZK PoC, implement the flawed transcript, write an automated exploit test that forges a valid proof without knowing the secret witness `x`, and then patch the transcript with domain separation + full public-input binding so the exploit fails cleanly.

### Challenge THY-ADV-02: Bidding-Ring Collusion & Mechanism Impossibility
- **Task:** Formally demonstrate a concrete bidding-ring coalition attack against a second-price (Vickrey) auction and prove why no individually rational, budget-balanced, incentive-compatible mechanism guarantees efficient bilateral trade (Myerson-Satterthwaite).

---

## 10. `QNT-801`: Stochastic Calculus, ML Theory, Diffusion & Deep RL

### Challenge QNT-ADV-01: Combinatorially Purged CV & Deflated Sharpe Ratio (López de Prado)
- **Problem Space:** Testing 50 parameter variants on financial time series virtually guarantees finding a spurious `Sharpe > 2.0` strategy purely from multiple-testing bias and overlapping-label leakage.
- **Task:** Implement **Combinatorially Purged Cross-Validation (CPCV)** with embargo windows and compute the **Deflated Sharpe Ratio (DSR)** adjusting for trial count, skewness, and kurtosis to reject false-positive strategies statistically.

### Challenge QNT-ADV-02: Plasticity Loss & Dormant-Neuron Recovery in Deep RL
- **Task:** Reproduce catastrophic plasticity loss on a non-stationary RL benchmark, measure the fraction of dormant neurons across training steps, and demonstrate empirical recovery via periodic shrink-and-perturb or dormant-ratio minimization (*DrM*).

---

## 11. `PHD-901`: Direct-PhD Research & Peer Review

### Challenge PHD-ADV-01: Adversarial Failure-Boundary & Threats-to-Validity Audit
- **Task:** Before submitting any preprint or benchmark report, write an adversarial **Failure-Boundary Section** that explicitly identifies the workload regimes, hardware profiles, and adversarial inputs where your system underperforms baseline systems (SQLite, RocksDB, DuckDB, or reference models), backed by reproducible counter-benchmarks.
