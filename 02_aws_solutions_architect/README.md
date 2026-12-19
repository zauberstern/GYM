<img src="../assets/sigils/accademia_aetheria.jpg" align="right" width="92" alt="Citadella Nubium" />

# ☁️ Track 2: AWS Certified Solutions Architect (`SAA-C03` / `SAP-C02`)

90-day, evidence-based path from **zero AWS certs** to **SAP-C02** near-ceiling readiness (`~18–25 hrs/week`).

- **Target Exam Cadence:** `Day 40 (SAA-C03)` → `Day 90 (SAP-C02)` (Priority #2 ASAP Sprint)
- **Target Practice Exam Benchmark:** `>= 800 / 1000` (80%+) on `SAA-C03` and **Gate C** (`>= 90%` on two consecutive quality timed mocks) for `SAP-C02`.

---

## 5-Stage Mastery Architecture

| Stage | Location | Purpose |
| :--- | :--- | :--- |
| **1. Readings** | [`references/00_MATERIALS_INDEX.md`](references/00_MATERIALS_INDEX.md), [`references/summaries/`](references/summaries/) | **17/17 (100%)** Transformative summaries (Jon Bonso/Tutorials Dojo, Piper/Clinton, *AWS in Action*, *System Design on AWS*; raw books locally gitignored) |
| **2. Lectures** | [`references/decision-tables/`](references/decision-tables/), [`02_lectures/`](02_lectures/) | High-yield *"When do I pick X over Y?"* architecture syntheses |
| **3. Recitations** | [`03_recitations/`](03_recitations/), [`plan/ERROR_LOG_TEMPLATE.md`](plan/ERROR_LOG_TEMPLATE.md) | 4-option distractor elimination drills + spaced re-ask error log |
| **4. Assignments** | [`labs/LAB_CHECKLIST.md`](labs/LAB_CHECKLIST.md) | Hands-on console/CDK/Terraform builds (`L01–L19`) |
| **5. Exams** | [`plan/GO_NO_GO_GATES.md`](plan/GO_NO_GO_GATES.md), [`05_exams/EXAM_SIMULATION_LOG.md`](05_exams/EXAM_SIMULATION_LOG.md) | Gates A/B/C + timed 65Q (`SAA-C03`) & 75Q (`SAP-C02`) mocks |

---

## Start Here (90-Day Execution Spine)
1. **[`plan/MASTER_CHECKLIST.md`](plan/MASTER_CHECKLIST.md)** — primary day-by-day tracker (work top → bottom)
2. **[`plan/90_DAY_MASTERY_PLAN.md`](plan/90_DAY_MASTERY_PLAN.md)** — method, phases, citations
3. **[`references/00_MATERIALS_INDEX.md`](references/00_MATERIALS_INDEX.md)** — what to read from `prep material/`

---

## Exam Domain Tracker (`SAA-C03` Foundation → `SAP-C02`)

| Domain | Weight | Status | Practice Accuracy | Key Architecture Focus |
| :--- | :---: | :--- | :---: | :--- |
| **1. Design Secure Architectures** | 30% | `IN_PROGRESS` | —% | IAM Roles/Policies, SCPs, KMS envelope encryption, VPC Endpoints/PrivateLink, WAF/Shield |
| **2. Design Resilient Architectures** | 26% | `NOT_STARTED` | —% | Multi-AZ vs Multi-Region, SQS/SNS/EventBridge decoupling, Aurora Global, Route 53 routing policies |
| **3. Design High-Performing Architectures** | 24% | `NOT_STARTED` | —% | CloudFront/Global Accelerator, ElastiCache, EBS gp3/io2 vs EFS vs FSx, Kinesis vs Data Firehose |
| **4. Design Cost-Optimized Architectures** | 20% | `NOT_STARTED` | —% | S3 Intelligent-Tiering/Glacier, Spot vs Savings Plans, NAT Gateway cost traps (→ Gateway Endpoints!) |

## Hard Rule
Sit the real **SAP-C02** exam only after **Gate C** (two consecutive quality timed mocks `>= 90%`, domains balanced).
