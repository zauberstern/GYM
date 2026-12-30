# Kubernetes Documentation: Concepts and Tasks: Test Forms

`PLT-501` · [assignment sheets](k8s_docs.md) · [answer key](k8s_docs.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Control plane, kubeadm high availability and etcd quorum

`PLT-501/k8s_docs/u01`

**Form A**

- **a1.** A network partition splits a 5-member etcd cluster into groups of 3 and 2. Which group accepts writes? One member of the group of 3 then crashes. What can the API servers on each side still do?
- **a2.** On a kubeadm control-plane node `kubectl get nodes` answers `The connection to the server 10.0.1.10:6443 was refused`. The kubelet service is active. Name the first three things you inspect, in order, with a command or path for each.

**Form B**

- **b1.** A 3-member etcd cluster permanently loses the disk of member c. The operator adds a new member d before removing c. What are the member count and quorum in that window, how many further failures are tolerated, and what is the safer order?
- **b2.** On a cluster with one control-plane node, the file `kube-scheduler.yaml` is moved out of `/etc/kubernetes/manifests`. What happens to (a) pods that are already running, (b) a new Deployment with 2 replicas, (c) the DaemonSet pod for a node that joins afterwards? How is the fault undone?

**Explain (both forms).** Explain why the project runs an odd number of control-plane nodes over three zones behind one API endpoint.

## u02: Scheduling, workloads and disruption budgets

`PLT-501/k8s_docs/u02`

**Form A**

- **a1.** A Deployment `api` has 3 replicas with required pod anti-affinity on the hostname, one each on w1, w2 and w3; a fourth worker w4 is empty. Its PodDisruptionBudget sets `maxUnavailable: 1`. An operator runs `kubectl drain w1 --ignore-daemonsets` and at once, in a second terminal, the same for w2. What does each drain do, and where do the pods end up?
- **a2.** A Deployment has 10 replicas with `maxSurge: 25%` and `maxUnavailable: 25%`. During a rolling update, what is the largest total number of pods and the smallest number of available pods?

**Form B**

- **b1.** A Deployment `gw` has 4 replicas and no anti-affinity: 2 pods on w1, 1 on w2 and 1 on w3. Its PodDisruptionBudget sets `minAvailable: 3`. An operator runs `kubectl drain w1 --ignore-daemonsets`. How do the evictions proceed? What changes if the pod on w3 is in CrashLoopBackOff when the drain starts?
- **b2.** A Deployment has 6 replicas with `maxSurge: 1` and `maxUnavailable: 0`. A new image never passes its readiness probe. How many old and new pods exist once the rollout stalls, what does the Deployment report after the default progress deadline, and which command returns to the previous version?

**Explain (both forms).** Explain how a PodDisruptionBudget, a node drain and a Spot interruption interact, and what the budget cannot protect against.

## u03: Services, DNS, network policy and the Gateway API

`PLT-501/k8s_docs/u03`

**Form A**

- **a1.** The pod `api` in namespace `app` is selected by two ingress policies. P1 allows pods with `role=frontend` on TCP 8080. P2 allows the namespace labelled `monitoring=true` on TCP 9090. Neither lists Egress. Which succeed: (a) a frontend pod in `app` to 8080, (b) the same pod to 9090, (c) a Prometheus pod in the monitoring namespace to 9090, (d) Prometheus to 8080, (e) `api` opening a connection to the internet?
- **a2.** The Service `web` has ClusterIP 10.96.40.7, port 80, targetPort 8080 and selector `app=web`. `kubectl get endpointslices -l kubernetes.io/service-name=web` lists no endpoints, although three pods labelled `app=web-v2` are Running and Ready on port 8080. What is the cause, and which one command fixes it?

**Form B**

- **b1.** In namespace `data` a policy selects `app=pg` with `policyTypes: ["Ingress", "Egress"]`, one ingress rule from `podSelector: {}` on TCP 5432, and no egress rules. Which succeed: (a) a pod in `data` to pg on 5432, (b) a pod in `app` to pg on 5432, (c) pg's replies on the connection from (a), (d) pg opening a connection to S3 to archive WAL, (e) pg resolving a DNS name?
- **b2.** The headless Service `pg` (`clusterIP: None`) in namespace `data` fronts the StatefulSet `pg` with `serviceName: pg` and 3 replicas. What does DNS return for `pg.data.svc.cluster.local`, which name reaches only replica 1, and what changes while `pg-2` is not Ready?

**Explain (both forms).** Explain how a request from outside reaches a pod through the Gateway API in the project, naming each resource and who owns it.

## u04: Storage, RBAC, Pod Security Standards and cluster upgrades

`PLT-501/k8s_docs/u04`

**Form A**

- **a1.** In namespace `app` the Role `pod-reader` grants get, list and watch on pods, and a RoleBinding there binds it to the ServiceAccount `verifier` of namespace `tools`. With `--as=system:serviceaccount:tools:verifier`, what does `kubectl auth can-i` answer for: `list pods -n app`, `list pods -n tools`, `get pods/log -n app`, and `delete pods -n app`?
- **a2.** The namespace `app` carries only the label `pod-security.kubernetes.io/enforce=restricted`. A Deployment is applied whose pod template sets `runAsNonRoot: true`, `allowPrivilegeEscalation: false` and drops all capabilities, but sets no `seccompProfile`. What does `kubectl apply` report, what does `kubectl get pods -n app` show, and where is the reason visible?

**Form B**

- **b1.** The ClusterRole `node-viewer` grants get and list on nodes. A RoleBinding in namespace `ops` binds it to the user `dana`. What does `kubectl auth can-i list nodes --as=dana` answer, why, and which command grants the access?
- **b2.** The namespace `ops` carries the labels `pod-security.kubernetes.io/enforce=baseline` and `pod-security.kubernetes.io/warn=restricted`. Two bare pods are applied: one sets `hostNetwork: true`; the other has no `securityContext` at all. What happens to each?

**Explain (both forms).** Explain how a pod in the project gets an EBS volume and why the StorageClass uses `WaitForFirstConsumer`.
