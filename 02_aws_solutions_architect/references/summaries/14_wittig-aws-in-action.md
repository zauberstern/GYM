# Summary: Wittig & Wittig — Amazon Web Services in Action (3rd Ed.)

| Field | Value |
|-------|-------|
| **Source** | `prep material/The Wittigs - AWS in Action (Manning).pdf` |
| **Authors** | Andreas Wittig, Michael Wittig |
| **Pages** | ~554 |
| **Exam relevance** | Hands-on AWS skills (Free Tier oriented) |
| **Priority** | **P1 Labs** |
| **Passes** | Days 1–70 lab-driven chapters (not cover-to-cover theory) |

---

## 1. Exam relevance

Builds the **procedural memory** Pro exams assume. Reading alone fails profile A; this book supplies concrete build paths for compute, networking, IAM, automation, storage, containers, deployments.

---

## 2. Content map (brief contents)

### Part 1 — Getting started
1. What is Amazon Web Services?  
2. WordPress in 15 minutes (quick win)

### Part 2 — Virtual infrastructure (computers & networking)
3. EC2 virtual machines (incl. EIP, ENI themes)  
4. Programming infrastructure: CLI, SDKs, CloudFormation  
5. Securing systems: IAM, security groups, VPC  
6. Automating ops with Lambda  

### Part 3+ — Storing data & beyond (book continues through)
- Storage and database patterns
- Architecture automation
- Deployment (CodeDeploy, Packer, CloudFormation)
- Containers: App Runner, ECS, Fargate
- Additional operational chapters through later parts (see in-book brief contents / service table)

### Services table (front of book)
Maps EC2, Lambda, App Runner, ECS, Fargate, VPC, SG, IAM, CLI/SDK, CloudFormation, CodeDeploy, etc. to sections — use as lab index.

---

## 3. High-yield labs for SAP-C02 path

| Lab theme | Why for Pro |
|-----------|-------------|
| VPC + SG + IAM | Domain 1–2 security/network baseline |
| CloudFormation stacks | Domain 2.1 / 3.5 deployment |
| Multi-AZ app + RDS | Reliability / BC |
| Lambda automation | Ops excellence |
| ECS/Fargate intro | Modernization Domain 4 |
| CloudFront / HA patterns | Performance / resilience |

Map each completed build to `labs/LAB_CHECKLIST.md` IDs.

---

## 4. How to use

- **Do chapters as labs**, not as passive reading
- After each lab: write 5 bullet “design choices I made and why”
- Prefer Free Tier regions; set **Budgets alarm day 1**

---

## 5. Caveats

- Manning 3rd ed. (2023) — APIs/UI drift; adapt to current console
- Not an exam Q bank — pair with Bonso/Sard retrieval
