# 90-Day SAP-C02 Mastery Plan

**Profile:** No prior AWS certs / little hands-on · **18–25 hrs/week** · Target: **near-ceiling SAP-C02**

**Primary execution file:** [`MASTER_CHECKLIST.md`](MASTER_CHECKLIST.md) (work top → bottom)  
**Materials:** [`../references/00_MATERIALS_INDEX.md`](../references/00_MATERIALS_INDEX.md)

---

## 1. Goal operationalization

AWS reports a **scaled** score 100–1000; Professional pass = **750**. Scaled score ≠ percent correct ([AWS Certification Blog](https://aws.amazon.com/blogs/training-and-certification/demystifying-your-aws-certification-exam-score/)). Forms are equated; 10 of 75 questions are unscored ([official exam guide](https://d1.awsstatic.com/training-and-certification/docs-sa-pro/AWS-Certified-Solutions-Architect-Professional_Exam-Guide.pdf)).

**“Perfect” for this plan means Gate C:**
- ≥**90%** on **2 consecutive** high-quality timed SAP-C02 mocks (75Q / 180m)
- No domain &lt;**85%** on mixed review
- Decision rules written for recurring miss patterns
- Sit exam only after Gate C (else extend 7–14 days)

Official target candidate has **2+ years** AWS design experience. This plan compresses preparation; probability is maximized by **Associate floor + labs + retrieval + hard gates**, not by cramming PDFs.

---

## 2. Evidence base (methods you will use)

| Method | Evidence | Implementation |
|--------|----------|----------------|
| Practice testing | Dunlosky et al. 2013 — **high utility**; Adesope et al. 2017 testing effect ~**g≈0.61**; Rowland 2014 ~**d≈0.50**, larger **with feedback** | Daily timed or semi-timed Qs; review wrong *and* right |
| Distributed practice | Cepeda et al. 2006 — optimal spacing **increases with retention interval** | 6 days/week; revisit topics on expanding gaps; no single cram week |
| Interleaving | Bjork desirable difficulties; Brunmair & Richter 2019 ~**g≈0.42** | From week 4, mix domains in practice sets |
| Avoid low-utility | Dunlosky — re-reading/highlighting **low utility** | Summaries = reference; study = retrieve |
| Effort limits | Ericsson deliberate practice — quality collapses if sessions too long | Prefer **2× 90–120 min** deep blocks over 6h mush |
| Sleep | Memory consolidation during sleep (incl. Hu et al. 2020 TMR literature on NREM) | Protect **7–9h**; no all-nighters before mocks/exam |

### Weekly hour template (pick 18, 22, or 25)

| Bucket | ~18h | ~22h | ~25h |
|--------|------|------|------|
| Retrieval (Qs + flash rules) | 7h | 9h | 10h |
| New content | 4.5h | 5.5h | 6h |
| Labs | 3.5h | 4.5h | 5h |
| Error log + spaced review | 3h | 3h | 4h |

**Rest:** 1 lighter day/week (short spaced review only).

---

## 3. Phase architecture

### Phase 1 — Days 1–35: Associate + hands-on floor (~80–100h)

**Why:** Pro stems assume SAA fluency. Profile A without this floor wastes Pro practice on vocabulary.

| Week | Focus | Primary materials | Labs |
|------|-------|-------------------|------|
| 1 | Cloud + IAM + VPC foundations | Official SAA guide, Bonso SAA start, sample Qs | L01–L03 |
| 2 | Compute + storage + LB | Bonso + Wittig | L04–L06 |
| 3 | Databases + resilience + Route 53 | Bonso; Wilkins 6–7 if weak | L07–L08 |
| 4 | Security depth + cost + integration | Bonso; Wilkins 3–5/12–15 as needed | L09 |
| 5 | Timed Associate mocks + remediation | McLaughlin + official samples | Lab cleanup |

**Gate A (by Day 35):** Associate timed mock **≥85%** *or* pass **SAA-C03**. Fail → extend ≤7 days before Pro.

### Phase 2 — Days 36–70: SAP-C02 domain build (~90–110h)

| Days | Sard & Wadia | Domain weight focus | Labs |
|------|--------------|---------------------|------|
| 36–42 | Ch 1–4 | Domain 1 (26%) | L10–L12 |
| 43–52 | Ch 5–10 | Domain 2 (29%) | L13–L15 |
| 53–62 | Ch 11–16 | Domain 3 (25%) | L16–L17 |
| 63–70 | Ch 17–20 | Domain 4 (20%) | L18–L19 |

Daily: Bonso Pro cheat sheets for comparisons. Kankaria only on weak themes. System Design Ch 1/4/5 selectively.

**Gate B (by Day 70):** Mixed Pro timed sets **≥70%** + labs ≥80% complete.

### Phase 3 — Days 71–85: Deliberate practice (~50–60h)

- Prefer **current SAP-C02** mocks (Tutorials Dojo / Skill Builder official practice)
- **4–6** full timed 75Q/180m exams
- Post-mock review = **1.5–2×** exam duration
- Interleave Domains 1+2 every 48–72h (55% combined weight)
- Abound SAP-C01 = optional drills only — **never** Gate evidence

**Gate C:** ≥90% on **2 consecutive** quality mocks; no domain &lt;85%.

### Phase 4 — Days 86–90: Peak / taper

- Light mixed retrieval + decision-table closed-book
- Sleep priority; no new services
- Exam day only if Gate C passed (else extension loop)

---

## 4. Daily session recipe (90–120 min block)

1. **2 min** — yesterday’s decision rules (retrieve)  
2. **40–50 min** — new content *or* lab  
3. **30–40 min** — practice questions (mixed when possible)  
4. **15–20 min** — error log + update Anki/cards  
5. **Optional 5 min** — map miss → official task ID  

---

## 5. Scoring & pacing on exam day

- ~**2.4 minutes** per question average  
- Flag long stems; don’t bleed 8 minutes on one item early  
- Multiple-response: select **all** required; no partial credit  
- Guess if needed (no penalty)  
- Compensatory model: keep moving; near-ceiling still needs balanced domains  

---

## 6. What not to do (evidence-linked)

| Behavior | Why it hurts |
|----------|--------------|
| Highlight-only PDF tours | Low utility (Dunlosky) |
| Only re-read notes before exam | Massing beats spacing short-term, loses long-term (Cepeda/Bjork) |
| Untimed Qs forever | Exam is timed + long stems |
| Trust SAP-C01 mock % | Wrong exam blueprint |
| Skip labs as profile A | Violates AWS target-candidate skill assumptions |
| 8-hour weekend cram replacing sleep | Undermines consolidation + deliberate practice quality |

---

## 7. Citations (read / verify)

1. AWS SAP-C02 Exam Guide — https://d1.awsstatic.com/training-and-certification/docs-sa-pro/AWS-Certified-Solutions-Architect-Professional_Exam-Guide.pdf  
2. AWS — Demystifying exam score — https://aws.amazon.com/blogs/training-and-certification/demystifying-your-aws-certification-exam-score/  
3. Dunlosky et al. (2013) — Improving Students’ Learning With Effective Learning Techniques — *Psychological Science in the Public Interest*  
4. Cepeda et al. (2006) — Distributed practice meta-analysis — *Psychological Bulletin*  
5. Rowland (2014) — Testing effect meta-analysis — *Psychological Bulletin*  
6. Adesope et al. (2017) — Rethinking the Use of Tests meta-analysis — *Review of Educational Research*  
7. Bjork & Bjork — Desirable difficulties (FABBS chapter)  
8. Brunmair & Richter (2019) — Interleaving meta-analysis — *Psychological Bulletin*  
9. Ericsson et al. (1993) — Deliberate practice — *Psychological Review*  
10. Hu et al. (2020) — Sleep TMR meta-analysis — *Psychological Bulletin*  

---

## 8. Related files

- [`GO_NO_GO_GATES.md`](GO_NO_GO_GATES.md)  
- [`ERROR_LOG_TEMPLATE.md`](ERROR_LOG_TEMPLATE.md)  
- [`../labs/LAB_CHECKLIST.md`](../labs/LAB_CHECKLIST.md)  
- [`../references/decision-tables/00_INDEX.md`](../references/decision-tables/00_INDEX.md)
