# Kubernetes the Hard Way: Answer Key

`PLT-501` · [assignment sheets](kthw.md) · [test forms](kthw.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Certificates, kubeconfigs and bootstrapping by hand

**Opening questions**

1. Common name `system:node:w1` and organization `system:nodes`.
2. It makes the API server encrypt Secrets before writing them to etcd. Without it Secrets are stored unencrypted in etcd, so anyone with the etcd data directory or a snapshot can read them.

**The steps left to you**

1. Submit the request as a CertificateSigningRequest object with the right signer and usage.
2. Approve it.
3. Read the signed certificate out and put it into a kubeconfig user.

Answer: Create a CertificateSigningRequest named `dana` with the base64 request, `signerName: kubernetes.io/kube-apiserver-client` and usage `client auth`. Run `kubectl certificate approve dana`. Extract with `kubectl get csr dana -o jsonpath='{.status.certificate}' | base64 -d > dana.crt`, then `kubectl config set-credentials dana --client-certificate=dana.crt --client-key=dana.key`. Access still needs an RBAC binding for the user or the group.

**Form A**

- **a1.** An x509 error saying the certificate is valid for the listed names and not for `api.platform.internal`. Fix: add the name to `apiServer.certSANs` in the ClusterConfiguration, move the old `apiserver.crt` and `apiserver.key` out of `/etc/kubernetes/pki`, run `kubeadm init phase certs apiserver --config <file>`, and restart the API server; repeat on every control-plane node.
- **a2.** The common name in the scheduler's client certificate is misspelt. The built-in binding grants the scheduler role to the user `system:kube-scheduler`, so this identity has no rights and cannot take the leader Lease. Issue a new client certificate with the correct common name, rebuild `kube-scheduler.kubeconfig` with it and restart the scheduler.

**Form B**

- **b1.** It authenticates as node w3. The Node authorizer and the NodeRestriction admission plugin let a node identity touch only its own Node, Lease and pods, so its updates to Node `w2`, the Lease of w2 and the pods bound to w2 are forbidden. `w2` never becomes Ready (or turns NotReady), while the kubelet could wrongly overwrite the status of w3.
- **b2.** It cannot verify etcd's certificate, logs `x509: certificate signed by unknown authority` for the etcd endpoint, and fails its health checks or exits, so no API request is served. `--etcd-cafile` must name the etcd CA, and `--etcd-certfile` with `--etcd-keyfile` must name a client certificate signed by a CA that etcd trusts through `--trusted-ca-file`.

**Explanation: one point for each**

- The cluster CA signs the API server's serving certificate, whose subject alternative names must cover every name and address that clients use.
- Each client (kubelet, controller manager, scheduler, administrator) presents a client certificate; its common name is the user and its organizations are the groups that RBAC sees.
- The API server is itself a client of each kubelet, for logs and exec, and of etcd.
- etcd has its own server and peer certificates, often under a separate CA, so that a Kubernetes client certificate does not open etcd.
- ServiceAccount tokens are signed with a separate key pair, not with the CA.
