# Kubernetes documentation: Security concepts, with the auditing and network policy pages: Answer Key

`SEC-701` · [assignment sheets](k8s_docs.md) · [test forms](k8s_docs.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Access to the API: authentication, RBAC, admission and the Pod Security Standards

**Opening questions**

1. Authentication, then authorisation, then admission control (mutating admission first, validating admission after), and only then is the object written to etcd.
2. Levels: privileged, baseline, restricted. Modes: enforce (reject the pod), audit (add an annotation to the audit event), warn (return a warning to the user).

**The steps left to you**

1. Say what a pod created by `ci` with `serviceAccountName: admin-bot` can reach.
2. Name one change to the bindings or the placement of `admin-bot`, and one admission rule, that remove the path.

Answer: `ci` can start a pod that runs as `admin-bot`, read the mounted token and act with cluster-admin rights: permission to create pods is permission to use every service account in the namespace. Fixes: do not keep a highly privileged service account in a tenant namespace (move it or reduce its binding), and add an admission policy that restricts which `serviceAccountName` values pods in the namespace may use.

**Form A**

- **a1.** (a) Rejected: baseline forbids privileged containers. (b) Admitted, with a warning that lists what restricted would require, such as `runAsNonRoot`, `allowPrivilegeEscalation: false`, dropping all capabilities and a seccomp profile. (c) Rejected: baseline forbids host namespaces. (d) The Deployment object is accepted, with a warning, because enforcement applies to pods only; its pods are then rejected and the ReplicaSet reports that pod creation failed.
- **a2.** (a) Yes. (b) No. (c) No. A RoleBinding grants the rules of a ClusterRole only inside the binding's namespace; a request across all namespaces needs a ClusterRoleBinding. A `list` response contains the full objects, including the secret data, so it reveals every secret in the namespace at once.

**Form B**

- **b1.** (a) Admitted. (b) Admitted: `NET_BIND_SERVICE` is the one capability restricted allows to be added. (c) Rejected: `hostPath` is not among the volume types restricted allows, and baseline already forbids it. (d) Rejected: restricted requires the seccomp profile to be set to `RuntimeDefault` or `Localhost`.
- **b2.** (a) Yes. (b) No: `kubectl scale` writes to the subresource `deployments/scale`, which the Role does not name (although `eli` could change `spec.replicas` with a patch of the Deployment itself). (c) No: the verb `delete` is not granted. (d) No: `pods` is in the core group and not in the Role.

**Explanation: one point for each**

- RBAC answers who may use which verb on which resource in which namespace; it does not look at the content of the object.
- A tenant allowed to create pods could therefore ask for a privileged pod, the host network or a host path, unless something inspects the pod.
- Admission control runs after authorisation and sees the whole object; mutating steps may change it and validating steps accept or reject it.
- Pod Security admission is the built-in validator: a namespace label selects the level, and enforce, audit and warn can be set to different levels.
- Pods are usually created by controllers on behalf of a workload object, so the check must apply to the pod at creation, and policy engines add rules the standards do not cover, such as image signatures.

## u02: Hardening the cluster: component settings, audit policy and default-deny NetworkPolicy

**Opening questions**

1. `authentication: anonymous: enabled: false`, so that callers must authenticate, and `authorization: mode: Webhook`, so that each request is checked with the API server and not always allowed.
2. `None`, `Metadata` (who, what, when, result), `Request` (metadata plus the request body) and `RequestResponse` (plus the response body).

**The steps left to you**

1. Name the target of the attempt.
2. Map status 403 to a stage, and say which status an authentication failure gives.

Answer: A workload using the default service account of `tenant-b` tried to exec into the pod `db-0` in `tenant-a`. The request was authenticated and then refused by authorisation (RBAC): 403 means forbidden. An invalid token would have given 401. The event is the detection record for this attack, and the missing RBAC permission is the control.

**Form A**

- **a1.** (a) Allowed by the `podSelector` item, which on its own means pods in the policy's namespace. (b) Allowed by the `namespaceSelector` item, which admits every pod of a matching namespace. (c) Denied: it matches neither item. The two items are alternatives. The `api` pod cannot open the database connection: the first policy denies all egress in the namespace and nothing allows it; the database would also need an ingress rule.
- **a2.** API server: `--anonymous-auth=false`, `--profiling=false`, and `--audit-log-path` set to a file together with `--audit-policy-file` (with the policy and log paths mounted into the pod). These are edited in `/etc/kubernetes/manifests/kube-apiserver.yaml`; the kubelet restarts the static pod when the file changes. Kubelet: `readOnlyPort: 0` in `/var/lib/kubelet/config.yaml`, followed by a restart of the kubelet service.

**Form B**

- **b1.** (a) Allowed: both selectors of the single item match. (b) Denied: the namespace matches but the pod label does not; within one item the selectors are combined with and. (c) Denied: the namespace does not carry `team: c`. For an `api` pod in `tenant-c`, add a second `from` item with only `podSelector: app: api` (or label the namespace), and add an egress rule for the `api` pod to the database on 5432, because the first policy denies all egress.
- **b2.** Kubelet: `anonymous: enabled: false` and `authorization: mode: Webhook`, in `/var/lib/kubelet/config.yaml`, then restart the kubelet. etcd: `--client-cert-auth=true` with `--trusted-ca-file` set, in its static pod manifest. API server: `--kubelet-certificate-authority` set to the CA that signs kubelet serving certificates, so the API server verifies the kubelet it connects to. Before the fix, anyone who could reach port 10250 could use the kubelet API without credentials, for example to run commands in any container on the node or read logs, bypassing the API server, RBAC and the audit log.

**Explanation: one point for each**

- It records every request that passes through the API server: user, source address, verb, resource, namespace and response code.
- The policy decides how much is kept; secrets are logged at `Metadata` so that their values do not end up in the log.
- A 403 or an admission denial in the log is evidence that a control refused the request, with the identity that tried.
- It sees nothing that does not go through the API server: system calls in a container, packets between pods, or direct access to the kubelet or etcd. Those need Falco, flow records and component hardening.
- A log kept only on the control plane node can be altered by whoever takes that node, so events are shipped to a store outside the cluster.
