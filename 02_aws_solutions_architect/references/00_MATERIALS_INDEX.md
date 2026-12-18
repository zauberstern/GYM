# Prep Materials Index — SAP-C02 Perfect-Score Path

Use this file to decide **what to open, when, and how many times**. Detailed chapter maps live in [`summaries/`](summaries/).

**Primary tracker:** [`../plan/MASTER_CHECKLIST.md`](../plan/MASTER_CHECKLIST.md)  
**Why / science:** [`../plan/90_DAY_MASTERY_PLAN.md`](../plan/90_DAY_MASTERY_PLAN.md)

---

## Your locked profile

| Input | Value |
|-------|-------|
| Start | No AWS certs / little hands-on |
| Cadence | ~18–25 hours/week × 90 days |
| Target exam | **AWS Certified Solutions Architect – Professional (SAP-C02)** |
| “Perfect” definition | Near-ceiling mastery gates (≥90% on 2 consecutive quality timed Pro mocks; no domain &lt;85%) — AWS scaled scores are **not** percent-correct |

---

## Duplicate files (read once)

| Canonical file | Identical duplicate (same MD5) |
|----------------|--------------------------------|
| `AWS CSA Associate SAA-C03 (Jon Bonso).pdf` | `Jon Bonso - AWS CSA Associate (Tutorials Dojo).pdf` |
| `AWS CSA Study Guide Associate (Ben Piper, David Clinton).pdf` | `Piper, Clinton - AWS CSA Associate Exam Guide, Wiley.pdf` |

---

## Priority triage

### P0 — Must use (official + Pro spine)

| File | Role | When |
|------|------|------|
| `AWS CSA Professional Exam Guide.pdf` | Official SAP-C02 syllabus, domains, task statements | Day 1 skim; remapped weekly; exam week |
| `AWS CSA Associate Exam Guide.pdf` | Official SAA-C03 outline | Days 1–35 |
| `AWS CSA Associate Sample Questions.pdf` | Official question format | Early Phase 1 + Gate A |
| `Sard, Wadia - AWS CSA Professional Exam Guide (SAP-C02).epub` | **Primary Pro textbook** (Ch 1–20 → C02 domains) | Days 36–70 |
| `Bonso and Formaran - AWS CSA Professional (Tutorials Dojo).pdf` | Scenarios, cheat sheets, service comparisons | Days 36–85 daily lookup |

### P1 — Core support

| File | Role | When |
|------|------|------|
| `AWS CSA Associate SAA-C03 (Jon Bonso).pdf` | Associate study guide + cheat sheets | Days 1–35 (full pass) |
| `Mark Wilkins - AWS CSA Associate (SAA-C03) Cert Guide.pdf` | Deep Associate textbook (847 pp) | Days 1–35; weak domains only after Bonso pass |
| `AWS CSA Professional Guide (Kankaria ,Vichare).pdf` | Pro depth (~988 pp) | Days 40–70 second pass / miss remediation |
| `The Wittigs - AWS in Action (Manning).pdf` | Hands-on Free Tier builds | Days 1–70 labs |
| `System Design on AWS (Kumar, Singh).pdf` | Trade-off thinking (CAP, blast radius, storage/DB) | Days 36–70 selective chapters |

### P2 — Practice volume (Associate)

| File | Role | When |
|------|------|------|
| `AWS CSA Practice Tests Associate Exam (Brett McLaughlin).pdf` | Timed Associate practice | Weeks 2–5 |

### P3 — Caution / limited use

| File | Caveat | Allowed use |
|------|--------|-------------|
| `Davis, Neal - AWS CSA Associate Practice Tests 2020.epub` | **SAA-C02-era** (2020) | Concept drilling only; not Gate A sim |
| `Haider, Rehan - Practice Questions (500+) AWS CSA Associate.epub` | **SAA-C02-era** | Concept drilling only |
| `AWS CSA Professional (SAP-C01) Mock Tests (Abound Academy).epub` | **SAP-C01** (old domain model) | Optional weak-topic drills; **never** as C02 readiness gate |
| Piper/Clinton Associate guide | Valid SAA-C03 content but **duplicate of Piper PDF** | Use **Bonso + Wilkins** as default; Piper only if you prefer Wiley style |

---

## How to study each type of material

| Material type | Correct use | Incorrect use |
|---------------|-------------|---------------|
| Official exam guide | Closed-book recall of task statements; map misses to tasks | Memorize service laundry lists only |
| Textbooks (Sard, Wilkins, Kankaria) | One focused chapter → closed-book summary → 10–20 Qs | Passive-read without retrieval |
| Bonso / Tutorials Dojo | Decision tables + scenario patterns after each domain | Passive-only without error log |
| Practice banks | Timed sets + **feedback review** (why wrong *and* why right) | Score chasing without writing decision rules |
| Labs (Wittig / Free Tier) | Build → break → fix → write “when I choose X” note | Click-along without explaining choices |
| Reference summaries (this folder) | Fast lookup during error analysis | Primary study method (passive) |

**Weekly time split (18–25h):** 40% retrieval · 25% new content · 20% labs · 15% error-log / spaced review.

---

## SAP-C02 domain weights (official)

| Domain | Weight | Primary spine chapters (Sard & Wadia) |
|--------|--------|----------------------------------------|
| 1. Design Solutions for Organizational Complexity | 26% | Ch 1–4 |
| 2. Design for New Solutions | 29% | Ch 5–10 |
| 3. Continuous Improvement for Existing Solutions | 25% | Ch 11–16 |
| 4. Accelerate Workload Migration and Modernization | 20% | Ch 17–20 |

Bonso Pro PDF still labels older **5-domain** headings in places — always remap to the **4-domain SAP-C02** model above (see Bonso Pro summary).

---

## Recommended external supplements (not in folder)

| Resource | Why |
|----------|-----|
| [AWS Skill Builder](https://skillbuilder.aws) | Free digital courses, sample questions; paid tier for official practice exams / Jam |
| AWS Free Tier + Billing → Budgets alarm | Hands-on without surprise cost |
| Current **SAP-C02** practice exams (e.g. Tutorials Dojo portal) | Gate B/C mocks must match **C02**, not C01 |
| AWS Well-Architected Framework whitepaper | Language of trade-offs on Pro scenarios |

Avoid brain-dump sites (AWS policy; risks ban and false confidence).

---

## Summary file map

| Source file | Summary |
|-------------|---------|
| AWS CSA Professional Exam Guide.pdf | [summaries/01_official-sap-c02-exam-guide.md](summaries/01_official-sap-c02-exam-guide.md) |
| AWS CSA Associate Exam Guide.pdf | [summaries/02_official-saa-c03-exam-guide.md](summaries/02_official-saa-c03-exam-guide.md) |
| AWS CSA Associate Sample Questions.pdf | [summaries/03_official-saa-sample-questions.md](summaries/03_official-saa-sample-questions.md) |
| Sard, Wadia SAP-C02 epub | [summaries/04_sard-wadia-sap-c02-exam-guide.md](summaries/04_sard-wadia-sap-c02-exam-guide.md) |
| Bonso & Formaran Pro PDF | [summaries/05_bonso-formaran-sap-professional-td.md](summaries/05_bonso-formaran-sap-professional-td.md) |
| Kankaria & Vichare Pro Guide | [summaries/06_kankaria-vichare-sap-c02-guide.md](summaries/06_kankaria-vichare-sap-c02-guide.md) |
| Bonso SAA-C03 | [summaries/07_bonso-saa-c03-tutorials-dojo.md](summaries/07_bonso-saa-c03-tutorials-dojo.md) |
| Mark Wilkins SAA-C03 | [summaries/08_wilkins-saa-c03-cert-guide.md](summaries/08_wilkins-saa-c03-cert-guide.md) |
| Piper & Clinton SAA-C03 | [summaries/09_piper-clinton-saa-c03-study-guide.md](summaries/09_piper-clinton-saa-c03-study-guide.md) |
| McLaughlin Practice Tests | [summaries/10_mclaughlin-saa-practice-tests.md](summaries/10_mclaughlin-saa-practice-tests.md) |
| Davis Practice Tests 2020 | [summaries/11_davis-saa-practice-tests-2020.md](summaries/11_davis-saa-practice-tests-2020.md) |
| Haider 500+ Practice | [summaries/12_haider-saa-practice-500.md](summaries/12_haider-saa-practice-500.md) |
| Abound SAP-C01 Mocks | [summaries/13_abound-sap-c01-mock-tests.md](summaries/13_abound-sap-c01-mock-tests.md) |
| Wittigs AWS in Action | [summaries/14_wittig-aws-in-action.md](summaries/14_wittig-aws-in-action.md) |
| System Design on AWS | [summaries/15_system-design-on-aws.md](summaries/15_system-design-on-aws.md) |

---

## Quick start (Day 0 → Day 1)

1. Complete Setup section in `MASTER_CHECKLIST.md`
2. Skim official Pro + Associate exam guides (P0)
3. Begin Bonso SAA-C03 + Lab L01 from `labs/LAB_CHECKLIST.md`
4. Open error log template on first practice question miss
