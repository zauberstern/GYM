# Summary: Kumar & Singh — System Design on AWS (O’Reilly)

| Field | Value |
|-------|-------|
| **Source** | `prep material/System Design on AWS (Kumar, Singh).pdf` |
| **Pages** | ~1259 |
| **Exam relevance** | Architecture trade-off language for SAP-C02 |
| **Priority** | **P1 selective** |
| **Passes** | Days 36–70 targeted chapters only |

---

## 1. Exam relevance

Teaches **how to think** about large-scale design (trade-offs, CAP, blast radius, storage/DB/cache/LB choices) then maps to AWS services. Pro questions reward this discrimination skill more than trivia.

Foreword emphasizes principle→practice durability as AWS features evolve.

---

## 2. Content map

### Part I — System design foundations (approx.)
| Ch | Theme |
|----|-------|
| 1 | System design trade-offs & guidelines (CAP, consistency, scaling, blast radius) |
| 2 | Data storage / relational patterns |
| 3 | Nonrelational datastore architectures |
| 4 | Caching strategies |
| 5 | Load balancers, API gateways, scaling mechanisms |
| 6 | Network protocols & async communication |
| 7 | Containerization |
| 8 | Architectural designs / patterns |

### Part II — AWS services in depth
- Maps foundation patterns onto AWS building blocks (compute, storage, DB, networking, etc.)

### Part III — Practical system design use cases
- End-to-end designs (Day 0 → Day N product thinking)

---

## 3. High-yield for SAP-C02

- When to choose purpose-built DB vs force RDS
- Cache placement & failure modes
- Blast radius & cell/AZ/Region isolation language
- Sync vs async integration (SQS/SNS/EventBridge/Step Functions mental model)
- Container vs VM vs serverless selection frames (Domain 4)

---

## 4. How to use

| Days | Focus |
|------|-------|
| 36–45 | Ch 1 trade-offs + Ch 4–5 cache/LB ( Domains 2.4–2.5) |
| 46–60 | Ch 2–3 storage/DB for purpose-built questions |
| 61–70 | Ch 7–8 + one use-case chapter for modernization stories |

**Do not** attempt 1259-page full read in 90 days.

---

## 5. Caveats

- Broader than exam scope — stay task-mapped
- Use as reasoning upgrade, not primary fact source (official guide + Sard + Bonso Pro)
