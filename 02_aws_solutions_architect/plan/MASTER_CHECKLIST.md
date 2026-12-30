# MASTER CHECKLIST: SAP-C02 Near-Ceiling Path

**How to use:** Work **top to bottom**. Check boxes as you finish. Do not jump to Pro content before Gate A.  
**Companion:** [`90_DAY_MASTERY_PLAN.md`](90_DAY_MASTERY_PLAN.md) · [`GO_NO_GO_GATES.md`](GO_NO_GO_GATES.md) · [`ERROR_LOG_TEMPLATE.md`](ERROR_LOG_TEMPLATE.md) · [`../labs/LAB_CHECKLIST.md`](../labs/LAB_CHECKLIST.md)

**Cadence:** ~18–25 hrs/week · ~3–4 focused hrs/day × 6 days · 1 light day  
**Target exam:** SAP-C02 after **Gate C** only

**Against the nine-quarter schedule:** a "day" here is a block of work, not a calendar day. Quarter 1 gives this course 60 hours, spent at about 20 a week in weeks 1 to 3, so Phase 1 is compressed: take the diagnostic first and skip any day whose topic already scores 80%. SAA-C03 is booked for week 3 only once Gate A is met; if it is not, the exam moves and the plan in [`00_SCHEDULE.md`](../../00_SCHEDULE.md) says which hours give way. Phases 2 to 4 run through quarter 2 at 10 hours a week, with SAP-C02 at its end.

---

## A. Setup (Day 0: complete before Day 1 study)

### Accounts & safety
- [ ] AWS account created / accessible
- [ ] Root MFA enabled
- [ ] Daily admin user or Identity Center user (not root for study)
- [ ] Billing → Budgets alarm configured
- [ ] Cost Explorer enabled
- [ ] Chose primary study region (e.g. `us-east-1`) and noted teardown habit

### Study system
- [ ] Created folder shortcuts to `prep material/`, `references/`, `plan/`, `labs/`
- [ ] Read [`../references/00_MATERIALS_INDEX.md`](../references/00_MATERIALS_INDEX.md)
- [ ] Opened official Pro + Associate exam guides (P0)
- [ ] Created personal copy of error log (duplicate template or spreadsheet)
- [ ] Anki (or paper cards) ready for decision rules
- [ ] Calendar: blocked 18–25h/week for 90 days
- [ ] Sleep target set: 7–9 hours (non-negotiable before mocks)

### External
- [ ] AWS Skill Builder account
- [ ] Decided Pro mock source for Gates B/C (Tutorials Dojo SAP-C02 and/or Skill Builder official practice)
- [ ] Optional: schedule SAA-C03 exam window near Day 30–35 (Gate A path)

### Setup sign-off
- [ ] **SETUP COMPLETE**: date: ___________

---

## B. Phase 1: Days 1–35 (Associate floor)

### Week 1: Days 1–7 · Foundations

#### Day 1
- [ ] Skim official SAA exam guide (domains)
- [ ] Skim official SAP-C02 exam guide (format + 4 domains): awareness only
- [ ] Bonso SAA: exam overview + AWS foundations sections
- [ ] Lab **L01** start/complete
- [ ] 10–15 warm-up questions (official samples or easy Bonso)
- [ ] Error log initialized
- [ ] Sleep ≥7h

#### Day 2
- [ ] Bonso SAA: IAM deep section
- [ ] Lab **L02**
- [ ] 15–20 IAM/security Qs + error log
- [ ] Closed-book: list IAM policy types from memory

#### Day 3
- [ ] Bonso SAA: VPC networking start
- [ ] Lab **L03** start
- [ ] Official sample questions attempt #1 (timed-ish)
- [ ] Decision rules from samples

#### Day 4
- [ ] Finish L03; Wittig VPC/SG reinforcement as needed
- [ ] 20 mixed VPC/IAM Qs
- [ ] Spaced review: Day 2 rules

#### Day 5
- [ ] Bonso: EC2 + load balancing sections
- [ ] Lab **L04** start
- [ ] 20 compute/LB Qs

#### Day 6
- [ ] Finish L04; ASG mental model written (5 bullets)
- [ ] Mixed retrieval 25 Qs (interleave IAM+VPC+EC2)
- [ ] Weekly miss themes → error log Sunday section

#### Day 7 (light)
- [ ] Spaced review only (≤90 min): flash rules + lab notes
- [ ] Plan Week 2 hours on calendar

---

### Week 2: Days 8–14 · Storage, edge, more compute

#### Day 8
- [ ] Bonso: S3 + storage classes + lifecycle
- [ ] Lab **L05**
- [ ] 20 S3 Qs

#### Day 9
- [ ] Bonso: EBS/EFS/FSx comparison reading
- [ ] Lab **L06**
- [ ] Decision table [`07_storage_database.md`](../references/decision-tables/07_storage_database.md) storage half: retrieve

#### Day 10
- [ ] Bonso: CloudFront / Route 53 intro
- [ ] 20 edge/DNS Qs
- [ ] Recite ALB vs NLB vs GWLB ([`04_load_balancing_edge.md`](../references/decision-tables/04_load_balancing_edge.md))

#### Day 11
- [ ] Wilkins Ch 8 or 9 **only if** Bonso felt thin (else Bonso second pass weak pages)
- [ ] Mixed 30 Qs timed (40–50 min)
- [ ] Error log deep review

#### Day 12
- [ ] Bonso: Lambda + API Gateway basics
- [ ] Lab **L08** start (SQS/SNS)
- [ ] 15 integration Qs

#### Day 13
- [ ] Finish L08; Wittig Lambda chapter optional
- [ ] Mixed 30 Qs; spaced review storage rules
- [ ] Weekly miss themes updated

#### Day 14 (light)
- [ ] Closed-book: draw VPC with public/private/ALB/NAT
- [ ] Rest / sleep catch-up

---

### Week 3: Days 15–21 · Databases & resilience

#### Day 15
- [ ] Bonso: RDS/Aurora/DynamoDB
- [ ] Lab **L07** (RDS Multi-AZ): tear down after
- [ ] 25 DB Qs

#### Day 16
- [ ] Decision table DB half: retrieve
- [ ] Wilkins Ch 6–7 **if** resilience weak
- [ ] 20 HA/DR Associate-level Qs

#### Day 17
- [ ] Bonso: decoupling, SQS/SNS/Step Functions overview
- [ ] 20 resilience Qs
- [ ] Spaced: VPC + IAM rules

#### Day 18
- [ ] McLaughlin practice set (untimed learning OK): ≥40 Qs
- [ ] Full error log pass for today’s set

#### Day 19
- [ ] Bonso: monitoring (CloudWatch/CloudTrail/Config)
- [ ] 15 ops Qs
- [ ] Start Lab **L09** (CloudFormation)

#### Day 20
- [ ] Finish L09
- [ ] Timed McLaughlin block (65Q or timed subset ≥40)
- [ ] Score: ____% · Themes: ____

#### Day 21 (light)
- [ ] Review only misses from Day 20
- [ ] Weekly themes

---

### Week 4: Days 22–28 · Security, cost, polish

#### Day 22
- [ ] Bonso: security best practices / KMS / WAF awareness (Associate depth)
- [ ] Wilkins Ch 3–5 sections only for gaps
- [ ] 25 security Qs

#### Day 23
- [ ] Bonso: cost optimization domain
- [ ] 20 cost Qs (RI/SP/Spot/S3 tiering/data transfer)
- [ ] Spaced DB + HA rules

#### Day 24
- [ ] Mixed timed 50–65 Qs (McLaughlin or Bonso practice)
- [ ] Score: ____%

#### Day 25
- [ ] Remediation day: only domains &lt;80%
- [ ] Re-lab any broken L01–L09 items

#### Day 26
- [ ] Full Associate cheat-sheet closed-book (Bonso end sections)
- [ ] 30 mixed Qs

#### Day 27
- [ ] Timed Associate mock #1 (Gate A candidate)
- [ ] Score: ____% · Log domains
- [ ] If ≥85% → early Gate A pass possible; still continue Week 5 polish

#### Day 28 (light)
- [ ] Error log + sleep

---

### Week 5: Days 29–35 · Gate A

#### Day 29
- [ ] Weak-topic drills 40 Qs
- [ ] Lab checklist L01–L09 all checked or scheduled

#### Day 30
- [ ] Timed Associate mock #2
- [ ] Score: ____%

#### Day 31
- [ ] Full remediation from mock #2
- [ ] Optional: sit **SAA-C03** if scheduled

#### Day 32
- [ ] Mixed 40 Qs + decision rules cleanup
- [ ] Confirm L01–L09 complete

#### Day 33
- [ ] Timed Associate mock #3 **or** official samples retake
- [ ] Score: ____%

#### Day 34
- [ ] Gate A package: fill [`GO_NO_GO_GATES.md`](GO_NO_GO_GATES.md) Gate A evidence
- [ ] Light review only

#### Day 35: GATE A DECISION
- [ ] Gate A **PASS** (≥85% timed or SAA passed) → proceed Phase 2
- [ ] Gate A **FAIL** → start 1–7 day extension (do not open Sard Ch 1 yet)
- [ ] Sign-off date: ___________

---

## C. Phase 2: Days 36–70 (SAP-C02 build)

### Week 6: Days 36–42 · Domain 1 (26%)

#### Day 36
- [ ] Re-read official Pro Domain 1 task statements (1.1–1.5)
- [ ] Sard & Wadia **Ch 1** (IAM/federation/Directory)
- [ ] Bonso Pro: multi-account security skim
- [ ] 15 Pro-style Qs if available (else hard Associate cross-account)

#### Day 37
- [ ] Sard **Ch 2** networking (VPN/DX/TGW/endpoints)
- [ ] Decision table [`01_connectivity.md`](../references/decision-tables/01_connectivity.md) retrieve
- [ ] Lab **L11** start

#### Day 38
- [ ] Finish L11; Lab **L12** endpoints
- [ ] 20 connectivity discrimination Qs
- [ ] Error log

#### Day 39
- [ ] Sard **Ch 3** multi-account
- [ ] Lab **L10** Organizations/SCP
- [ ] Decision table [`02_identity_governance.md`](../references/decision-tables/02_identity_governance.md)

#### Day 40
- [ ] Sard **Ch 4** cost visibility
- [ ] Bonso Pro cost control section
- [ ] 15 cost Qs at org scale

#### Day 41
- [ ] Lab **L14** Resolver (or design write-up if blocked)
- [ ] Mixed Domain 1 timed set 20–30 Qs
- [ ] Score: ____%

#### Day 42 (light / catch-up)
- [ ] Spaced Domain 1 rules
- [ ] Weekly themes
- [ ] Optional Kankaria Ch 3 or 9 **only** for weak spots

---

### Week 7: Days 43–49 · Domain 2 start (29%)

#### Day 43
- [ ] Official tasks 2.1–2.3
- [ ] Sard **Ch 5** security controls
- [ ] Lab **L13** KMS

#### Day 44
- [ ] Sard **Ch 6** reliability
- [ ] 20 reliability Qs
- [ ] System Design Ch 1 trade-offs (selective)

#### Day 45
- [ ] Sard **Ch 7** business continuity
- [ ] Decision table [`03_dr_business_continuity.md`](../references/decision-tables/03_dr_business_continuity.md)
- [ ] Lab **L15** DR tabletop + one build

#### Day 46
- [ ] Sard **Ch 8** performance
- [ ] Storage/DB decision table retrieve
- [ ] 20 performance Qs

#### Day 47
- [ ] Sard **Ch 9** deployment
- [ ] Decision table [`08_deployment_strategies.md`](../references/decision-tables/08_deployment_strategies.md)
- [ ] 15 deployment Qs

#### Day 48
- [ ] Sard **Ch 10** cost for new solutions
- [ ] Mixed Domain 2 set 25–40 Qs timed
- [ ] Score: ____%

#### Day 49 (light)
- [ ] Review misses; spaced Domain 1 (spacing effect)

---

### Week 8: Days 50–56 · Domain 2 finish + Domain 3 start

#### Day 50
- [ ] Remediate Domain 2 &lt;80% themes with Kankaria selective chapters
- [ ] Bonso Pro comparison tables drill (ALB/NLB, DR, transfer)

#### Day 51
- [ ] Official Domain 3 tasks
- [ ] Sard **Ch 11** operational excellence
- [ ] Lab **L16** CloudWatch/Config

#### Day 52
- [ ] Sard **Ch 12** improving reliability
- [ ] 20 improvement-scenario Qs

#### Day 53
- [ ] Sard **Ch 13** improving performance
- [ ] Edge decision table retrieve

#### Day 54
- [ ] Sard **Ch 14** improving security
- [ ] Secrets Manager / SSM Parameter / Config rule Qs

#### Day 55
- [ ] Sard **Ch 15** improving deployment
- [ ] Lab **L17** blue/green or canary

#### Day 56 (light)
- [ ] Spaced Domains 1–2
- [ ] Weekly themes

---

### Week 9: Days 57–63 · Domain 3 finish + Domain 4

#### Day 57
- [ ] Sard **Ch 16** cost optimization existing
- [ ] Mixed Domain 3 set 25 Qs
- [ ] Score: ____%

#### Day 58
- [ ] Official Domain 4 tasks
- [ ] Sard **Ch 17** select workloads / waves
- [ ] Decision table [`06_migration_7rs.md`](../references/decision-tables/06_migration_7rs.md)

#### Day 59
- [ ] Sard **Ch 18** migration tools
- [ ] Decision table [`05_data_migration_transfer.md`](../references/decision-tables/05_data_migration_transfer.md)
- [ ] Lab **L18**

#### Day 60
- [ ] Sard **Ch 19** new architecture for existing
- [ ] System Design selective use-case chapter (optional)

#### Day 61
- [ ] Sard **Ch 20** modernization
- [ ] 20 migration/modernization Qs

#### Day 62
- [ ] Lab **L19** central logging
- [ ] Bonso Pro migration + continuous improvement skim
- [ ] Mixed all-domain 40 Qs
- [ ] Score: ____%

#### Day 63 (light)
- [ ] Catch-up Sard pages; spaced review

---

### Week 10: Days 64–70 · Gate B

#### Day 64
- [ ] Confirm Sard Ch 1–20 checked complete
- [ ] Labs progress ≥80% path check

#### Day 65
- [ ] Timed SAP-C02 practice set #1 (Gate B evidence)
- [ ] Score: ____% · Source: ________ (C02 only)

#### Day 66
- [ ] Full error analysis (1.5–2× time)
- [ ] Write ≥5 new decision rules

#### Day 67
- [ ] Timed set #2
- [ ] Score: ____%

#### Day 68
- [ ] Remediation + Lab cleanup to ≥80%

#### Day 69
- [ ] Timed set #3
- [ ] Score: ____%
- [ ] Average of last 3: ____% (need ≥70%)

#### Day 70: GATE B DECISION
- [ ] Fill Gate B in [`GO_NO_GO_GATES.md`](GO_NO_GO_GATES.md)
- [ ] Gate B **PASS** → Phase 3
- [ ] Gate B **FAIL** → 7-day remediation loop
- [ ] Sign-off date: ___________

---

## D. Phase 3: Days 71–85 (Deliberate practice)

### Week 11: Days 71–77

#### Day 71
- [ ] Full mock #1: 75Q / 180m / no pause
- [ ] Score: ____% · D1 __ D2 __ D3 __ D4 __

#### Day 72
- [ ] Mock #1 review only (no new content)
- [ ] Update recurring theme tracker

#### Day 73
- [ ] Interleaved weak-domain drills 40–60 Qs
- [ ] Decision tables 01–04 closed-book

#### Day 74
- [ ] Full mock #2: 75Q / 180m
- [ ] Score: ____%

#### Day 75
- [ ] Mock #2 review
- [ ] Spaced Domain 1+2 heavy

#### Day 76
- [ ] Targeted drills + Lab any remaining
- [ ] Decision tables 05–08 closed-book

#### Day 77 (light)
- [ ] Flash rules; sleep priority

---

### Week 12: Days 78–84

#### Day 78
- [ ] Full mock #3: 75Q / 180m
- [ ] Score: ____%

#### Day 79
- [ ] Mock #3 review deep

#### Day 80
- [ ] Full mock #4: 75Q / 180m
- [ ] Score: ____%
- [ ] Check consecutive ≥90% progress

#### Day 81
- [ ] Mock #4 review
- [ ] If not at Gate C: schedule mocks #5–6

#### Day 82
- [ ] Full mock #5 (if needed) or weak-only interleaved day
- [ ] Score: ____%

#### Day 83
- [ ] Review + domain balance check (no domain &lt;85% on mixed set)
- [ ] Mixed domain review set score: ____%

#### Day 84
- [ ] Full mock #6 (if needed for 2 consecutive ≥90%)
- [ ] Score: ____%

---

### Day 85: GATE C DECISION
- [ ] Two **consecutive** mocks ≥90%? Y/N
- [ ] Domain floor ≥85%? Y/N
- [ ] Recurring themes have rules? Y/N
- [ ] Decision tables recited? Y/N
- [ ] Gate C **PASS** → book/confirm exam Days 86–90
- [ ] Gate C **FAIL** → Extension Loop (do **not** force exam)
- [ ] Sign-off date: ___________

---

## E. Phase 4: Days 86–90 (Peak / exam)

#### Day 86
- [ ] Light mixed 20–30 Qs only
- [ ] Recite DR + connectivity + SCP rules
- [ ] Pack ID / Pearson setup check
- [ ] Sleep ≥8h target

#### Day 87
- [ ] Decision tables skim (retrieve, don’t re-read books)
- [ ] Official exam guide task list closed-book
- [ ] No new services

#### Day 88
- [ ] Short mixed retrieval ≤60 min
- [ ] Exam logistics: route, software, whiteboard rules (online) / center rules
- [ ] Sleep

#### Day 89
- [ ] Optional 15–20 confidence Qs: stop if anxious spiral
- [ ] Early light meal plan; sleep priority

#### Day 90: EXAM DAY
- [ ] Gate C confirmed still valid (if delayed mocks, don’t sit)
- [ ] ID + confirmation email
- [ ] Pacing plan: flag & move; ~2.4 min/Q
- [ ] Multi-response discipline reminder
- [ ] Sit **SAP-C02**
- [ ] After: note score; schedule remediation if fail (don’t spiral: use error themes)

---

## F. Domain mastery matrix (SAP-C02 tasks)

For each task: check when you can **Explain** (teach), **Choose** (pick among options), **Design** (sketch architecture). Gate C expects mostly all three.

### Domain 1: Organizational complexity (26%)

| Task | Explain | Choose | Design |
|------|---------|--------|--------|
| 1.1 Network connectivity | [ ] | [ ] | [ ] |
| 1.2 Security controls | [ ] | [ ] | [ ] |
| 1.3 Reliable/resilient architectures | [ ] | [ ] | [ ] |
| 1.4 Multi-account environment | [ ] | [ ] | [ ] |
| 1.5 Cost optimization & visibility | [ ] | [ ] | [ ] |

### Domain 2: New solutions (29%)

| Task | Explain | Choose | Design |
|------|---------|--------|--------|
| 2.1 Deployment strategy | [ ] | [ ] | [ ] |
| 2.2 Business continuity | [ ] | [ ] | [ ] |
| 2.3 Security controls (new) | [ ] | [ ] | [ ] |
| 2.4 Reliability strategy | [ ] | [ ] | [ ] |
| 2.5 Performance objectives | [ ] | [ ] | [ ] |
| 2.6 Cost optimization strategy | [ ] | [ ] | [ ] |

### Domain 3: Continuous improvement (25%)

| Task | Explain | Choose | Design |
|------|---------|--------|--------|
| 3.1 Improve operational excellence (incl. monitoring, CI/CD, automation) | [ ] | [ ] | [ ] |
| 3.2 Improve security | [ ] | [ ] | [ ] |
| 3.3 Improve performance | [ ] | [ ] | [ ] |
| 3.4 Improve reliability | [ ] | [ ] | [ ] |
| 3.5 Identify cost optimization opportunities | [ ] | [ ] | [ ] |

> Task IDs match the official SAP-C02 exam guide. Deployment/blue-green improvements are assessed under **3.1** (and Domain 2.1 for new solutions).

### Domain 4: Migration & modernization (20%)

| Task | Explain | Choose | Design |
|------|---------|--------|--------|
| 4.1 Select/assess workloads & waves | [ ] | [ ] | [ ] |
| 4.2 Migration approach & tools | [ ] | [ ] | [ ] |
| 4.3 New architecture for existing workloads | [ ] | [ ] | [ ] |
| 4.4 Modernization opportunities | [ ] | [ ] | [ ] |

---

## G. Decision-rule mastery checklist

- [ ] TGW vs peering vs PrivateLink
- [ ] VPN vs DX vs DX+VPN
- [ ] SCP vs IAM vs resource policy vs boundary vs RAM vs Identity Center
- [ ] RTO/RPO → backup / pilot / warm / multi-site
- [ ] ALB vs NLB vs GWLB
- [ ] CloudFront vs Global Accelerator
- [ ] S3 pre-signed vs CloudFront signed vs OAC
- [ ] Snow vs DataSync vs Transfer Family vs DMS vs DX
- [ ] 7 Rs selection under time/risk constraints
- [ ] EBS vs EFS vs FSx vs S3
- [ ] RDS/Aurora vs DynamoDB vs purpose-built
- [ ] Blue/green vs canary vs rolling
- [ ] Multi-AZ vs Multi-Region
- [ ] Gateway vs Interface VPC endpoints

---

## H. Mock exam log (Pro)

| # | Date | Source (C02?) | Score % | D1 | D2 | D3 | D4 | Top miss themes | Review done |
|---|------|---------------|---------|----|----|----|----|-----------------|-------------|
| 1 | | | | | | | | | [ ] |
| 2 | | | | | | | | | [ ] |
| 3 | | | | | | | | | [ ] |
| 4 | | | | | | | | | [ ] |
| 5 | | | | | | | | | [ ] |
| 6 | | | | | | | | | [ ] |

---

## I. Exam-week / logistics checklist

- [ ] Exam purchased / voucher applied
- [ ] Pearson VUE account ready (center or online proctoring)
- [ ] Government ID matches registration name
- [ ] Online: room scan rules, whiteboard app, stable ISP tested
- [ ] Center: route + arrival time buffer
- [ ] Snack/water plan (center rules permitting)
- [ ] Pacing: first pass flag hard items; second pass
- [ ] Multi-response: count required selections
- [ ] No brain-dump sites used (policy + skill risk)

---

## J. Extension loop checklist (only if Gate C fails)

- [ ] New end date: ___________ (+7 to +14 days)
- [ ] Mock every 3–4 days
- [ ] Intervening days = error log only + weak interleaved drills
- [ ] Sleep ≥7h nightly
- [ ] Re-run Gate C criteria
- [ ] Sit exam only after Gate C pass

---

## K. Final pre-submit confirmation

- [ ] Setup complete
- [ ] Gate A passed
- [ ] Gate B passed
- [ ] Gate C passed
- [ ] Labs ≥80%
- [ ] Domain matrix mostly Explain/Choose/Design
- [ ] Decision-rule list checked
- [ ] Ready for exam day

**You are cleared to sit SAP-C02 when section K is fully checked.**
