# Summary: Official AWS CSA Professional Exam Guide (SAP-C02)

| Field | Value |
|-------|-------|
| **Source** | `prep material/AWS CSA Professional Exam Guide.pdf` |
| **Pages** | ~22 |
| **Exam relevance** | SAP-C02 (official syllabus) |
| **Priority** | **P0** |
| **Passes** | Day 1 skim; weekly remap of misses; exam week final pass |

---

## 1. Exam relevance

This is the **authoritative blueprint** for SAP-C02. It defines domains, weights, task statements, knowledge/skills, exam format, and scoring. All other materials are subordinate to this document.

---

## 2. Content map

### Exam format (official)
- **75** questions total; **65** scored + **10** unscored (unidentified)
- **180** minutes
- Multiple choice and multiple response (must select **all** correct for credit)
- Scaled score **100–1000**; pass **750**
- **Compensatory** scoring (overall pass; not per-domain pass)
- Unanswered = incorrect; no penalty for guessing

### Target candidate
- **2+ years** using AWS to design/implement cloud solutions
- Architectural guidance across multiple apps/projects in a **complex organization**

### Out of scope (examples)
- Frontend mobile development
- 12-factor methodology (as depth)
- In-depth OS knowledge

### Content domains

| # | Domain | Weight |
|---|--------|--------|
| 1 | Design Solutions for Organizational Complexity | **26%** |
| 2 | Design for New Solutions | **29%** |
| 3 | Continuous Improvement for Existing Solutions | **25%** |
| 4 | Accelerate Workload Migration and Modernization | **20%** |

### Domain 1 — Organizational complexity (26%)
- **1.1** Architect network connectivity (VPC, DX, VPN, TGW, hybrid DNS, segmentation, traffic monitoring)
- **1.2** Prescribe security controls (IAM / IAM Identity Center, SG/NACL, KMS/ACM, CloudTrail, Access Analyzer, Security Hub, Inspector)
- **1.3** Reliable/resilient architectures (RTO/RPO, DR strategies, backup/restore)
- **1.4** Multi-account environment (Organizations, Control Tower, resource sharing, central logging)
- **1.5** Cost optimization & visibility (Cost Explorer, Budgets, Trusted Advisor, RI/SP/Spot, tagging, Compute Optimizer, S3 Storage Lens)

### Domain 2 — New solutions (29%)
- **2.1** Deployment strategy (IaC/CloudFormation, CI/CD, change mgmt, Systems Manager)
- **2.2** Business continuity (multi-AZ/Region, DR testing, Route 53, replication)
- **2.3** Security controls for new solutions (least privilege, endpoints, Shield/WAF/GuardDuty, patching)
- **2.4** Reliability (HA, loose coupling, SNS/SQS/Step Functions, quotas, Route 53 routing)
- **2.5** Performance (instance families, purpose-built DBs, caching, rightsizing)
- **2.6** Cost strategy (pricing models, storage tiering, data transfer modeling)

### Domain 3 — Continuous improvement (25%)
- **3.1** Improve operational excellence (alerting/remediation, DR planning, CloudWatch, CI/CD deployment strategies e.g. blue/green/rolling, Systems Manager, failure scenario exercises)
- **3.2** Improve security (Config rules, secrets, least privilege audit, patching, backup, remediation)
- **3.3** Improve performance (auto scaling, Global Accelerator/CloudFront, KPIs/SLAs, rightsizing, bottleneck analysis)
- **3.4** Improve reliability (replication, scaling/HA, remove SPOFs, quotas, DR methods)
- **3.5** Identify cost optimization opportunities (Spot/RI/SP, rightsizing, data transfer, CUR, tagging, billing alarms)

### Domain 4 — Migration & modernization (20%)
- **4.1** Select existing workloads/processes for migration (Migration Hub, portfolio assessment, wave planning, **7 Rs**, TCO)
- **4.2** Optimal migration approach (DataSync, Transfer Family, Snow, S3 TA, Application Discovery/Migration Service, DX/VPN/Route 53, Identity Center/Directory, DMS/SCT, Control Tower/Organizations)
- **4.3** New architecture for existing workloads (EC2/Beanstalk, ECS/EKS/Fargate/ECR, EBS/EFS/FSx/S3/Volume Gateway, DynamoDB/OpenSearch/RDS/self-managed)
- **4.4** Modernization opportunities (Lambda, containers, purpose-built DBs, SQS/SNS/EventBridge/Step Functions decoupling)

### Appendix topics (guide)
- Technologies/concepts that may appear
- In-scope vs out-of-scope services (use current AWS docs list; exam guide appendix evolves)

### Emerging / pretest themes (current AWS docs)
- Security and responsible AI controls may appear as **unscored pretest** items (e.g. Bedrock Guardrails concepts) — do not over-invest early; awareness only in Phase 3–4.

---

## 3. High-yield for near-ceiling score

- Map **every** practice miss to a **task ID** (1.1–4.x)
- Domain 2 is heaviest (29%) — budget study time accordingly
- Multiple-response questions: practice “select all that apply” discipline
- Compensatory model ≠ permission to ignore Domain 4; near-ceiling requires **balance**

---

## 4. How to use in the 90-day plan

| Phase | Use |
|-------|-----|
| Day 1 | Read format + domain table; print/keep open |
| Days 36–70 | After each Sard chapter, check matching task statements |
| Days 71–85 | Remap error log themes → task IDs |
| Days 86–90 | Closed-book: list all tasks from memory |

---

## 5. Caveats

- Guide is **not** a study textbook — no deep service tutorials
- Service lists change; verify in-scope list on [AWS Certification docs](https://docs.aws.amazon.com/aws-certification/latest/solutions-architect-professional-02/solutions-architect-professional-02.html) before exam week
