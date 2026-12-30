# PLT-501 project: a platform that survives being broken

A self-managed Kubernetes platform on AWS that keeps a stateful service correct through five scripted failures, with every number published. The repository is public and separate from this one.

A cluster that serves `200 OK` proves nothing in 2027: a model can generate one in minutes. What a model cannot generate is a record of a stateful system that was attacked, lost nothing it had acknowledged, and left raw telemetry, real debugging notes and a real bill behind.

## What is built

| Layer | Contents | Trains for |
| :--- | :--- | :--- |
| 1. AWS foundation | A network across three zones with public, private and isolated subnets; a network load balancer in front of the API servers; auto scaling groups (on-demand control plane, Spot workers on Graviton); KMS encryption; least-privilege IAM roles; gateway and interface endpoints with a NAT gateway that can be switched off; `gp3` volumes; a versioned archive bucket with Object Lock and a TLS-only policy | SAA-C03: secure, resilient, high-performing and cost-optimised architectures |
| 2. Terraform | Local modules `bootstrap`, `network`, `cluster` and `dr-archive`; an S3 backend with the native lock file (`use_lockfile = true`), with delete permission limited to the lock object; ephemeral values and write-only arguments so that no credential is written to state; `create_before_destroy` and `depends_on` where order matters; `validation` and `check` blocks; one documented refactor using `moved`, `removed` and `import` | Terraform Associate (004): configuration, modules, state, and maintaining infrastructure |
| 3. Kubernetes | kubeadm with three control-plane nodes and workers in every zone; Cilium or Calico with default-deny network policy; the EBS storage driver with storage classes that differ in binding mode and reclaim policy; Gateway API in place of Ingress; the `restricted` Pod Security Standard; RBAC; PodDisruptionBudgets; every component installed with Helm or Kustomize and no console clicks | CKA: troubleshooting 30%, cluster architecture 25%, services and networking 20%, workloads and scheduling 15%, storage 10% |
| 4. Operator and service | An operator of 400 to 700 lines in Rust (`kube-rs`) or Go (`controller-runtime`) for one custom resource. It reconciles a StatefulSet, Service, NetworkPolicy, HTTPRoute, PodDisruptionBudget and volume claims, with leader election, finalizers, optimistic concurrency and status conditions `Ready`, `Degraded` and `BackupVerified`. The service it runs is a small double-entry ledger on replicated PostgreSQL with write-ahead log archiving to S3 | Beyond the exams: CKA asks only for installing and configuring operators |

**Why kubeadm and not EKS.** EKS hides the control plane, etcd and node bootstrap, which are what CKA tests and what the game days break. EKS also charges for an idle control plane. The repository's first decision record says when EKS would be the right choice in production.

**The backup check.** A backup that has never been restored is an assumption. On a schedule, the operator restores the newest snapshot and log into a scratch namespace, runs the invariant query against it, writes the verified time and the data-loss window to `.status.lastVerifiedRPO`, and deletes the scratch pod.

## The verifier

A small client that runs outside the cluster. It sends concurrent transfers between accounts, each with a sequence number and an idempotency key, and records every acknowledgement. Two invariants must hold at all times and after every recovery:

1. The sum of all balances is zero.
2. Every write the service acknowledged is readable.

It writes a machine-readable summary: writes acknowledged, writes found after recovery, invariant violations, requests retried, recovery time (first failed request to first success) and data-loss window.

## Five game days

Each is one command (`make game-day N=1`), run under load from the verifier, and each gets a postmortem in `game-days/` with the commands, the verifier's summary, latency curves, exported dashboards, and what went wrong on the first attempt.

| No. | Failure | What must be shown |
| :-: | :--- | :--- |
| 1 | The leading control-plane node is terminated; then etcd is wiped on a quorum and restored from the encrypted snapshot in S3 | Workloads kept serving while the API was down; time until the API answered again |
| 2 | A minor version upgrade, node by node, with drain and uncordon | Zero failed requests, or the exact cause of each one and the fix |
| 3 | A Spot interruption, then all traffic to one zone blocked at the network layer | Why a single-zone volume cannot follow its pod; how replication and spread constraints recovered the service |
| 4 | Asymmetric packet loss and a partition, a broken network policy, and DNS or a route sabotaged | The service refused conflicting writes or failed closed; the trace from symptom to cause with `kubectl`, `dig` and `tcpdump` |
| 5 | `terraform destroy` on everything except the state and archive bucket, then a rebuild from nothing | Wall-clock rebuild time; zero acknowledged writes lost; `terraform plan -refresh-only` reports no drift |

## What must be published

| File | Contents |
| :--- | :--- |
| `game-days/NN-*.md` | The five postmortems with the verifier's output, not a sentence saying it worked |
| `docs/failures.md` | What broke while building, with the raw error text: permission errors on the lock object, certificate names behind the load balancer, volumes stuck after an unclean shutdown |
| `docs/cost.md` | Hourly cost running and idle from the real bill; NAT gateway against endpoints; on-demand against Spot. A budget alarm, and `make down` removes everything billable |
| `docs/adr/` | Four or five half-page decision records: kubeadm or EKS; the native lock file or DynamoDB; Gateway API or Ingress; log shipping with replication or volume snapshots alone |
| `Makefile` | `make up`, `make game-day N=`, `make verify`, `make down` |

## Acceptance checks

- [ ] `make up` builds the platform in an empty account from a clean clone.
- [ ] Each game day ends with zero invariant violations and zero acknowledged writes lost.
- [ ] Each postmortem states a measured recovery time and data-loss window.
- [ ] `terraform plan -refresh-only` reports no drift after game day 5.
- [ ] No secret appears in state, in the repository or in its history.
- [ ] `make down` leaves only the state and archive bucket.

## Budget

The cluster exists only while it is being worked on. The spending target for the whole project is USD 25 to 60, taken from the plan this course was built from and not yet measured; `docs/cost.md` replaces it with the real figure. Set the budget alarm before the first `make up`.

## Links to other courses

- `CLD-502`: layer 1 is the SAA-C03 syllabus applied. Its labs and this project share one AWS account and one Terraform style.
- `SYS-601`: the platform may host that course's public service for its 90 days (this course's stretch goal). The game days here and the failure labs there are separate deliverables and are not counted twice.
- `DBS-701`: once the storage engine passes its crash-recovery tests, it may replace PostgreSQL as the stateful service.
- `SEC-701`: its eight attacks can be rerun against this platform.
