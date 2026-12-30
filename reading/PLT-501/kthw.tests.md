# Kubernetes the Hard Way: Test Forms

`PLT-501` · [assignment sheets](kthw.md) · [answer key](kthw.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Certificates, kubeconfigs and bootstrapping by hand

`PLT-501/kthw/u01`

**Form A**

- **a1.** The API server's serving certificate lists the names `kubernetes`, `kubernetes.default`, `10.96.0.1`, `10.0.1.10` and `127.0.0.1`. A load balancer named `api.platform.internal` is then put in front. What does `kubectl` report through that name, and how is it fixed on a kubeadm cluster?
- **a2.** In a cluster built by hand, the scheduler logs that the user `system:kube-schedular` is forbidden to get the Lease `kube-scheduler` in `kube-system`, and no pod is ever scheduled. What is wrong, and where is it repaired?

**Form B**

- **b1.** By mistake the kubelet on node `w2` is given a client certificate with common name `system:node:w3` and organization `system:nodes`. Which of its requests fail, what does the cluster show for `w2`, and which two mechanisms cause this?
- **b2.** In a cluster built by hand, etcd's server certificate was signed by a separate etcd CA, but the API server is started with `--etcd-cafile` pointing at the Kubernetes CA. What does the API server do, and which flags must name what?

**Explain (both forms).** Explain which certificates a Kubernetes cluster needs and which component trusts which.
