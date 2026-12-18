# Summary: Official AWS CSA Associate Exam Guide (SAA-C03)

| Field | Value |
|-------|-------|
| **Source** | `prep material/AWS CSA Associate Exam Guide.pdf` |
| **Pages** | ~23 |
| **Exam relevance** | SAA-C03 foundation for SAP-C02 |
| **Priority** | **P0** (Phase 1) |
| **Passes** | Day 1–2; Gate A review |

---

## 1. Exam relevance

Defines Associate-level expectations you must **internalize before Pro**. Pro scenarios assume you already discriminate SAA services/patterns correctly under time pressure.

---

## 2. Content map (SAA-C03 domains)

Typical Associate domain structure (confirm in your PDF copy):

| Domain theme | Focus |
|--------------|--------|
| Secure architectures | IAM, encryption, network controls, secure apps |
| Resilient architectures | HA, decoupling, Multi-AZ, backups |
| High-performing architectures | Storage, compute, DB, networking, ingestion |
| Cost-optimized architectures | Cost-aware compute/storage/DB/network choices |

### Exam mechanics (Associate)
- Scaled scoring; Associate pass historically **720**/1000 (confirm in guide)
- Scenario MCQ / multi-response style similar in spirit to Pro but shorter scenarios

### Core knowledge clusters to master in Phase 1
- VPC: subnets, route tables, IGW, NAT, SG vs NACL, VPC endpoints
- Compute: EC2 families, ASG, ALB/NLB/GLB roles, Lambda basics
- Storage: S3 classes, lifecycle, EBS vs EFS vs FSx
- Databases: RDS Multi-AZ vs read replicas, Aurora, DynamoDB basics
- Identity: users/roles/policies, federation intro
- Edge: CloudFront, Route 53 routing policies
- Ops: CloudWatch, CloudTrail, Config basics
- Cost: RI/SP/Spot, S3 tiering, data transfer awareness

---

## 3. High-yield for SAP-C02 later

Associate fluency frees Pro study time for **enterprise** patterns (Organizations, TGW, hybrid, migration waves). Gaps here show up as “I don’t know the service” misses on Pro mocks.

---

## 4. How to use

| Days | Action |
|------|--------|
| 1–2 | Skim full guide; list unknown services |
| 3–35 | After each Bonso/Wilkins block, tick matching Associate tasks |
| Gate A | Closed-book domain self-test from this guide |

---

## 5. Caveats

- Completing this guide alone does **not** equal SAA readiness — pair with Bonso + timed practice + labs
- Do not skip Associate even if rushing to Pro (profile A risk)
