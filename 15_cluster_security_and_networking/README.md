# SEC-701: Cluster Security & Networking

| Group | Units | Planned hours | Result decided by | Evidence tier |
| :--- | :---: | :---: | :--- | :--- |
| Platform track | `9` | `270h` | The Linux Foundation (remotely proctored exams), a public repository with an attack log and a recorded defence | A1R (proctored remotely) |

---

## I. Scope

1. **Why this course exists.** `PLT-501` shows that a cluster can be run. This course shows that one can be run with tenants who do not trust each other, and that every packet between them can be explained.
2. **Two hands-on exams.** CKS (pass mark 67%) covers cluster and system hardening, supply chain security and runtime detection, and requires CKA. CKNE (pass mark 67%, available since 2026-11-10) covers the network plugin, service networking and DNS, traffic management, network policy and encryption, and observability. Both are two hours in a terminal, proctored remotely.
3. **Attacks as tests.** The project publishes eight scripted attacks. Each one must be refused by a named control and must leave a named record. A control that blocks silently, or an alert with nothing blocked, does not count.
4. **Defensive only.** Every script targets the student's own cluster and shows a control working. None is a tool for use against anyone else's system.

---

## II. Course materials

| Stage | Material | Purpose |
| :--- | :--- | :--- |
| **1. Readings** | The Kubernetes security and networking documentation; the CNCF CKS and CKNE curricula; *Container Security* (Liz Rice); *Networking and Kubernetes* (Strong and Lancey); the Cilium, Falco and Sigstore documentation | Networking in quarter 5, security in quarter 6 |
| **2. Lecture notes** | One page per control: what it blocks, what it logs, how it fails | The attack log's first draft |
| **3. Sections** | Packet walks: for a given pod-to-pod or outside-to-pod request, write every hop and rule it meets, then check the answer with `tcpdump` and Hubble | Being able to explain every packet |
| **4. Assignments** | The zero-trust cluster in [`PROJECT.md`](PROJECT.md) and its attack log | The public artifact |
| **5. Exams** | The two simulator sessions included with each exam | Readiness before booking |

---

## III. Topic progression

| Weeks | Strand | Work |
| :-: | :--- | :--- |
| **1-5** | Wire and plugin | Ethernet, IP, TCP, DNS and TLS at packet level; the network plugin's data path with eBPF and no kube-proxy; address management |
| **6-9** | Services and traffic | Service types, CoreDNS, Gateway API, egress gateways, secondary pod interfaces, BGP between the cluster and a router |
| **10-12** | CKNE | Network policy, node and pod encryption, flow observability. Both simulator sessions, then the exam in the assessment week of quarter 5 |
| **13-16** | Hardening | API server and kubelet settings against the CIS benchmark, RBAC, seccomp and AppArmor profiles, sandboxed runtimes |
| **17-20** | Supply chain and runtime | Image signing, bills of materials, scanning, admission control, Falco rules, audit logs. The offline bootstrap from a mirrored registry |
| **21-24** | CKS and assessment | Both simulator sessions, the exam, the attack log published, the recorded defence |

**Order of the two exams.** CKNE first, because quarter 5 is the networking half and CKNE has no prerequisite. CKS second: it needs CKA, which `PLT-501` sits in quarter 1. CKA is valid for two years, and the Linux Foundation extends it to match a later CKS, so the gap is safe if CKS is sat by quarter 6.

**Where it runs.** On virtual machines on one computer, using the tuned host from `LNX-601`. Nothing here needs a cloud account.

---

## IV. Completion and outside assessment

- **Pass bar:** CKS passed and CKNE passed (Linux Foundation pass mark 67% each), each with a certificate ID anyone can check; plus a public repository for a zero-trust, multi-tenant cluster that builds from one command, including from a mirrored registry with no internet, with a published log of eight scripted attacks, each blocked by a named control and recorded by a named alert or flow record; plus one recorded defence in which the public beacon picks one of the eight attacks and it is run live.
- **Stretch:** The same eight attacks run against the PLT-501 platform on AWS, with the differences written up.
- **Readiness check before the outside assessment:** Both exam simulator sessions at 80% or higher before booking CKS, and again before booking CKNE; every attack in the log runs from one command.
- **Recorded defences needed:** 1 general defence: one of the eight attacks run live. It is registered before it starts and published whether it passes or fails.
- **Pass mark for the defence:** The picked attack is run live and is both blocked and recorded: the admission, network or runtime control refuses it, and the matching alert or flow record is shown on screen. The list the beacon picks from is in [`00_ADVANCED_PROBLEMS.md`](../00_ADVANCED_PROBLEMS.md#sec-701).
- **The project:** [`PROJECT.md`](PROJECT.md) states what is built, what is measured and what must be published. The code lives in its own public repository, never inside this one.
- **Reading units and tests:** [`reading/SEC-701/`](../reading/SEC-701/README.md). Each core source is split into units with a closed-book test; `make reading` shows which are open.
- **Where the result is recorded:** [`ledger/external_proofs.json`](../ledger/external_proofs.json), with a link anyone can open. Units count as earned only once that link exists. See [`00_REQUIREMENTS.md`](../00_REQUIREMENTS.md).
- **How the track fits together:** [`00_PLATFORM_TRACK.md`](../00_PLATFORM_TRACK.md).
