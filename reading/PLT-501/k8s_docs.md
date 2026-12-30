# Kubernetes Documentation: Concepts and Tasks: Assignment Sheets

`PLT-501` · The Kubernetes Authors · kubernetes.io/docs for the Kubernetes release named in the CNCF CKA curriculum at the time of booking; pointers use page titles · [course reading page](README.md) · [test forms](k8s_docs.tests.md) · [answer key](k8s_docs.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Control plane, kubeadm high availability and etcd quorum

`PLT-501/k8s_docs/u01` · read: Concepts: Cluster Architecture (Nodes, Communication between Nodes and the Control Plane, Leases). Tasks and setup pages: Creating Highly Available Clusters with kubeadm, Options for Highly Available Topology, Operating etcd clusters for Kubernetes (sections Replacing a failed etcd member, Backing up an etcd cluster, Restoring an etcd cluster). CKA domains Cluster Architecture, Installation and Configuration, and Troubleshooting · 6 hours

**Before reading, attempt these two questions.**

1. An etcd cluster has 3 members. How many must be reachable to commit a write, and how many member failures does the cluster survive?
2. On a kubeadm control-plane node, where do the manifests of the API server, controller manager, scheduler and etcd live, and which component starts them?

**Worked example.** The project spreads control-plane nodes with stacked etcd over three zones. Compare 3 nodes (1, 1, 1), 4 nodes (2, 1, 1) and 5 nodes (2, 2, 1): what is the quorum, and does etcd survive the loss of any one zone?

1. Quorum is $\lfloor N/2 \rfloor + 1$: 2 of 3, 3 of 4, 3 of 5.
2. 3 nodes: losing any zone leaves 2, which is the quorum. It survives.
3. 4 nodes: losing the zone with 2 nodes leaves 2, below the quorum of 3. It does not survive.
4. 5 nodes: losing a zone with 2 nodes leaves 3, which is the quorum. It survives.

Answer: 3 and 5 nodes survive the loss of any zone; 4 nodes do not, so the fourth node costs money and lowers zone tolerance. 5 nodes also survive any two single node failures.

**Now you, with some steps given.** The first control-plane node was created with `kubeadm init --control-plane-endpoint "api.platform.internal:6443" --upload-certs`. Three hours later a second control-plane node is to join. Which commands on the first node produce what the join needs, and what does the join command contain?

1. The uploaded certificates sit encrypted in the Secret `kubeadm-certs` in `kube-system`, and the Secret and its decryption key expire after two hours.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why the project runs an odd number of control-plane nodes over three zones behind one API endpoint.

Sit it: `make sit UNIT=PLT-501/k8s_docs/u01`

<a id="u02"></a>

## u02: Scheduling, workloads and disruption budgets

`PLT-501/k8s_docs/u02` · read: Concepts: Scheduling, Preemption and Eviction (Assigning Pods to Nodes, Taints and Tolerations, Pod Topology Spread Constraints); Workloads (Deployments, StatefulSets, DaemonSets, Disruptions); Resource Management for Pods and Containers. Tasks: Safely Drain a Node, Specifying a Disruption Budget for your Application. CKA domain Workloads and Scheduling · 6 hours

**Before reading, attempt these two questions.**

1. A node carries the taint `spot=true:NoSchedule`. A pod with no tolerations is created with `nodeName` set to that node. Does it run there?
2. A Deployment has 3 replicas and a PodDisruptionBudget with `minAvailable: 3`. What does `kubectl drain` do on a node that hosts one of the pods?

**Worked example.** Three nodes each have 4 CPU allocatable. n1 has 3.5 CPU requested; n2 has 1 CPU requested and the taint `dedicated=db:NoSchedule`; n3 has 2 CPU requested. A pod requests 1 CPU and has no tolerations, node selector or affinity. Which nodes pass filtering? Which pass if the pod tolerates the taint?

1. The scheduler filters by requests, not by actual usage. n1 has 0.5 CPU unrequested, less than 1, so it is filtered out.
2. n2 has room but is tainted and the pod has no matching toleration, so it is filtered out.
3. n3 has 2 CPU unrequested and no taint, so it is the only feasible node.
4. With the toleration, n2 and n3 are both feasible and scoring decides; the default resource scoring prefers the node with the lower requested share, which is n2 (1 of 4 against 2 of 4).

Answer: Without the toleration only n3 is feasible, so the pod lands on n3. With it, n2 and n3 are feasible and n2 is the likely choice, but only the filtering result is guaranteed.

**Now you, with some steps given.** A Deployment's pods have a topology spread constraint with `maxSkew: 1`, `topologyKey: topology.kubernetes.io/zone` and `whenUnsatisfiable: DoNotSchedule`. Zones a, b and c have one node each with ample capacity, and the pods are spread 2, 1, 1. The node in zone c is cordoned, then the Deployment is scaled from 4 to 6. Where do the fifth and sixth pods go?

1. With the default `nodeTaintsPolicy`, a cordoned node still counts as a topology domain, so zone c stays in the skew calculation with its 1 pod.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how a PodDisruptionBudget, a node drain and a Spot interruption interact, and what the budget cannot protect against.

Sit it: `make sit UNIT=PLT-501/k8s_docs/u02`

<a id="u03"></a>

## u03: Services, DNS, network policy and the Gateway API

`PLT-501/k8s_docs/u03` · read: Concepts: Services, Load Balancing, and Networking (Service, EndpointSlices, DNS for Services and Pods, Network Policies, Gateway API). Tasks: Declare Network Policy, Debugging DNS Resolution, Debug Services. CKA domain Services and Networking · 6 hours

**Before reading, attempt these two questions.**

1. A namespace has a single NetworkPolicy with `podSelector: {}`, `policyTypes: ["Ingress"]` and no ingress rules. Which traffic into and out of the namespace's pods is allowed?
2. A pod in namespace `app` looks up the name `db`. Its `resolv.conf` has `ndots:5` and the search list `app.svc.cluster.local svc.cluster.local cluster.local`. Which name is queried first?

**Worked example.** In namespace `data`, a policy selects pods `app=pg` and allows ingress on TCP 5432 from one `from` element that holds both a `namespaceSelector` for `team=platform` and a `podSelector` for `role=client`. Pods: p1 (namespace `ops`, labelled `team=platform`; pod label `role=client`), p2 (`ops`, `role=admin`), p3 (namespace `web`, no team label, `role=client`), p4 (namespace `data`, no team label, `role=client`). Which pods can connect? Which could if the two selectors were two separate `from` elements?

1. Two selectors in one element are joined by AND: the pod must have `role=client` and its namespace must have `team=platform`.
2. Only p1 meets both. p2 has the wrong pod label; p3 and p4 are in namespaces without the label.
3. As two elements they are joined by OR. The `namespaceSelector` alone admits every pod in `ops`: p1 and p2.
4. A `podSelector` alone applies to the policy's own namespace, so it admits p4 in `data`. p3 matches neither element.

Answer: As written: p1 only. As two separate elements: p1, p2 and p4.

**Now you, with some steps given.** Namespace `app` gets a default-deny policy for both Ingress and Egress. The pod `verifier` can then no longer reach `pg.data.svc.cluster.local:5432`, and `nslookup` times out. Which is the smallest set of allow rules that makes the connection work?

1. Default-deny egress also blocks the pod's DNS queries to CoreDNS in `kube-system`.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how a request from outside reaches a pod through the Gateway API in the project, naming each resource and who owns it.

Sit it: `make sit UNIT=PLT-501/k8s_docs/u03`

<a id="u04"></a>

## u04: Storage, RBAC, Pod Security Standards and cluster upgrades

`PLT-501/k8s_docs/u04` · read: Concepts: Storage (Persistent Volumes, Storage Classes, Volume Snapshots); Security (Pod Security Standards, Pod Security Admission). Reference: Using RBAC Authorization, Version Skew Policy. Tasks: Upgrading kubeadm clusters, Enforce Pod Security Standards with Namespace Labels. CKA domains Storage, and Cluster Architecture, Installation and Configuration · 6 hours

**Before reading, attempt these two questions.**

1. A StorageClass for the EBS CSI driver sets `volumeBindingMode: Immediate`. A PersistentVolumeClaim is created before its pod, in a cluster with nodes in three zones. What can go wrong?
2. A kubeadm cluster runs v1.33 on every node. Can it be upgraded directly to v1.35?

**Worked example.** A cluster has control-plane nodes cp1, cp2, cp3 and four workers, all on v1.33.4. The target is v1.34.1 with no API downtime. Give the order of nodes and the commands on each kind of node.

1. Control plane first, because a kubelet must never be newer than the API servers it talks to.
2. cp1: upgrade the kubeadm package, run `kubeadm upgrade plan`, then `kubeadm upgrade apply v1.34.1`. Then `kubectl drain cp1 --ignore-daemonsets`, upgrade the kubelet and kubectl packages, `systemctl daemon-reload`, `systemctl restart kubelet`, and `kubectl uncordon cp1`.
3. cp2 and cp3, one at a time: upgrade kubeadm, run `kubeadm upgrade node` (not `apply`), then drain, upgrade kubelet and kubectl, restart the kubelet and uncordon.
4. Workers, one at a time: upgrade kubeadm, `kubeadm upgrade node`, drain from a control-plane node, upgrade and restart the kubelet, uncordon. PodDisruptionBudgets pace the drains.

Answer: cp1 with `kubeadm upgrade apply v1.34.1`, then cp2 and cp3 with `kubeadm upgrade node`, then each worker with `kubeadm upgrade node`; every node is drained before its kubelet is upgraded and uncordoned after. Two API servers stay behind the endpoint at all times.

**Now you, with some steps given.** In the middle of the upgrade the API server is v1.34 on cp1 and v1.33 on cp2 and cp3, all behind one endpoint. Under the version skew policy, which minor versions are supported for (a) kubelets, (b) kube-controller-manager, (c) kubectl?

1. A kubelet may be up to three minor versions older than the API server and never newer; with mixed API servers both limits are taken against the strictest instance.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how a pod in the project gets an EBS volume and why the StorageClass uses `WaitForFirstConsumer`.

Sit it: `make sit UNIT=PLT-501/k8s_docs/u04`
