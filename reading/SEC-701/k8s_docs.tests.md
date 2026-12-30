# Kubernetes documentation: Security concepts, with the auditing and network policy pages: Test Forms

`SEC-701` · [assignment sheets](k8s_docs.md) · [answer key](k8s_docs.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Access to the API: authentication, RBAC, admission and the Pod Security Standards

`SEC-701/k8s_docs/u01`

**Form A**

- **a1.** A namespace carries the labels `pod-security.kubernetes.io/enforce: baseline` and `pod-security.kubernetes.io/warn: restricted`. What happens to each pod: (a) a container with `privileged: true`, (b) a container that runs as user 0 with no other special settings, (c) a pod with `hostNetwork: true`, (d) a Deployment whose pod template has `privileged: true`?
- **a2.** A ClusterRole `secret-reader` grants `get` and `list` on `secrets`. A RoleBinding in namespace `tenant-a` gives it to the user `dana`. Which of these may `dana` do: (a) `kubectl get secrets -n tenant-a`, (b) `kubectl get secrets -n tenant-b`, (c) `kubectl get secrets --all-namespaces`? Why is `list` on secrets as sensitive as `get`?

**Form B**

- **b1.** A namespace carries the label `pod-security.kubernetes.io/enforce: restricted`. Pod (a) sets `runAsNonRoot: true`, `allowPrivilegeEscalation: false`, `capabilities: drop: [ALL]` and `seccompProfile: type: RuntimeDefault`. Pod (b) is the same plus `add: [NET_BIND_SERVICE]`. Pod (c) is the same as (a) plus a `hostPath` volume. Pod (d) is the same as (a) without the seccomp profile. Which are admitted?
- **b2.** In namespace `tenant-b` a Role grants `get`, `list` and `patch` on `deployments` in the API group `apps`, bound to the group `tenant-b-devs`. The user `eli` is in that group. Which of these may `eli` do in `tenant-b`: (a) `kubectl patch deployment web` to change the image, (b) `kubectl scale deployment web --replicas=5`, (c) `kubectl delete deployment web`, (d) `kubectl get pods`?

**Explain (both forms).** Explain why a cluster needs admission control in addition to RBAC, using a tenant who is allowed to create pods as the example.

## u02: Hardening the cluster: component settings, audit policy and default-deny NetworkPolicy

`SEC-701/k8s_docs/u02`

**Form A**

- **a1.** Namespace `tenant-a` has a policy with `podSelector: {}` and `policyTypes: [Ingress, Egress]` and no rules. A second policy selects `app: api` and allows ingress on TCP 8080 from a `from` list with two separate items: a `namespaceSelector` matching `team: a`, and a `podSelector` matching `app: web`. Is each connection to an `api` pod on 8080 allowed: (a) from an `app: web` pod in `tenant-a`, (b) from an `app: batch` pod in a namespace labelled `team: a`, (c) from an `app: web` pod in a namespace without that label? Can the `api` pod open a connection to a database in the same namespace?
- **a2.** A benchmark scan of a kubeadm control plane reports: the API server runs with `--anonymous-auth=true`, `--profiling=true` and no `--audit-log-path`, and the kubelet configuration has `readOnlyPort: 10255`. Give the corrected setting for each of the four findings, and say where each is changed and how it takes effect.

**Form B**

- **b1.** Namespace `tenant-c` has a policy with `podSelector: {}` and `policyTypes: [Ingress, Egress]` and no rules. A second policy selects `app: db` and allows ingress on TCP 5432 from a `from` list with one item that holds both a `namespaceSelector` matching `team: c` and a `podSelector` matching `app: api`. Is each connection to a `db` pod on 5432 allowed: (a) from an `app: api` pod in a namespace labelled `team: c`, (b) from an `app: report` pod in a namespace labelled `team: c`, (c) from an `app: api` pod in `tenant-c` itself, which has no `team` label? What must be added for an `api` pod inside `tenant-c` to reach the database?
- **b2.** A benchmark scan reports: the kubelet configuration has `authentication: anonymous: enabled: true` and `authorization: mode: AlwaysAllow`, etcd runs with `--client-cert-auth=false`, and the API server has no `--kubelet-certificate-authority`. Give the corrected setting for each of the four findings, and say what a caller on the node network could do through port 10250 before the fix.

**Explain (both forms).** Explain what the API server audit log can and cannot prove about an attempted attack on the cluster.
