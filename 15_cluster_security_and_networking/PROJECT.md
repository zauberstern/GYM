# SEC-701 project: a cluster for tenants who do not trust each other

A cluster in which two tenants run workloads side by side, neither can reach or observe the other, nothing unsigned runs, and every packet can be accounted for. The repository is public and separate from this one.

## What is built

| Part | Contents | Trains for |
| :--- | :--- | :--- |
| 1. Cluster and network | kubeadm or Talos on virtual machines; Cilium on eBPF with no kube-proxy; Gateway API; default-deny network policy in every namespace; encryption between nodes and mutual TLS between workloads; a second network interface on chosen pods | CKNE: plugin and core infrastructure 15%, service networking and DNS 25%, traffic management 20%, network security and policy 25%, observability 15% |
| 2. Isolation | The `restricted` Pod Security Standard; seccomp and AppArmor profiles; a sandboxed runtime (gVisor or Kata Containers) for one tenant; Falco rules for runtime detection; API audit logging | CKS: cluster setup 15%, cluster hardening 15%, system hardening 10%, minimising microservice vulnerabilities 20%, runtime security 20% |
| 3. Supply chain | Images built with a bill of materials, scanned with Trivy and signed with Cosign; a Kyverno policy that admits only signed images from the cluster's own registry | CKS: supply chain security 20% |
| 4. Observability | Hubble flow records, Prometheus metrics and OpenTelemetry traces, so that any request can be followed from the gateway to the pod | CKNE: observability |
| 5. Offline bootstrap | The whole cluster installs from a mirrored registry with the internet disconnected | Reproducibility |

## The attack log

Eight scripts in `attacks/`, each run from one command against the student's own cluster. For each, `attacks/LOG.md` records the command, the control that refused it, and the alert or flow record it left.

| No. | Attempt | Must be blocked by | Must be recorded by |
| :-: | :--- | :--- | :--- |
| 1 | A pod in tenant A connects to a service in tenant B | Network policy | A dropped flow in Hubble |
| 2 | An unsigned image is deployed | Admission policy | An admission denial in the audit log |
| 3 | A pod asks for privileged mode or a host path | Pod Security admission | An admission denial in the audit log |
| 4 | A shell is started inside a running container | Nothing: this one is allowed | A Falco alert within 10 seconds |
| 5 | A workload calls a system call outside its seccomp profile | The seccomp profile | A kernel audit record |
| 6 | A tenant's service account lists secrets in another namespace | RBAC | A forbidden response in the audit log |
| 7 | A pod sends traffic to an address outside the allowed egress list | Egress policy | A dropped flow in Hubble |
| 8 | A client without a valid certificate calls a service that requires mutual TLS | The mesh or the plugin's authentication policy | A rejected connection in the flow log |

Attack 4 is detection only, on purpose: it shows the difference between a control and an alarm.

## What must be published

| File | Contents |
| :--- | :--- |
| `attacks/LOG.md` | The eight entries, each with the raw denial and the raw record |
| `docs/packet-walks.md` | Three requests traced hop by hop, each checked against a capture |
| `docs/cis.md` | The CIS benchmark scan before and after hardening, with a reason for every finding left open |
| `Makefile` | `make up`, `make up-offline`, `make attack N=`, `make down` |

## Acceptance checks

- [ ] `make up-offline` builds the cluster with the network unplugged.
- [ ] Each attack is refused and recorded as the table says, from a clean build.
- [ ] No namespace is without a default-deny policy.
- [ ] Every running image has a valid signature and a bill of materials.

## Limits

The scripts show that named controls work against named attempts. They are not a penetration test and say nothing about attacks that are not on the list. Nothing here is to be run against a system the student does not own.

## Links to other courses

- `PLT-501` supplies CKA, which CKS requires, and the cluster skills this project assumes.
- `LNX-601` supplies the host image and the measurement habits.
- `THY-801` covers the cryptography behind the certificates and signatures used here.
