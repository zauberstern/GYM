# Reading Guide: Release It - Design and Deploy Production-Ready Software (Michael T. Nygard)

- **Work:** *Release It!: Design and Deploy Production-Ready Software (2nd Ed.)*: Michael T. Nygard
- **Track / Course:** `SYS-601`
- **Why it is on the list:** Production survivability, cascading-failure anatomy & stability patterns
- **Format & Scope:** `PDF` · `366 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Systems that pass 100% of unit and staging tests still collapse in production when an upstream dependency slows from 20ms to 30s: exhausting thread pools, triggering retry storms, and cascading across every healthy service in the fleet.

---

## 2. Main ideas

1. **Stability Antipattern Forensics:** Recognize Integration Points, Chain Reactions, Cascading Failures, Blocked Threads, Unbounded Result Sets, and SLA Inversion *before* they page you at 3 AM.
2. **Hardened Stability Patterns:** Enforce explicit timeouts on every socket/RPC, Circuit Breakers (Closed → Open → Half-Open), Bulkheads (isolated thread/connection pools per dependency), Shed Load (fast-fail 503 with `Retry-After`), Backpressure, and Chaos Engineering.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Circuit Breakers + Aggressive Timeouts** | Prevents slow downstream dependencies from draining upstream worker pools and stops cascading outages. | Poorly tuned thresholds can trip prematurely on normal traffic bursts or hide partial degradations if fallback paths are untested. | Combine adaptive concurrency limits (Little's Law / Vegas) with jittered exponential backoff and synthetic canary probes. |
| **Bulkhead Isolation (Separate Pools per Dependency)** | Contains failure of a low-priority dependency (e.g., recommendations) so checkout stays 100% online. | Reduces global pool utilization efficiency compared to a single shared pool. | Mandatory for established revenue paths; optional for non-critical background batch workers. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Anatomy of Production Outages & Stability Antipatterns
- [ ] **02.** Integration Points, Blocked Threads & Cascading Failures
- [ ] **03.** Stability Patterns: Timeouts, Circuit Breakers & Bulkheads
- [ ] **04.** Steady State, Fail Fast, Handshaking & Load Shedding
- [ ] **05.** Capacity Planning, Pool Sizing & Queueing Theory Under Load
- [ ] **06.** Zero-Downtime Releases, Feature Flags & Production Telemetry

---

## 5. Recall questions

<!-- Q: Why can adding naive automatic retries to a failing microservice turn a minor slowdown into a total fleet outage? -->
<!-- A: When a downstream service is already overloaded, naive immediate retries multiply incoming QPS by 3–5× (a retry storm), pinning CPU/connections at 100% even after the original spike passes. Mitigate with retry budgets, exponential backoff + full jitter, and circuit breakers. -->

<!-- Q: What is SLA Inversion and how do Bulkheads + Fallbacks break it? -->
<!-- A: SLA Inversion occurs when a critical service synchronously depends on a less-reliable service, making its effective availability the *product* of all downstream SLAs (`0.999 * 0.99 = 0.989`). Isolate non-critical calls in bounded Bulkheads with degraded static/cached fallbacks. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
