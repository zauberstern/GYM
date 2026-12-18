# Summary: Sard & Wadia — AWS CSA Professional Exam Guide (SAP-C02)

| Field | Value |
|-------|-------|
| **Source** | `prep material/Sard, Wadia - AWS CSA Professional Exam Guide (SAP-C02).epub` |
| **Authors** | Patrick Sard, Yohan Wadia (Packt, 2024) |
| **Exam relevance** | **Primary SAP-C02 textbook** |
| **Priority** | **P0** |
| **Passes** | Days 36–70 one full pass; Days 71–85 targeted re-reads of weak chapters |

---

## 1. Exam relevance

Best structural match in your library to **SAP-C02’s four domains**. Chapters align cleanly with official task themes (auth, networking, multi-account, cost, then new-solution design, continuous improvement, migration).

Includes online practice resources (Chapter 21) — use if your purchase entitlements allow.

---

## 2. Full content map

### Front matter
- Preface, who it’s for, how to use, SAP Pro Nov 2022 release notes, online practice, conventions

### Domain 1 — Organizational complexity (~Ch 1–4)

| Ch | Title | Topics |
|----|-------|--------|
| 1 | Authentication & access for complex orgs | IAM users/groups/roles/policies; MFA; permissions boundaries; SCPs; ACLs; session policies; RBAC vs ABAC; cross-account trust; RAM; federation; Directory Service (Simple AD, AD Connector, Managed Microsoft AD) |
| 2 | Networks for complex orgs | Site-to-Site VPN, CloudHub, software VPN; Direct Connect (dedicated/hosted/hosted VIF); Storage Gateway family; VPC endpoints (interface/gateway/GWLB); Transit Gateway & routing |
| 3 | Multi-account AWS environment | Isolation & billing; Organizations/OU patterns; Control Tower themes; shared services |
| 4 | Cost optimization (org visibility) | Cost tools, purchasing strategy at org scale, tagging/chargeback themes |

### Domain 2 — New solutions (~Ch 5–10)

| Ch | Title | Topics |
|----|-------|--------|
| 5 | Security requirements & controls | Encryption, network controls, managed security services, least privilege design |
| 6 | Reliability requirements | Multi-AZ/Region, decoupling, failure design |
| 7 | Business continuity | RTO/RPO → DR patterns, backup, failover testing |
| 8 | Performance objectives | Caching, storage/compute/DB selection, elasticity |
| 9 | Deployment strategy | IaC, CI/CD, rollback, managed services adoption |
| 10 | Cost efficiency for new solutions | Pricing models, data transfer, rightsizing |

### Domain 3 — Continuous improvement (~Ch 11–16)

| Ch | Title | Topics |
|----|-------|--------|
| 11 | Operational excellence | Monitoring, automation, runbooks, deployment process improvement |
| 12 | Improving reliability | Hardening existing architectures |
| 13 | Improving performance | Tuning, global acceleration, metrics-driven changes |
| 14 | Improving security | Secrets, Config, patching, audit |
| 15 | Improving deployment | Blue/green, canary, pipeline maturity |
| 16 | Cost optimization opportunities | Existing workload waste elimination |

### Domain 4 — Migration & modernization (~Ch 17–20)

| Ch | Title | Topics |
|----|-------|--------|
| 17 | Selecting workloads & processes to migrate | Assessment, wave planning, migration best practices |
| 18 | Migration tools & services | Discovery, server/data/DB migration tooling patterns |
| 19 | New architecture for existing workloads | Re-architect targets on AWS |
| 20 | Modernization & enhancements | Containers, serverless, managed data/analytics paths |

### Closing
- **Ch 21** Accessing online practice resources

---

## 3. High-yield concepts for SAP-C02

- Cross-account access: trust policies vs resource policies vs RAM vs SSO
- Hybrid connectivity decision tree: VPN vs DX vs DX + VPN backup
- TGW vs peering vs PrivateLink (transitive routing)
- SCP vs IAM vs permissions boundary
- DR strategy selection from RTO/RPO + budget
- Migration: assess → wave → tool → cutover risk → modernize

---

## 4. How to use (90-day)

| Days | Cadence |
|------|---------|
| 36–42 | Ch 1–4 + labs (multi-account, TGW, IAM) |
| 43–52 | Ch 5–10 + DR/perf labs |
| 53–62 | Ch 11–16 + improvement scenarios |
| 63–70 | Ch 17–20 + migration worksheet |
| After each chapter | 15–25 interleaved practice Qs + decision rules |

**Do not** binge-read all 20 chapters without retrieval — testing effect evidence favors chapter → test → next.

---

## 5. Caveats

- Still read **official exam guide** in parallel (source of truth for weights)
- Online practice entitlement depends on purchase; if unavailable, use Tutorials Dojo C02 mocks
- Service UI screenshots age; validate against current AWS docs for exam week
