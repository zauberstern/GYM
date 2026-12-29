# Track 11 (`RES-901`): The 4 Research Review Gates

> **Structure:** Modelled on Tsinghua IIIS/DCST's 4 non-coursework graduation gates: the single highest bar in graduate CS.

---

## Mandatory Examination & Defense Gates

| Gate | Duration / Format | Adversarial Evaluation Rubric | Pass Threshold |
| :--- | :--- | :--- | :--- |
| **Gate 1: Admission Comprehensive Exam** | `120 min` closed written + `30 min` recorded oral with an AI model asking the questions | Broad undergraduate-to-grad fundamentals across Systems, Algorithms, Databases, OS, and Probability. | `>= 85%` written against the published key |
| **Gate 2: Oral Qualification Exam** | `60 min` formal proposal defense | Defend your 10-page LaTeX proposal (`R02`), novel hypotheses, and preliminary experimental/theoretical evidence against hostile critique from an AI model, recorded. | Every objection answered in writing afterwards |
| **Gate 3: Pre-Defense & Artifact Reproducibility Audit** | Live cold-machine reproduction | A clean machine (fresh CI runner or container) runs your artifact (`R03`) from scratch and reproduces headline latency/throughput/accuracy claims within `±5%`. | `100%` reproducible figures |
| **Gate 4: Recorded Public Defence** | `90 min` recorded defence, opened with `gym_commit.py defence-open --course RES-901` | The public beacon picks a figure to reproduce live and the claims to defend; an AI model asks the questions. Published unedited. | Figure reproduced within `±5%`; recording public and timestamped |
