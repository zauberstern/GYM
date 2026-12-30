# SEC-701: Reading and Problem Sets

Generated from [`literature/SEC-701.json`](../../literature/SEC-701.json). Course page: [`15_cluster_security_and_networking/README.md`](../../15_cluster_security_and_networking/README.md). How a unit is worked: [`reading/README.md`](../README.md).

The reading prepares the two hands-on Linux Foundation exams and the recorded defence, and supplies the packet-level and policy-level reasoning behind the zero-trust cluster and its attack log. Networking is read in Q5 and security in Q6; four sources are worked through and the rest are consulted.

4 core source(s), 10 units, 56 of the course's 270 hours. A sitting is 15 points; 12 passes.

## Sources

| Source | Authors | Kind | Tier | Why it is listed | Reading guide |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [Networking and Kubernetes: A Layered Approach](strong_lancey.md) | James Strong and Vallery Lancey | book | Core | Builds cluster networking from the wire upwards: TCP/IP, Linux routing and netfilter, namespaces and CNI, then Services, DNS and ingress, which is the order the project is debugged in. |  |
| [Cilium documentation](cilium_docs.md) | The Cilium Authors | course | Core | The project's datapath: service handling without kube-proxy, identity-based policy up to layer 7, and the Hubble flow records that serve as the detection evidence in the attack log. |  |
| [Container Security: Fundamental Technology Concepts that Protect Containerized Applications](rice.md) | Liz Rice | book | Core | Explains from the kernel upwards what isolates a container and how each layer fails, which is what the system hardening, supply chain and runtime security domains of CKS test and what the attack log has to argue. |  |
| [Kubernetes documentation: Security concepts, with the auditing and network policy pages](k8s_docs.md) | The Kubernetes Authors | course | Core | The only material open during the CKS sitting, and the authority for RBAC, Pod Security admission, audit policy, component hardening and NetworkPolicy semantics. |  |
| Certified Kubernetes Security Specialist (CKS) curriculum | Cloud Native Computing Foundation and The Linux Foundation | standard | Reference | The official list of exam domains and their weights; every unit is checked against it before the readiness sessions. |  |
| CIS Kubernetes Benchmark | Center for Internet Security | standard | Reference | The numbered component settings that kube-bench reports against; consulted for the exact flag behind each finding. |  |
| Kubernetes Hardening Guide | National Security Agency and Cybersecurity and Infrastructure Security Agency | standard | Reference | A second, threat-ordered view of the same hardening ground, used to check that the attack log covers each threat class. |  |
| Hacking Kubernetes: Threat-Driven Analysis and Defense | Andrew Martin and Michael Hausenblas | book | Reference | Threat models per cluster component; consulted when choosing and justifying the eight scripted attacks. |  |
| Computer Networking: A Top-Down Approach | James F. Kurose and Keith W. Ross | book | Reference | Background on DNS, TCP, routing and BGP when a unit assumes more than the first chapter of the networking book gives. |  |
| TCP/IP Illustrated, Volume 1: The Protocols | Kevin R. Fall and W. Richard Stevens | book | Reference | Packet-by-packet reference for reading captures: TCP state, retransmission, path MTU discovery, ICMP and DNS messages. |  |
| Gateway API documentation | Kubernetes SIG Network | course | Reference | The authority for route attachment, ReferenceGrant and status conditions used in the tenant routing of the project. |  |
| Falco documentation | The Falco Authors | course | Reference | Rule syntax, default macros and supported fields for the runtime detections in the attack log. |  |
| Sigstore documentation (Cosign) | The Sigstore Authors | course | Reference | Signing, verification and attestation commands, and how signatures are stored and copied to a mirrored registry. |  |
| SLSA specification: Supply-chain Levels for Software Artifacts | The SLSA Authors, Open Source Security Foundation | standard | Reference | Defines provenance and the build levels that the project's signed supply chain is described against. |  |

## Core sources, unit by unit

### Networking and Kubernetes: A Layered Approach

James Strong and Vallery Lancey. O'Reilly, 2021, first edition; six chapters. To buy or borrow. Unit pointers: from memory, to be confirmed on first use. Prepares: the outside exam or platform, the public artifact.

[Assignment sheets](strong_lancey.md) · [test forms](strong_lancey.tests.md) · [answer key](strong_lancey.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `SEC-701/strong_lancey/u01` | [The wire: Ethernet, IP, TCP, TLS and reading a capture](strong_lancey.md#u01) | Chapter 1, Networking Introduction: the layered models, Ethernet, IP, TCP and UDP, TLS, and the `tcpdump` examples | 6 | Q5, week 3 |
| `SEC-701/strong_lancey/u02` | [Linux networking: routing, netfilter, iptables, nftables and conntrack](strong_lancey.md#u02) | Chapter 2, Linux Networking: network interfaces, bridges, the routing table, netfilter hooks, conntrack, iptables tables and chains, IPVS and eBPF | 6 | Q5, week 5 |
| `SEC-701/strong_lancey/u03` | [Network namespaces, CNI, overlays, MTU and secondary interfaces](strong_lancey.md#u03) | Chapter 3, Container Networking Basics, and chapter 4, Kubernetes Networking Introduction: namespaces and veth pairs, bridge and overlay modes, the CNI specification and plugins, NetworkPolicy | 6 | Q5, week 8 |
| `SEC-701/strong_lancey/u04` | [Services, cluster DNS, and Gateway API across namespaces](strong_lancey.md#u04) | Chapter 5, Kubernetes Networking Abstractions: Services and endpoints, headless Services, DNS, ingress and service mesh; read with the Gateway API documentation listed as a reference | 5 | Q5, week 10 |

### Cilium documentation

The Cilium Authors. Stable version online, sections Networking (Kubernetes Networking, eBPF Datapath), Security (Overview of Network Policy) and Observability (Network Observability with Hubble). Free online: docs.cilium.io. Unit pointers: checked against the publisher's or author's page. Prepares: the public artifact, the recorded defence.

[Assignment sheets](cilium_docs.md) · [test forms](cilium_docs.tests.md) · [answer key](cilium_docs.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `SEC-701/cilium_docs/u01` | [Cilium: services without kube-proxy, identity policy and Hubble flows](cilium_docs.md#u01) | Networking: Kubernetes Networking, the page Kubernetes Without kube-proxy, and eBPF Datapath; Security: Overview of Network Policy (layer 3, layer 4, layer 7 and DNS-based rules); Observability: Network Observability with Hubble | 5 | Q5, week 11 |

### Container Security: Fundamental Technology Concepts that Protect Containerized Applications

Liz Rice. O'Reilly, 2020, first edition; 14 chapters. To buy or borrow. Unit pointers: from memory, to be confirmed on first use. Prepares: the outside exam or platform, the recorded defence.

[Assignment sheets](rice.md) · [test forms](rice.tests.md) · [answer key](rice.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `SEC-701/rice/u01` | [What a container is: capabilities, cgroups and namespaces](rice.md#u01) | Chapters 1 to 4: Container Security Threats; Linux System Calls, Permissions, and Capabilities; Control Groups; Container Isolation | 5 | Q6, week 2 |
| `SEC-701/rice/u02` | [Strengthening isolation: seccomp, AppArmor, sandboxed runtimes and runtime detection](rice.md#u02) | Chapter 8, Strengthening Container Isolation; chapter 9, Breaking Container Isolation; chapter 13, Container Runtime Protection; read with the Falco documentation listed as a reference | 6 | Q6, week 5 |
| `SEC-701/rice/u03` | [Images, vulnerabilities, signatures, admission and secrets](rice.md#u03) | Chapter 6, Container Images; chapter 7, Software Vulnerabilities in Images; chapter 11, Securely Connecting Components with TLS; chapter 12, Passing Secrets to Containers; read with the Sigstore and Kyverno documentation and the SLSA specification listed as references | 6 | Q6, week 7 |

### Kubernetes documentation: Security concepts, with the auditing and network policy pages

The Kubernetes Authors. Online documentation for the current release: Concepts, Security (pages as listed in the unit pointers); Tasks, Debug, Auditing; Concepts, Services and Networking, Network Policies. Free online: kubernetes.io/docs/concepts/security. Unit pointers: checked against the publisher's or author's page. Prepares: the outside exam or platform, the readiness check.

[Assignment sheets](k8s_docs.md) · [test forms](k8s_docs.tests.md) · [answer key](k8s_docs.key.md)

| Unit | Title | Where in the source | Hours | Planned |
| :--- | :--- | :--- | :-: | :--- |
| `SEC-701/k8s_docs/u01` | [Access to the API: authentication, RBAC, admission and the Pod Security Standards](k8s_docs.md#u01) | Concepts, Security: Controlling Access to the Kubernetes API; Role Based Access Control Good Practices; Service Accounts; Pod Security Standards; Pod Security Admission. Reference: Using RBAC Authorization | 6 | Q6, week 10 |
| `SEC-701/k8s_docs/u02` | [Hardening the cluster: component settings, audit policy and default-deny NetworkPolicy](k8s_docs.md#u02) | Concepts, Security: Security Checklist; Kubernetes API Server Bypass Risks; Security For Linux Nodes. Tasks, Debug: Auditing. Concepts, Services and Networking: Network Policies. Read with the CIS Kubernetes Benchmark listed as a reference | 5 | Q6, week 11 |
