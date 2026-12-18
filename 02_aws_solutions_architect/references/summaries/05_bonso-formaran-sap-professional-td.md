# Summary: Bonso & Formaran — AWS CSA Professional (Tutorials Dojo)

| Field | Value |
|-------|-------|
| **Source** | `prep material/Bonso and Formaran - AWS CSA Professional (Tutorials Dojo).pdf` |
| **Authors** | Jon Bonso, Adrian Sing Formaran |
| **Pages** | ~238 |
| **Exam relevance** | SAP Professional scenarios + cheat sheets |
| **Priority** | **P0** |
| **Passes** | Continuous lookup Days 36–90; full skim Days 36–40 |

---

## 1. Exam relevance

High-yield **scenario patterns**, common exam traps, and **service comparison tables**. Complements Sard’s textbook depth with exam-oriented “when do I pick X?” content.

---

## 2. Content map

### Front
- Exam overview, details, domains, scoring, benefits
- Study materials list, services to focus on, common exam scenarios
- Sample practice questions with explanations
- Final exam notes

### Domain-labeled sections (legacy 5-domain TOC labels)
> **Important:** TOC uses older Professional domain names. Remap to **SAP-C02 four domains** while studying.

| Book section (legacy label) | Remap to SAP-C02 |
|-----------------------------|------------------|
| Domain 1: Design for Organizational Complexity | **C02 Domain 1** |
| Domain 2: Design for New Solutions | **C02 Domain 2** |
| Domain 3: Migration Planning | **C02 Domain 4** (migration) |
| Domain 4: Cost Control | Split across **C02 1.5, 2.6, 3.x cost** |
| Domain 5: Continuous Improvement | **C02 Domain 3** |

### Organizational complexity topics
- Managing multiple accounts; security/access for multi-account
- S3 Requester Pays & bucket policies
- Multi-account infra & network configuration
- DNS resolution for hybrid/org scenarios

### New solutions topics (examples)
- AppStream / WorkSpaces remote desktop
- Connect + Lex + Polly contact patterns
- WorkDocs collaboration
- DDoS resiliency (Shield/WAF/CloudFront patterns)
- Route 53 DNSSEC
- OpsWorks stacks (legacy-ish — know existence/limits)
- SWF + Mechanical Turk catalog patterns (rare but appears in older TD material)
- Lambda@Edge
- OpenSearch/ELK style analytics
- Athena + QuickSight
- Transfer Family FTP
- AppSync multi-source query

### Migration planning
- Migration strategies; Application Discovery
- Data / server / database migration patterns

### Cost control
- Pricing models; RI vs Savings Plans
- Cost management services

### Continuous improvement
- Cognito auth; Systems Manager patching
- CodePipeline/CodeBuild/CodeDeploy/CodeCommit CI/CD
- Federation access
- ElastiCache fault tolerance; CloudFront cache hit ratio
- Route 53 HA record combinations
- VPC peering longest-prefix match
- DLM EBS snapshots; CloudWatch Logs subscriptions
- Scaling memory-intensive apps

### Cheat sheets (high value)
- VPC, CloudFront, Direct Connect, Transit Gateway
- Organizations, CloudFormation, Service Catalog
- Systems Manager, Config, OpsWorks, CloudWatch
- Lambda, Elastic Beanstalk, Storage Gateway
- ElastiCache, DynamoDB, Fargate, WAF, Shield
- Mechanical Turk (edge)

### Comparison tables (exam gold)
- ECS network modes
- ALB vs NLB vs GWLB
- S3 pre-signed vs CloudFront signed vs OAI/OAC
- S3 TA vs DX vs VPN vs Snowball Edge vs Snowmobile
- Backup/restore vs Pilot Light vs Warm Standby vs Multi-site

---

## 3. High-yield for near-ceiling score

- Memorize **comparison tables** via retrieval (cover answers, recite)
- “Common exam scenarios” section → convert each to a decision rule card
- Use as **first** lookup when a mock miss is a service-choice discrimination error

---

## 4. How to use

| Phase | Use |
|-------|-----|
| Days 36–40 | Full skim + bookmark comparisons |
| Days 41–85 | After every miss: find matching cheat sheet section |
| Days 86–90 | Closed-book recite DR + connectivity + load balancer tables |

---

## 5. Caveats

- Some niche services (OpsWorks, SWF, Mechanical Turk) appear more in study guides than modern production — know **exam decision rules**, don’t over-lab
- Prefer **current Tutorials Dojo online SAP-C02** practice exams for Gate C (PDF is study guide, not full mock battery)
- Always remap legacy 5 domains → C02 4 domains
