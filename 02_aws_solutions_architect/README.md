<img src="../assets/sigils/accademia_aetheria.png" align="right" width="84" alt="Accademia Aetheria" />

# CLD-502: AWS Solutions Architecture (`SAA-C03` to `SAP-C02`)

| Priority | Credits | Target Hours | External Judge |
| :--- | :---: | :---: | :--- |
| `P0-#2` (Active ASAP) | `10` | `180h` | Proctored AWS `SAA-C03` (Day 40) & `SAP-C02` (Day 90) Credly URLs + Terraform CI |

---

## I. Scope, Technical Nuance & Failure Modes

1. **Constraint-First Trade-Off Discipline:** Real enterprise cloud architecture and `SAP-C02` exam scenarios are decided by competing constraints: compliance boundary, RPO/RTO recovery physics, operational burden, and per-GB egress economics. Feature memorization fails under multi-account scale.
2. **Hidden Production & Billing Traps:** Unbounded NAT Gateway data-processing fees (solvable via free S3/DynamoDB Gateway Endpoints), cross-AZ data-transfer charges, Transit Gateway asymmetric routing without Appliance Mode, and Route 53 DNS TTL lag during partial-AZ gray failures are drilled as first-class invariants.
3. **Zero-ClickOps Engineering:** Every core pattern learned in the console is codified in reproducible Terraform/CDK modules audited with static security scanners (`checkov`/`tflint`).

---

## II. Five-Stage Curriculum Map

| Stage | Directory / Artifact | Purpose |
| :--- | :--- | :--- |
| **1. Readings** | [`references/00_MATERIALS_INDEX.md`](references/00_MATERIALS_INDEX.md) · [`references/summaries/`](references/summaries/) | **17/17 (100%)** transformative book summaries (Tutorials Dojo, Piper/Clinton, *AWS in Action*, *System Design on AWS*) |
| **2. Lectures** | [`references/decision-tables/`](references/decision-tables/) · [`02_lectures/`](02_lectures/) | Comparative service-selection matrices and `SAA -> SAP` trap syntheses |
| **3. Recitations** | [`03_recitations/`](03_recitations/) · [`plan/ERROR_LOG_TEMPLATE.md`](plan/ERROR_LOG_TEMPLATE.md) | 4-option distractor elimination drills and spaced error re-testing |
| **4. Assignments** | [`labs/LAB_CHECKLIST.md`](labs/LAB_CHECKLIST.md) · [`plan/MASTER_CHECKLIST.md`](plan/MASTER_CHECKLIST.md) | 19 hands-on architecture and IaC builds (`L01-L19`) |
| **5. Exams** | [`plan/GO_NO_GO_GATES.md`](plan/GO_NO_GO_GATES.md) · [`05_exams/EXAM_SIMULATION_LOG.md`](05_exams/EXAM_SIMULATION_LOG.md) | Timed 65Q/75Q mocks + Zero-ClickOps Terraform & `$45k/mo` FinOps Bill-Shock exams |

---

## III. Official Exam Domain & Architecture Matrix

| Domain | Weight | Core Architectural Focus & Edge Cases |
| :--- | :---: | :--- |
| **1. Secure Architectures** | 30% | IAM evaluation logic, Organizations SCPs, KMS envelope encryption, SG vs. stateless NACL, PrivateLink |
| **2. Resilient Architectures** | 26% | Multi-AZ vs. Multi-Region, SQS/SNS/EventBridge decoupling, Aurora Global, ARC Zonal Shift, DR tiers |
| **3. High-Performing Architectures** | 24% | `gp3`/`io2` IOPS vs. EFS/FSx, DynamoDB partition-key distribution, DAX/ElastiCache, CloudFront OAC |
| **4. Cost-Optimized Architectures** | 20% | Savings Plans vs. Spot, S3 Intelligent-Tiering, Gateway vs. Interface VPC Endpoint cost trade-offs |

---

## IV. Graduation & External Verification

- **External Proof Requirement ([`ledger/external_proofs.json`](../ledger/external_proofs.json)):** Public Credly verification URLs for **`SAA-C03`** (`>= 800/1000`, Day 40) and **`SAP-C02`** (Day 90, after Gate C `>= 90%` x 2 mocks), plus Checkov-clean Terraform repo.
- **Advanced Depth Extensions:** [`00_ADVANCED_CHALLENGES_AND_NUANCE_BANK.md`](../00_ADVANCED_CHALLENGES_AND_NUANCE_BANK.md#3-cld-502-aws-solutions-architect-saa-c03---sap-c02) (4-Account TGW Appliance Mode Inspection & Partial-AZ Gray-Failure Architecture).
