# Kubernetes Documentation: Concepts and Tasks: Answer Key

`PLT-501` · [assignment sheets](k8s_docs.md) · [test forms](k8s_docs.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Control plane, kubeadm high availability and etcd quorum

**Opening questions**

1. 2 members form the quorum, so it survives the loss of 1.
2. In `/etc/kubernetes/manifests`. The kubelet on that node runs them as static pods.

**The steps left to you**

1. Upload the certificates again and note the new key.
2. Print a join command with a valid token and CA hash.
3. Add the two flags that make the join a control-plane join.

Answer: On the first node run `kubeadm init phase upload-certs --upload-certs`, which prints a new certificate key, and `kubeadm token create --print-join-command`. On the new node run the printed `kubeadm join api.platform.internal:6443 --token <token> --discovery-token-ca-cert-hash sha256:<hash>` with `--control-plane --certificate-key <key>` appended.

**Form A**

- **a1.** The group of 3 has the quorum of 3 and accepts writes; the group of 2 does not. After the crash no group has 3 members, so no writes commit anywhere: every create, update and delete through any API server fails or times out, as do linearizable reads. Pods that are already running keep running.
- **a2.** 1. `crictl ps -a | grep kube-apiserver` to see whether the container exists and keeps exiting (and the same for etcd). 2. `crictl logs <container-id>` for the reason, such as a bad flag or an unreachable etcd. 3. The manifest `/etc/kubernetes/manifests/kube-apiserver.yaml` for a typing or YAML error, with `journalctl -u kubelet` if no container was created at all.

**Form B**

- **b1.** 4 members with a quorum of 3, and exactly 3 healthy members (a, b, d), so no further failure is tolerated; if d fails to start, 2 of 4 is below quorum and the cluster stops. Safer: `etcdctl member remove` for c first (2 members, quorum 2), then `etcdctl member add` for d (3 members, quorum 2).
- **b2.** (a) They keep running. (b) The Deployment, ReplicaSet and 2 pods are created, but the pods stay Pending with no node assigned. (c) It also stays Pending, because DaemonSet pods are placed by the default scheduler. Moving the file back makes the kubelet start the scheduler again within seconds, and the Pending pods are then scheduled.

**Explanation: one point for each**

- etcd commits a write only with a majority of members, $\lfloor N/2 \rfloor + 1$.
- An even member count raises the quorum without tolerating one more failure.
- With three zones no single zone holds a majority, so the loss of one zone leaves a quorum.
- `--control-plane-endpoint` names a load-balanced address, so kubelets and kubeconfigs keep working when any one API server is gone.
- The controller manager and the scheduler run on every control-plane node, but only the holder of the Lease is active.

## u02: Scheduling, workloads and disruption budgets

**Opening questions**

1. Yes. `nodeName` bypasses the scheduler, and `NoSchedule` is only applied by the scheduler. A `NoExecute` taint would evict the pod.
2. It cordons the node, but the eviction of that pod is refused because no disruption is allowed. The drain keeps retrying and never finishes unless a timeout is set or the budget changes.

**The steps left to you**

1. For the fifth pod, compute the skew after placing it in a, b or c and drop the placements above 1 and the cordoned node.
2. Repeat for the sixth pod from the new spread.

Answer: Fifth pod: a gives 3, 1, 1 (skew 2, refused); b gives 2, 2, 1 (skew 1, allowed); c is cordoned. It goes to zone b. Sixth pod: a gives 3, 2, 1 and b gives 2, 3, 1, both skew 2; only c would satisfy the constraint and it is cordoned. The sixth pod stays Pending until the node in zone c is uncordoned.

**Form A**

- **a1.** Both nodes are cordoned. The eviction on w1 is allowed and uses up the one allowed disruption; the replacement can only go to w4. The eviction on w2 is refused and retried until the pod on w4 is Ready, then it succeeds and the drain of w2 completes. That second replacement has no node left (w1 and w2 cordoned, w3 and w4 occupied) and stays Pending until a node is uncordoned.
- **a2.** Surge rounds up: 25% of 10 is 2.5, so 3 extra and at most 13 pods. Unavailable rounds down: 2, so at least 8 pods are available.

**Form B**

- **b1.** With 4 healthy pods one disruption is allowed: one pod on w1 is evicted, the other is refused until the replacement is Ready on w2 or w3, then it is evicted too, so at least 3 pods are Ready throughout. If the pod on w3 is already unhealthy, 3 healthy equals the minimum, no disruption is allowed, and the drain retries without evicting either `gw` pod until the broken pod is fixed.
- **b2.** 6 old pods stay Ready and 1 new pod is not Ready, 7 in total; no old pod is removed because none may be unavailable. After 600 seconds the condition `Progressing` turns False with reason `ProgressDeadlineExceeded`, and `kubectl rollout status` exits with an error. `kubectl rollout undo deployment/<name>` returns to the previous ReplicaSet.

**Explanation: one point for each**

- A PodDisruptionBudget limits voluntary disruptions, which go through the Eviction API.
- `kubectl drain` cordons the node and then evicts pod by pod, retrying each eviction that the budget refuses.
- A node crash, a Spot reclaim or a zone loss is involuntary: the budget cannot stop it, though the lost pods count against the budget.
- A Spot interruption handler uses the two-minute notice to cordon and drain, which turns part of the loss into a voluntary disruption.
- The budget only helps if replicas are spread over nodes and zones, and a budget that allows zero disruptions blocks every node upgrade.

## u03: Services, DNS, network policy and the Gateway API

**Opening questions**

1. All ingress to every pod in the namespace is denied. Egress is not restricted, because no policy with the Egress type selects the pods.
2. `db.app.svc.cluster.local`. The name has fewer than 5 dots, so the search domains are tried in order before the bare name.

**The steps left to you**

1. Allow egress from `verifier` to the DNS pods on port 53, for both UDP and TCP.
2. Allow egress from `verifier` to the database pods on TCP 5432.
3. Check the other end: the ingress policy in `data`.

Answer: An egress rule in `app` for the verifier pod to namespace `kube-system`, pods `k8s-app=kube-dns`, UDP and TCP 53; an egress rule to namespace `data`, pods `app=pg`, TCP 5432; and, if `data` also denies by default, an ingress rule there admitting the verifier pod from namespace `app` on TCP 5432. Reply packets need no rule.

**Form A**

- **a1.** (a) yes, (b) no, (c) yes, (d) no, (e) yes. Policies add up as a union of rules, but each rule ties its sources to its own ports. Egress is open because no policy of type Egress selects the pod.
- **a2.** The selector matches no pod, so the Service has no endpoints and connections to 10.96.40.7:80 fail. `kubectl set selector service web app=web-v2` fixes it (or relabelling the pods); the EndpointSlice then lists the three pod IPs on port 8080.

**Form B**

- **b1.** (a) yes. (b) no, an empty `podSelector` means all pods in the policy's own namespace only. (c) yes, replies on an allowed connection are allowed. (d) no and (e) no: with Egress listed and no egress rule, pg may open no connection at all, not even to DNS.
- **b2.** The Service name returns the A records of the Ready pods, 3 addresses and no virtual IP. Replica 1 alone is `pg-1.pg.data.svc.cluster.local`. While `pg-2` is not Ready the Service name returns 2 addresses and the record for `pg-2` is not served, unless the Service sets `publishNotReadyAddresses: true`.

**Explanation: one point for each**

- A GatewayClass is cluster-scoped and names the controller that implements gateways, here the CNI's gateway controller.
- A Gateway, owned by the platform operator, declares listeners (port, protocol, hostname, TLS) and with `allowedRoutes` which namespaces may attach routes.
- An HTTPRoute, owned by the application team, attaches through `parentRefs` and maps hostnames and paths to Services in `backendRefs`, optionally with weights.
- A route may only point at a Service in another namespace if a ReferenceGrant in that namespace permits it.
- Status conditions such as `Accepted`, `ResolvedRefs` and `Programmed` show whether the controller took the configuration into effect.

## u04: Storage, RBAC, Pod Security Standards and cluster upgrades

**Opening questions**

1. The volume is created at once in a zone chosen without regard to the pod. The pod must then run in that zone; if its constraints or free capacity point elsewhere, it stays Pending with a volume node affinity conflict. `WaitForFirstConsumer` avoids this.
2. No. Skipping a minor version is unsupported; it goes to 1.34 first and then to 1.35.

**The steps left to you**

1. Apply the kubelet rule to the pair 1.34 and 1.33.
2. The controller manager may be at most one minor older than the API server and never newer; apply it to both API server versions.
3. kubectl is supported within one minor version, older or newer, of every API server it may reach.

Answer: (a) kubelets at 1.33, 1.32 or 1.31; 1.34 would be newer than the 1.33 API servers and 1.30 would be four minors older than the 1.34 one. (b) kube-controller-manager at 1.33 only. (c) kubectl at 1.34 or 1.33.

**Form A**

- **a1.** yes, no, no, no. The binding grants only inside `app`; `pods/log` is a subresource that needs its own rule; delete is not among the verbs.
- **a2.** The Deployment is created without an error, because enforcement applies to pods and not to workload objects. No pods appear: each pod creation by the ReplicaSet is rejected. `kubectl describe replicaset` shows FailedCreate events saying the pod violates PodSecurity `restricted` because `seccompProfile.type` must be `RuntimeDefault` or `Localhost`.

**Form B**

- **b1.** no. Nodes are cluster-scoped, and a RoleBinding grants a ClusterRole's rules only for namespaced resources inside its namespace. `kubectl create clusterrolebinding dana-node-viewer --clusterrole=node-viewer --user=dana` grants it.
- **b2.** The first is rejected as Forbidden: host namespaces violate the baseline level. The second is created, because it meets baseline, and kubectl prints a warning listing what would violate restricted: `allowPrivilegeEscalation` not false, capabilities not dropped, `runAsNonRoot` not true, and no `seccompProfile`.

**Explanation: one point for each**

- The claim names a StorageClass whose provisioner is `ebs.csi.aws.com`, and the CSI driver creates the volume and the PersistentVolume on demand.
- With `WaitForFirstConsumer` the volume is only created once a pod using the claim has been scheduled, in that node's zone.
- An EBS volume is zonal, so the PersistentVolume carries node affinity for its zone; after a zone loss the pod waits Pending instead of moving.
- The access mode `ReadWriteOnce` attaches the volume to one node at a time, so a replacement pod on another node waits for the detach.
- The reclaim policy decides the volume's fate when the claim is deleted: `Delete` removes the EBS volume, `Retain` keeps it.
