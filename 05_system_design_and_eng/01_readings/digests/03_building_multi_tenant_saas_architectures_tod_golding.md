# Reading Guide: Building Multi-Tenant SaaS Architectures (Tod Golding)

- **Work:** *Building Multi-Tenant SaaS Architectures*: Tod Golding
- **Track / Course:** `SYS-601`
- **Why it is on the list:** Control-plane / application-plane SaaS isolation & noisy-neighbor architecture
- **Format & Scope:** `PDF` · `486 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Single-tenant deployments destroy unit economics and operational agility as customer counts scale, yet naive shared-database multi-tenancy triggers catastrophic cross-tenant data leaks, noisy-neighbor tail-latency spikes, and compliance rejection by enterprise buyers.

---

## 2. Main ideas

1. **Control Plane vs. Application Plane:** Separate tenant onboarding, identity, billing, metering, and tier management from core business microservices.
2. **Spectrum of Isolation (Silo / Pool / Bridge):** Match tenant tiers to physical vs. logical isolation: dedicated VPC/DB for enterprise regulated tiers, pooled compute + Row-Level Security / scoped IAM credentials for standard tiers.
3. **Tenant-Aware Observability & Throttling:** Propagate signed tenant context (`tenant_id`, `tier`) in every JWT/RPC header to drive per-tenant rate limits, cost attribution, and bulkhead isolation.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Silo Model (Dedicated per Tenant)** | Strongest blast-radius isolation, trivial compliance & per-tenant cost tracking. | High idle infrastructure cost, complex fleet-wide schema migrations, and account/VPC quota limits. | Bridge model (pooled compute + siloed storage) or Pool model. |
| **Pool Model (Shared Compute + DB)** | Highest infrastructure margin, instant onboarding, single deployment pipeline. | Noisy-neighbor contention; one missing WHERE tenant_id clause causes a severe breach. | PostgreSQL RLS + token-vended IAM session policies + cell-based sharding. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** SaaS Mental Model: Control Plane vs. Application Plane
- [ ] **02.** Tenant Isolation Models: Silo, Pool & Bridge Trade-Offs
- [ ] **03.** Tenant Onboarding, Identity Federation & Context Propagation
- [ ] **04.** Multi-Tenant Storage Partitioning & Row-Level Security
- [ ] **05.** Noisy-Neighbor Mitigation, Tiered Throttling & Cell Architectures
- [ ] **06.** Tenant-Aware Metering, Cost-Per-Tenant FinOps & Deployment Pipelines

---

## 5. Recall questions

<!-- Q: Why must tenant identity be derived from a cryptographically verified token rather than a client-supplied request parameter? -->
<!-- A: Trusting a client-supplied tenant_id allows trivial horizontal privilege escalation (IDOR). Binding tenant_id inside a signed JWT/IAM session policy and enforcing it in middleware/RLS makes cross-tenant access structurally impossible. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
