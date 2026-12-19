<img src="../../assets/sigils/accademia_causalis.png" align="right" width="84" alt="Accademia Causalis" />

# `SYS-601` — Staff Architecture RFC Template & Quantitative Systems Cards

Every weekly architecture RFC in `SYS-601` MUST contain all 6 mandatory sections below (zero hand-waving):
1. **3-Minute Pretest (Closed-Book):** Write your initial bottlenecks *before* reading Alex Xu / *DDIA*.
2. **Capacity Math (Back-of-the-Envelope):** Peak QPS, read/write ratio, storage/year, network ingress/egress, and **Little's Law** ($L = \lambda W$).
3. **API & Data Model:** Exact idempotency key strategy, partitioning/sharding key, and hot-key mitigation.
4. **Failure-Mode & Chaos Matrix:** What happens on network partition, stale GC-paused leader, disk full, or downstream `p99` spike (`1 - (1 - p)^k`)?
5. **Universal Scalability Law Check:** Identify serialization ($\alpha$) and coherency ($\beta$) bottlenecks.
6. **Observability & Rollback:** Exact SLIs/SLOs, structured alerts, and zero-downtime migration plan.

---

## Core Distributed Systems Invariants (Mnemonic Medium — Auto-Harvested to FSRS)

<!-- Q: Why does checking a ZooKeeper/etcd lease inside a leader's own memory fail to prevent split-brain corruption after a GC pause? -->
<!-- A: A paused leader wakes up believing its lease is still valid and sends a stale write; only a monotonically increasing fencing token verified AT THE STORAGE SERVER prevents corruption. -->

<!-- Q: A root request fans out to k=50 shards each with p99=10ms. What is the probability the root request hits at least one slow shard, and how do you mitigate it? -->
<!-- A: 1 - 0.99^50 ≈ 39.5% tail-latency amplification; mitigate with hedged requests (send secondary request after p95 delay) bounded by a strict retry budget to prevent retry storms. -->

<!-- Q: In the Universal Scalability Law C(N) = N / (1 + α(N-1) + βN(N-1)), what causes throughput to retrograde past peak N*, and what is the formula for N*? -->
<!-- A: Crosstalk/coherency overhead (β, e.g. distributed lock contention or cache invalidation) causes retrograding; peak throughput occurs at N* = sqrt((1 - α) / β). -->

<!-- Q: How do you prevent double-spends and hot-row lock contention in a 50k TPS double-entry payment ledger? -->
<!-- A: Enforce client-generated Idempotency Keys with unique constraints, use append-only double-entry ledger rows, and shard hot merchant settlement accounts into N sub-accounts aggregated asynchronously. -->
