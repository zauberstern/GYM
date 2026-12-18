# Lab Checklist — Hands-On for SAP-C02 Path

Complete in AWS Free Tier / low-cost regions. Set a **Budgets alarm on Day 1**. After each lab, write 5 bullets: *choices made and why*.

Map: **L01–L09** Phase 1 · **L10–L19** Phase 2 · optional stretch marked ★

Wittig chapters are guides, not mandatory page numbers — adapt to current console.

---

## Phase 1 — Foundation labs

### L01 — Account safety & tooling
- [ ] Create/enable AWS account; enable MFA on root; create admin IAM user/role pattern
- [ ] Set AWS Budgets alert (e.g. $10/$25)
- [ ] Install AWS CLI; configure profile; run `sts get-caller-identity`
- [ ] Bookmark Skill Builder + official exam guides
- **Done date:** ________ **Notes:** ________

### L02 — IAM fundamentals
- [ ] Users, groups, roles; attach least-privilege policies
- [ ] Create role assumable by another principal; inspect trust policy
- [ ] Enable CloudTrail (mgmt events) to S3 or Lake; verify an event
- **Done date:** ________

### L03 — VPC starter
- [ ] Custom VPC: public + private subnets, 2 AZs
- [ ] IGW + public route; NAT Gateway (watch cost — delete when done) or NAT instance for learning
- [ ] Security groups vs NACL demo (one intentional deny/allow experiment)
- **Done date:** ________

### L04 — EC2 + ALB
- [ ] Launch EC2 in private/public as designed; user data simple web page
- [ ] Application Load Balancer across 2 AZs; health checks
- [ ] Auto Scaling group min/desired/max with CPU policy (short test)
- **Done date:** ________

### L05 — S3 + CloudFront basics
- [ ] Bucket; versioning; lifecycle rule to cheaper class
- [ ] Block Public Access; OAC + CloudFront distribution to S3
- [ ] Pre-signed URL experiment
- **Done date:** ________

### L06 — EBS / snapshots
- [ ] Create volume; snapshot; restore; note AZ constraints
- [ ] Optional: Data Lifecycle Manager policy
- **Done date:** ________

### L07 — RDS Multi-AZ (tear down promptly)
- [ ] Create small RDS (or Aurora if budget allows) Multi-AZ
- [ ] Document failover behavior (AWS docs + optional reboot-with-failover)
- [ ] Snapshot; delete instance to stop charges
- **Done date:** ________

### L08 — Decoupling
- [ ] SQS queue + producer/consumer (CLI or tiny Lambda)
- [ ] SNS topic fan-out to SQS or email (confirm subscription)
- **Done date:** ________

### L09 — CloudFormation / IaC mini
- [ ] Deploy a template: VPC or S3+IAM role stack
- [ ] Update stack; observe change set; delete stack
- **Done date:** ________

---

## Phase 2 — Enterprise / Pro labs

### L10 — Organizations & SCP (use AWS Organizations; care with management account)
- [ ] Create OU structure (Sandbox / Prod pattern)
- [ ] Attach SCP denying a dangerous action (e.g. leave organization / disable CloudTrail) in Sandbox
- [ ] Prove IAM allow still blocked by SCP
- **Maps:** Domain 1.4, 1.2  
- **Done date:** ________

### L11 — Transit Gateway hub-and-spoke
- [ ] 2–3 VPCs + TGW attachments + routes
- [ ] Demonstrate transitive path vs peering mental model
- [ ] Tear down TGW attachments to control cost
- **Maps:** Domain 1.1  
- **Done date:** ________

### L12 — VPC endpoints
- [ ] Gateway endpoint for S3 and/or DynamoDB
- [ ] Interface endpoint for a service (e.g. SQS/Secrets Manager) — note ENI/cost
- **Maps:** Domain 1.1, 2.3  
- **Done date:** ________

### L13 — KMS + encryption
- [ ] Customer managed key; key policy; encrypt S3 object / EBS
- [ ] Cross-account key policy sketch (even if second account is Organizations member)
- **Maps:** Domain 1.2, 2.3  
- **Done date:** ________

### L14 — Hybrid DNS (Resolver)
- [ ] Create Resolver inbound or outbound endpoint in lab VPC (outbound + forwarding rule to a lab DNS if available; else complete inbound + doc outbound design)
- [ ] Write decision note: inbound vs outbound
- **Maps:** Domain 1.1  
- **Done date:** ________

### L15 — DR tabletop (can be paper + partial build)
- [ ] Pick app; define RTO/RPO; choose backup/pilot/warm/multi-site
- [ ] Implement **one** piece (e.g. AWS Backup plan or cross-Region S3 replication)
- [ ] Write test plan for restore
- **Maps:** Domain 1.3, 2.2  
- **Done date:** ________

### L16 — Observability & Config
- [ ] CloudWatch dashboard + alarm → SNS
- [ ] AWS Config recorder + 1 managed rule (e.g. encrypted volumes)
- **Maps:** Domain 3.1, 3.2  
- **Done date:** ________

### L17 — Blue/green or canary deploy
- [ ] CodeDeploy or Elastic Beanstalk / ECS swap pattern (pick one stack you can finish)
- [ ] Document rollback steps
- **Maps:** Domain 2.1, 3.5  
- **Done date:** ________

### L18 — Migration worksheet (paper OK) + tool touch
- [ ] Inventory fictional 10-app portfolio; assign 7 Rs + waves
- [ ] Touch one tool: DMS subnet group creation **or** DataSync task wizard **or** MGN console walkthrough (no need full production migration)
- **Maps:** Domain 4  
- **Done date:** ________

### L19 — Central logging sketch
- [ ] Design + partially implement: CloudTrail org trail **or** centralized log bucket with policies from member account
- [ ] Write who can read logs (least privilege)
- **Maps:** Domain 1.4, 3.1  
- **Done date:** ________

---

## Optional stretch ★

- [ ] ★ Control Tower landing zone (account factory) — only if time/budget
- [ ] ★ Global Accelerator demo
- [ ] ★ Aurora Global Database sketch (costly — design-only acceptable)
- [ ] ★ Service Catalog product share

---

## Progress

| Metric | Target | Actual |
|--------|--------|--------|
| Phase 1 labs done | 9/9 | __/9 |
| Phase 2 labs done | 10/10 | __/10 |
| Gate B requirement | ≥80% of L01–L19 | __% |

**≥80% of L01–L19 required for Gate B.**
