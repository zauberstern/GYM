# PLT-501: Reading and Problem Sets

Generated from [`literature/PLT-501.json`](../../literature/PLT-501.json). Course page: [`13_platform_engineering/README.md`](../../13_platform_engineering/README.md). How a unit is worked: [`reading/README.md`](../README.md).

The reading serves two outside exams, Terraform Associate (004) and the hands-on CKA, and the platform project with its five game days. Terraform and Kubernetes administration are read from the official documentation in Q1; operators and etcd recovery follow in Q2, when the operator is written and a game day is rerun live for the recorded defence.

5 core source(s), 9 units, 50 of the course's 240 hours. A sitting is 15 points; 12 passes.

## Sources

| Source | Authors | Kind | Tier | Why it is listed | Reading guide |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [Terraform Documentation: Terraform Language and Terraform CLI](tf_docs.md) | HashiCorp | course | Core | The primary text for the Terraform Associate (004) exam and for every Terraform feature the platform repository uses. |  |
| [Kubernetes Documentation: Concepts and Tasks](k8s_docs.md) | The Kubernetes Authors | course | Core | The only reference allowed during the CKA exam, so it is read in the order of the CKA domains and navigated until every task page is found within seconds. |  |
| [Kubernetes the Hard Way](kthw.md) | Kelsey Hightower | course | Core | Builds a cluster by hand, one certificate and one binary at a time, which is what troubleshooting in the CKA exam and in the game days draws on. |  |
| [etcd Documentation: Disaster recovery](etcd_recovery.md) | The etcd Authors | paper | Core | The authoritative procedure for the first and fifth game days: snapshot, restore, and what a restore does to revisions and membership. |  |
| [The Kubebuilder Book](kubebuilder_book.md) | The Kubebuilder Authors (Kubernetes SIG API Machinery) | book | Core | The standard free text on writing a controller with controller-runtime: reconcile loops, finalizers, status and the manager, which the project's operator is built from. |  |
| Terraform Associate (004) Exam Content List | HashiCorp | standard | Reference | The eight objectives of the first exam, tested on Terraform 1.12; the two Terraform units cite them by number. |  |
| Certified Kubernetes Administrator (CKA) Exam Curriculum | Cloud Native Computing Foundation | standard | Reference | The domains and weights of the second exam and the Kubernetes release it runs on; published in the cncf/curriculum repository. |  |
| Killer Shell CKA Simulator | Killer Shell | course | Reference | The two simulator sessions included with the CKA booking, which the readiness check counts; results are logged as scores. |  |
| Kubernetes in Action | Marko Luksa | book | Reference | Explains the internals behind the documentation pages (Manning); opened when a CKA topic stays unclear after the task page. |  |
| Terraform: Up & Running | Yevgeniy Brikman | book | Reference | Module layout, state isolation and testing practice for the platform repository (O'Reilly, third edition); it predates the newer language blocks, so the documentation decides. |  |
| Programming Kubernetes | Michael Hausenblas and Stefan Schimanski | book | Reference | API machinery, informers and work queues in depth (O'Reilly, 2019); consulted when the operator's behaviour needs explaining below controller-runtime. |  |
| kube-rs Documentation | The kube-rs Authors | course | Reference | The controller guide at kube.rs, needed if the operator is written in Rust instead of with controller-runtime. |  |
| Gateway API Documentation | Kubernetes SIG Network | course | Reference | The resource model and the API reference at gateway-api.sigs.k8s.io for the project's ingress path. |  |
| Cilium Documentation | The Cilium Authors | course | Reference | Installation on kubeadm, network policy enforcement and Hubble at docs.cilium.io; used for the default-deny setup and the partition game day. |  |
| AWS Well-Architected Framework | Amazon Web Services | paper | Reference | The reliability pillar's terms for recovery time and recovery point objectives, used in the game day reports. |  |

## Core sources, unit by unit

### Terraform Documentation: Terraform Language and Terraform CLI

HashiCorp. developer.hashicorp.com/terraform, read for Terraform 1.12, the version the 004 exam tests; pointers use page and section titles. Free online: https://developer.hashicorp.com/terraform/docs. Unit pointers: from memory, to be confirmed on first use. Prepares: the outside exam or platform, the readiness check, the public artifact.

[Assignment sheets](tf_docs.md) · [test forms](tf_docs.tests.md) · [answer key](tf_docs.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `PLT-501/tf_docs/u01` | [State, the S3 backend and locking](tf_docs.md#u01) | Terraform Language: Backend block configuration and the S3 backend page (sections State Storage, State Locking, Permissions Required); the State pages on purpose, locking, sensitive data and workspaces. Terraform CLI: the commands init, plan, apply, state and force-unlock. Objectives 2d, 3 and 6 of the Terraform Associate (004) list | 6 | Q1, week 2 |
| `PLT-501/tf_docs/u02` | [Modules, refactoring blocks, checks and ephemeral values](tf_docs.md#u02) | Terraform Language: Modules (sources, version constraints, input variables and outputs); the moved, removed and import blocks; custom conditions (validation, precondition, postcondition) and check blocks; Manage sensitive data, sections Ephemeral resources and Write-only arguments. Objectives 4g, 4h, 5 and 7a of the Terraform Associate (004) list | 6 | Q1, week 4 |

### Kubernetes Documentation: Concepts and Tasks

The Kubernetes Authors. kubernetes.io/docs for the Kubernetes release named in the CNCF CKA curriculum at the time of booking; pointers use page titles. Free online: https://kubernetes.io/docs/home/. Unit pointers: from memory, to be confirmed on first use. Prepares: the outside exam or platform, the readiness check, the public artifact.

[Assignment sheets](k8s_docs.md) · [test forms](k8s_docs.tests.md) · [answer key](k8s_docs.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `PLT-501/k8s_docs/u01` | [Control plane, kubeadm high availability and etcd quorum](k8s_docs.md#u01) | Concepts: Cluster Architecture (Nodes, Communication between Nodes and the Control Plane, Leases). Tasks and setup pages: Creating Highly Available Clusters with kubeadm, Options for Highly Available Topology, Operating etcd clusters for Kubernetes (sections Replacing a failed etcd member, Backing up an etcd cluster, Restoring an etcd cluster). CKA domains Cluster Architecture, Installation and Configuration, and Troubleshooting | 6 | Q1, week 5 |
| `PLT-501/k8s_docs/u02` | [Scheduling, workloads and disruption budgets](k8s_docs.md#u02) | Concepts: Scheduling, Preemption and Eviction (Assigning Pods to Nodes, Taints and Tolerations, Pod Topology Spread Constraints); Workloads (Deployments, StatefulSets, DaemonSets, Disruptions); Resource Management for Pods and Containers. Tasks: Safely Drain a Node, Specifying a Disruption Budget for your Application. CKA domain Workloads and Scheduling | 6 | Q1, week 7 |
| `PLT-501/k8s_docs/u03` | [Services, DNS, network policy and the Gateway API](k8s_docs.md#u03) | Concepts: Services, Load Balancing, and Networking (Service, EndpointSlices, DNS for Services and Pods, Network Policies, Gateway API). Tasks: Declare Network Policy, Debugging DNS Resolution, Debug Services. CKA domain Services and Networking | 6 | Q1, week 8 |
| `PLT-501/k8s_docs/u04` | [Storage, RBAC, Pod Security Standards and cluster upgrades](k8s_docs.md#u04) | Concepts: Storage (Persistent Volumes, Storage Classes, Volume Snapshots); Security (Pod Security Standards, Pod Security Admission). Reference: Using RBAC Authorization, Version Skew Policy. Tasks: Upgrading kubeadm clusters, Enforce Pod Security Standards with Namespace Labels. CKA domains Storage, and Cluster Architecture, Installation and Configuration | 6 | Q1, week 10 |

### Kubernetes the Hard Way

Kelsey Hightower. GitHub repository kelseyhightower/kubernetes-the-hard-way, main branch as read in December 2026 (Kubernetes v1.32.x, etcd v3.6.x, containerd v2.1.x); thirteen labs, cited by title. Free online: https://github.com/kelseyhightower/kubernetes-the-hard-way. Unit pointers: checked against the publisher's or author's page. Prepares: the outside exam or platform, the public artifact.

[Assignment sheets](kthw.md) · [test forms](kthw.tests.md) · [answer key](kthw.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `PLT-501/kthw/u01` | [Certificates, kubeconfigs and bootstrapping by hand](kthw.md#u01) | Labs Provisioning the CA and Generating TLS Certificates, Generating Kubernetes Configuration Files for Authentication, Generating the Data Encryption Config and Key, Bootstrapping the etcd Cluster, Bootstrapping the Kubernetes Control Plane, Bootstrapping the Kubernetes Worker Nodes, and Smoke Test | 6 | Q1, week 11 |

### etcd Documentation: Disaster recovery

The etcd Authors. etcd v3.5 documentation, Operations guide, page Disaster recovery. Free online: https://etcd.io/docs/v3.5/op-guide/recovery/. Unit pointers: checked against the publisher's or author's page. Prepares: the public artifact, the recorded defence.

[Assignment sheets](etcd_recovery.md) · [test forms](etcd_recovery.tests.md) · [answer key](etcd_recovery.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `PLT-501/etcd_recovery/u01` | [Snapshot, restore and measured data loss](etcd_recovery.md#u01) | Sections Snapshotting the keyspace, Status of a snapshot, Restoring a cluster, Restoring with revision bump, Restoring with updated membership, and End-2-End Example | 4 | Q2, week 6 |

### The Kubebuilder Book

The Kubebuilder Authors (Kubernetes SIG API Machinery). Online book at book.kubebuilder.io, current online release; pointers use section titles. Free online: https://book.kubebuilder.io. Unit pointers: from memory, to be confirmed on first use. Prepares: the public artifact, the recorded defence.

[Assignment sheets](kubebuilder_book.md) · [test forms](kubebuilder_book.tests.md) · [answer key](kubebuilder_book.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `PLT-501/kubebuilder_book/u01` | [Reconcile loops, finalizers, status conditions and leader election](kubebuilder_book.md#u01) | Architecture Concept Diagram; Tutorial: Building CronJob, the sections on implementing a controller and on the main function with its manager options; Reference: Using Finalizers, Good Practices, Watching Resources | 4 | Q2, week 11 |
