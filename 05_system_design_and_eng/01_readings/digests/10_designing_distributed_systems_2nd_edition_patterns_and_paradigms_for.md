# Transformative Digest: Designing Distributed Systems, 2nd Edition Patterns and Paradigms for Scalable, Reliable Systems Using Kubernetes (Brendan Burns)

- **Canonical Work:** *Designing Distributed Systems (2nd Ed.)*: Brendan Burns
- **Track / Course:** `SYS-601`
- **Curricular Role:** Container-native distributed system patterns (Single-Node, Serving & Batch)
- **Format & Scope:** `EPUB` · `79 EPUB spine items` (raw file locally gitignored; never tracked)
- **Public Distribution Notice:** 100% original transformative synthesis & trade-off analysis: zero verbatim excerpts, exercises, or publisher copy.

---

## I. Problem Space (What Breaks Without This)

1. Building distributed systems from ad-hoc scripts leads to duplicated networking, retry, sharding, and coordination code across every microservice.

---

## II. Solution Space (Core Mental Models, Mechanisms & Invariants)

1. **Single-Node Patterns:** Sidecar (logging/mTLS), Ambassador (local proxy to sharded backends), and Adapter (normalizing legacy metrics/interfaces).
2. **Serving Patterns:** Replicated load-balanced stateless services, Sharded stateful caches/services, Scatter-Gather fan-out, and Ownership Election (leases/locks).
3. **Batch & Event-Driven Patterns:** Work queues, Event-driven pipelines, and Coordinated Batch (Join/Barrier/MapReduce).

---

## III. End-to-End Trade-Off Matrix (Pros, Cons, Failure Modes & Alternatives)

| Dimension / Mechanism | Pros (Where It Shines) | Cons & Blind Spots (Where It Fails) | Alternatives / Complements |
| :--- | :--- | :--- | :--- |
| **Sidecar / Ambassador Containers** | Language-agnostic operational reuse (Envoy, telemetry, TLS) without modifying app code. | Extra memory/CPU overhead per pod, localhost hop latency, and lifecycle shutdown ordering bugs. | In-process libraries for ultra-low-latency quant/systems paths. |
| **Scatter-Gather Fan-Out** | Parallelizes search/aggregation across shards for low mean latency. | Amplifies tail latency (p99 is dictated by the slowest shard). | Hedged requests, partial-result deadlines, and shard-pruning routing. |

---

## IV. Non-Verbatim Thematic Mastery Map

*(Pretest-First: Before starting each unit, write 2 falsifiable questions it must answer. Check off only after closed-book Feynman recall.)*

- [ ] **Unit 01 , ** Single-Node Patterns: Sidecar, Ambassador & Adapter
- [ ] **Unit 02 , ** Replicated Stateless Serving & Readiness/Liveness Probes
- [ ] **Unit 03 , ** Sharded Services & Consistent Hashing / Ambassador Routing
- [ ] **Unit 04 , ** Scatter-Gather & Tail-Latency Mitigation
- [ ] **Unit 05 , ** Leader Election, Leases & Distributed Locks
- [ ] **Unit 06 , ** Work Queues, Event-Driven Workflows & Coordinated Batch

---

## V. Adversarial Oral Defense & FSRS Active-Recall Cards

<!-- Q: What distinguishes an Ambassador container from an Adapter container? -->
<!-- A: An Ambassador proxies *outbound* communication from the app to external distributed services (e.g., sharded DB routing), whereas an Adapter transforms the app's *output/interface* into a standardized external format (e.g., Prometheus metrics). -->

---

## VI. Personal Feynman Synthesis & Field Notes
*(Add your own closed-book invariants, production benchmarks, or extra `<!-- Q: ... --><!-- A: ... -->` cards below, then run `make sync`.)*
