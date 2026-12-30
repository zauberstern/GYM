# PLT-501: Infrastructure as Code & Kubernetes

| Group | Units | Planned hours | Result decided by | Evidence tier |
| :--- | :---: | :---: | :--- | :--- |
| Platform track | `8` | `240h` | HashiCorp and the Linux Foundation (remotely proctored exams), a public platform repository and a recorded defence | A1R (proctored remotely) |

---

## I. Scope

1. **Why this course exists.** Cloud, infrastructure as code and Kubernetes are the three skills most backend, platform and data postings ask for by name. `CLD-502` supplies the first with SAA-C03; this course supplies the other two with the Terraform Associate (004) and CKA exams, and one project that uses all three.
2. **Two exams of different kinds.** Terraform Associate is a one-hour multiple-choice exam on Terraform 1.12; HashiCorp does not publish its pass mark. CKA is a two-hour hands-on exam in a terminal with a pass mark of 66%. Both are proctored remotely, which is why the course sits in tier A1R and also needs a recorded defence.
3. **A platform that is broken on purpose.** A working cluster proves little, because a model can generate one. The project is a self-managed, three-zone cluster on AWS that keeps a stateful service correct through five scripted failures, with the numbers published. The cluster is built with kubeadm on EC2, not EKS, because CKA tests the control plane, etcd and node bootstrap that EKS hides.
4. **What goes beyond the exams.** CKA asks a candidate to install and configure operators, not to write one. The custom operator and the invariant verifier are systems code that the exam does not cover and the project requires.

---

## II. Course materials

| Stage | Material | Purpose |
| :--- | :--- | :--- |
| **1. Readings** | The Terraform documentation and HashiCorp's exam content list for 004; the Kubernetes documentation (Concepts and Tasks) and the CNCF CKA curriculum; *Kubernetes the Hard Way* (Kelsey Hightower); the etcd disaster recovery guide; the Kubebuilder book or the kube-rs guide | One primary source per exam objective, all free |
| **2. Lecture notes** | One page per exam objective, written from memory after the reading unit is passed | The exam objectives in the student's own words |
| **3. Sections** | Timed terminal drills: 10 CKA-style tasks in 60 minutes on a throwaway cluster; every miss becomes a review card | Speed with `kubectl`, `kubeadm`, `etcdctl` and `crictl` under the exam clock |
| **4. Assignments** | The platform project in [`PROJECT.md`](PROJECT.md): four layers and five game days | The public artifact |
| **5. Exams** | Two timed Terraform practice exams; the two simulator sessions included with CKA | Readiness before booking |

---

## III. Topic progression

| Weeks | Strand | Work |
| :-: | :--- | :--- |
| **1-3** | AWS foundation | Shared with `CLD-502`, which sits SAA-C03 in week 3: the three-zone network, load balancer, IAM roles and the archive bucket, written as Terraform from the first day |
| **4-5** | Terraform | State, the S3 backend with its native lock file, modules, ephemeral values and write-only arguments, `moved`, `removed` and `import` blocks, `check` and `validation`. Terraform Associate is sat in week 5 |
| **6-8** | Kubernetes | kubeadm with three control-plane nodes, the network plugin with default-deny policy, storage classes, Gateway API, RBAC, Pod Security Standards, Helm and Kustomize. Daily terminal drills |
| **9-10** | Operator and verifier | The custom resource, the reconcile loop with finalizers and status conditions, the backup-restore check, and the verifier client that drives writes and checks the invariant |
| **10-11** | CKA | Both simulator sessions, then the exam. Game days 1 and 2 (control-plane loss, version upgrade) double as revision for the two heaviest exam domains |
| **12** | Assessment week | Game day 3, and the first three postmortems published |
| **13-24** | Quarter 2 at 4 hours a week | Game days 4 and 5, the cost table, the decision records, and the recorded defence |

**Order of the three exams.** SAA-C03 first (week 3), because passing it gives a 50% voucher for the next AWS exam, which `CLD-502` uses for SAP-C02. Terraform second, because the platform is written in it. CKA last, after the cluster has been built and broken at least twice.

**Booking.** Neither SAA-C03 nor Terraform Associate includes a free retake; CKA includes one. Each exam is registered in the commitment register before its date, and a fail stays on the record.

**Version drift.** On 2026-12-30 the Terraform exam covered 1.12 while the current release was 1.17, and CKA tested Kubernetes 1.37 while *Kubernetes the Hard Way* targeted 1.32. Build the project on the exam's versions and note any difference in the repository.

---

## IV. Completion and outside assessment

- **Pass bar:** HashiCorp Terraform Associate (004) passed and CKA passed (Linux Foundation pass mark 66%), each with a public badge or a certificate ID anyone can check; plus a public repository for a self-managed, three-zone Kubernetes platform on AWS built only from Terraform, with a custom operator, an outside invariant verifier and five published game days, each with its commands, measured recovery time, measured data loss and zero invariant violations; plus one recorded defence in which the public beacon picks one of the five game days and it is rerun live.
- **Stretch:** The platform hosts the SYS-601 public service for its 90 days, and the DBS-701 engine replaces PostgreSQL as the stateful service.
- **Readiness check before the outside assessment:** Two timed Terraform practice exams at 80% or higher, and both exam simulator sessions for CKA at 80% or higher, before booking each exam.
- **Recorded defences needed:** 1 general defence: a game day rerun live. It is registered before it starts and published whether it passes or fails.
- **Pass mark for the defence:** The picked game day runs from its one command on camera, and the verifier's summary shows zero invariant violations, every acknowledged write readable after recovery, and a recovery time no worse than twice the published one. The list the beacon picks from is in [`00_ADVANCED_PROBLEMS.md`](../00_ADVANCED_PROBLEMS.md#plt-501).
- **The project:** [`PROJECT.md`](PROJECT.md) states what is built, what is measured and what must be published. The code lives in its own public repository, never inside this one.
- **Reading units and tests:** [`reading/PLT-501/`](../reading/PLT-501/README.md). Each core source is split into units with a closed-book test; `make reading` shows which are open.
- **Where the result is recorded:** [`ledger/external_proofs.json`](../ledger/external_proofs.json), with a link anyone can open. Units count as earned only once that link exists. See [`00_REQUIREMENTS.md`](../00_REQUIREMENTS.md).
- **How the track fits together:** [`00_PLATFORM_TRACK.md`](../00_PLATFORM_TRACK.md).
