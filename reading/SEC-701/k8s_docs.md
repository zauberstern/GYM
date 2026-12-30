# Kubernetes documentation: Security concepts, with the auditing and network policy pages: Assignment Sheets

`SEC-701` · The Kubernetes Authors · Online documentation for the current release: Concepts, Security (pages as listed in the unit pointers); Tasks, Debug, Auditing; Concepts, Services and Networking, Network Policies · [course reading page](README.md) · [test forms](k8s_docs.tests.md) · [answer key](k8s_docs.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Access to the API: authentication, RBAC, admission and the Pod Security Standards

`SEC-701/k8s_docs/u01` · read: Concepts, Security: Controlling Access to the Kubernetes API; Role Based Access Control Good Practices; Service Accounts; Pod Security Standards; Pod Security Admission. Reference: Using RBAC Authorization · 6 hours

**Before reading, attempt these two questions.**

1. Through which stages does a request to the API server pass before the object is stored, in order?
2. Name the three levels of the Pod Security Standards and the three modes in which Pod Security admission can apply a level to a namespace.

**Worked example.** In namespace `tenant-a` a Role has two rules, both for the core API group: resources `pods` with verbs `get` and `list`, and resources `pods/log` with verb `get`. A RoleBinding gives it to the service account `ci` of the same namespace. Which of these does `ci` get: (a) list pods in `tenant-a`, (b) read the log of a pod in `tenant-a`, (c) exec into a pod in `tenant-a`, (d) list pods in `tenant-b`, (e) list secrets in `tenant-a`?

1. RBAC only adds permissions; anything not granted by some rule is denied.
2. (a) and (b) are granted by the two rules.
3. (c) is a `create` on the subresource `pods/exec`, which no rule names; a rule for `pods` does not cover its subresources.
4. (d): a Role and RoleBinding grant only inside their own namespace.
5. (e): `secrets` is not a listed resource.

Answer: (a) yes, (b) yes, (c) no, (d) no, (e) no. Each can be confirmed with `kubectl auth can-i` and `--as=system:serviceaccount:tenant-a:ci`.

**Now you, with some steps given.** The service account `ci` in `tenant-a` may create pods in that namespace and nothing else. The namespace also holds a service account `admin-bot` that is bound to the ClusterRole `cluster-admin`. What can `ci` do in effect, and what two changes close the path?

1. A pod may name any service account of its own namespace in `serviceAccountName`.
2. The token of that service account is mounted into the pod unless mounting is turned off.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why a cluster needs admission control in addition to RBAC, using a tenant who is allowed to create pods as the example.

Sit it: `make sit UNIT=SEC-701/k8s_docs/u01`

<a id="u02"></a>

## u02: Hardening the cluster: component settings, audit policy and default-deny NetworkPolicy

`SEC-701/k8s_docs/u02` · read: Concepts, Security: Security Checklist; Kubernetes API Server Bypass Risks; Security For Linux Nodes. Tasks, Debug: Auditing. Concepts, Services and Networking: Network Policies. Read with the CIS Kubernetes Benchmark listed as a reference · 5 hours

**Before reading, attempt these two questions.**

1. Which two kubelet configuration settings stop an unauthenticated caller from using the kubelet API on port 10250?
2. Name the four audit levels of an API server audit policy, from least to most recorded.

**Worked example.** An audit policy has these rules in order: (1) level `Metadata` for the resources `secrets` and `configmaps` of the core group, (2) level `RequestResponse` for the verbs `create` and `delete` on the resource `pods` of the core group, (3) level `None` for the non-resource URL `/healthz*`, (4) level `Metadata` with no selectors. At which level is each recorded: (a) reading a Secret, (b) creating a pod, (c) `kubectl exec` into a pod, (d) a request to `/healthz`?

1. The first rule that matches a request decides its level.
2. (a) matches rule 1: `Metadata`, so the event names the user and the Secret but does not contain its value.
3. (b) matches rule 2: `RequestResponse`, with the full pod specification.
4. (c) is a `create` on the subresource `pods/exec`. A rule for `pods` does not match subresources, so rule 2 is skipped and rule 4 applies: `Metadata`.
5. (d) matches rule 3: not recorded.

Answer: (a) `Metadata`, (b) `RequestResponse`, (c) `Metadata`, (d) not recorded. To record exec requests in full the rule must name `pods/exec`.

**Now you, with some steps given.** An audit log holds an event with these fields: `"verb":"create"`, `"user":{"username":"system:serviceaccount:tenant-b:default"}`, `"objectRef":{"resource":"pods","namespace":"tenant-a","name":"db-0","subresource":"exec"}`, `"responseStatus":{"code":403}`, `"stage":"ResponseComplete"`. Who tried what, which stage of request handling refused it, and what would the code have been if the token had been invalid?

1. The user is the default service account of namespace `tenant-b`.
2. A `create` on `pods` with subresource `exec` is an attempt to run a command in the pod.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain what the API server audit log can and cannot prove about an attempted attack on the cluster.

Sit it: `make sit UNIT=SEC-701/k8s_docs/u02`
