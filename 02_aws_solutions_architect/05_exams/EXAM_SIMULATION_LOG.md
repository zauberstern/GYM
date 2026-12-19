# 🧪 AWS Solutions Architect — Timed Exam Simulation Log

Enforces [`../plan/GO_NO_GO_GATES.md`](../plan/GO_NO_GO_GATES.md):
- **SAA-C03:** `65` questions in `130 minutes` (Target `>= 800/1000` / `80%+`)
- **SAP-C02:** `75` questions in `180 minutes` (Gate C: `>= 90%` on 2 consecutive quality mocks)

| Mock # | Date | Exam | Source | Score (%) | Scaled | Weakest Domain | Gate Passed? |
| :-: | :--- | :--- | :--- | :---: | :---: | :--- | :---: |
| 1 | `YYYY-MM-DD` | `SAA-C03` | Tutorials Dojo | —% | — | — | `NO` |
| 2 | `YYYY-MM-DD` | `SAP-C02` | Tutorials Dojo | —% | — | — | `NO` |

---

## High-Credibility Practical Architecture Exams (Beyond Multiple-Choice Certs)

> **Why this adds 10× credibility:** Thousands pass AWS multiple-choice exams via dumps; almost none can ship clean, zero-ClickOps IaC under a FinOps + Security + DR audit.

| Practical Exam | Duration | Adversarial Scenario | Hard Pass Condition |
| :--- | :-: | :--- | :--- |
| **EX-AWS-IAC-01: Zero-ClickOps Terraform/CDK Build** | `120 min` | Provision a multi-AZ VPC + private app tier + Aurora + S3 Gateway Endpoint + KMS + least-privilege IAM + CloudTrail strictly via Terraform/CDK (`terraform plan`/`apply` + `tflint`/`checkov`). | `0` console clicks, `0` critical Checkov/IAM wildcard findings, clean `destroy`. |
| **EX-AWS-FINOPS-02: Bill-Shock & DR Audit** | `60 min` | Given a bloated `$45,000/mo` multi-region AWS architecture leaking NAT Gateway data-processing fees, cross-AZ traffic, and over-provisioned `io2` volumes, redesign in an ADR with exact pricing math. | Cut monthly TCO `>= 60%` while raising availability from `99.9%` to `99.99%` and meeting `RPO < 5m / RTO < 15m`. |
