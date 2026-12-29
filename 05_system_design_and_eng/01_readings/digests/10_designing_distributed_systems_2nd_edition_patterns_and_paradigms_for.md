# Reading Guide: Designing Distributed Systems, 2nd Edition Patterns and Paradigms for Scalable, Reliable Systems Using Kubernetes (Brendan Burns)

- **Work:** *Designing Distributed Systems (2nd Ed.)*: Brendan Burns
- **Track / Course:** `SYS-601`
- **Why it is on the list:** Container-native distributed system patterns (Single-Node, Serving & Batch)
- **Format & Scope:** `EPUB` · `79 EPUB spine items` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Building distributed systems from ad-hoc scripts leads to duplicated networking, retry, sharding, and coordination code across every microservice.

---

## 2. Main ideas

1. **Single-Node Patterns:** Sidecar (logging/mTLS), Ambassador (local proxy to sharded backends), and Adapter (normalizing legacy metrics/interfaces).
2. **Serving Patterns:** Replicated load-balanced stateless services, Sharded stateful caches/services, Scatter-Gather fan-out, and Ownership Election (leases/locks).
3. **Batch & Event-Driven Patterns:** Work queues, Event-driven pipelines, and Coordinated Batch (Join/Barrier/MapReduce).

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Sidecar / Ambassador Containers** | Language-agnostic operational reuse (Envoy, telemetry, TLS) without modifying app code. | Extra memory/CPU overhead per pod, localhost hop latency, and lifecycle shutdown ordering bugs. | In-process libraries for ultra-low-latency quant/systems paths. |
| **Scatter-Gather Fan-Out** | Parallelizes search/aggregation across shards for low mean latency. | Amplifies tail latency (p99 is dictated by the slowest shard). | Hedged requests, partial-result deadlines, and shard-pruning routing. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Single-Node Patterns: Sidecar, Ambassador & Adapter
- [ ] **02.** Replicated Stateless Serving & Readiness/Liveness Probes
- [ ] **03.** Sharded Services & Consistent Hashing / Ambassador Routing
- [ ] **04.** Scatter-Gather & Tail-Latency Mitigation
- [ ] **05.** Leader Election, Leases & Distributed Locks
- [ ] **06.** Work Queues, Event-Driven Workflows & Coordinated Batch

---

## 5. Recall questions

<!-- Q: What distinguishes an Ambassador container from an Adapter container? -->
<!-- A: An Ambassador proxies *outbound* communication from the app to external distributed services (e.g., sharded DB routing), whereas an Adapter transforms the app's *output/interface* into a standardized external format (e.g., Prometheus metrics). -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
