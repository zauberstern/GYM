# Kubernetes the Hard Way: Assignment Sheets

`PLT-501` · Kelsey Hightower · GitHub repository kelseyhightower/kubernetes-the-hard-way, main branch as read in December 2026 (Kubernetes v1.32.x, etcd v3.6.x, containerd v2.1.x); thirteen labs, cited by title · [course reading page](README.md) · [test forms](kthw.tests.md) · [answer key](kthw.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Certificates, kubeconfigs and bootstrapping by hand

`PLT-501/kthw/u01` · read: Labs Provisioning the CA and Generating TLS Certificates, Generating Kubernetes Configuration Files for Authentication, Generating the Data Encryption Config and Key, Bootstrapping the etcd Cluster, Bootstrapping the Kubernetes Control Plane, Bootstrapping the Kubernetes Worker Nodes, and Smoke Test · 6 hours

The edition's own exercises: Work all thirteen labs once on scratch machines, then repeat the four bootstrapping labs with one deliberate fault each (a wrong common name, a missing subject alternative name, a wrong CA file) and find it from the logs

**Before reading, attempt these two questions.**

1. The kubelet on node `w1` authenticates to the API server with a client certificate. Which common name and organization must the certificate carry for the Node authorizer to accept it?
2. What does the encryption config generated in the lab protect, and where is that data readable without it?

**Worked example.** A kubeadm cluster was created 366 days ago and never upgraded. `kubectl get nodes` now fails with `x509: certificate has expired or is not yet valid`. Which certificates have expired, which have not, and how is the cluster brought back?

1. kubeadm issues leaf certificates (API server, its clients, etcd, front proxy, the admin kubeconfig) for one year and CA certificates for ten years; an upgrade would have renewed the leaves.
2. `kubeadm certs check-expiration` on a control-plane node confirms it: leaves expired, CAs valid.
3. On every control-plane node run `kubeadm certs renew all`, then restart the static pods by moving their manifests out of `/etc/kubernetes/manifests`, waiting about 20 seconds and moving them back.
4. Copy the renewed `/etc/kubernetes/admin.conf` to the operator's kubeconfig. Kubelet client certificates rotate on their own and are normally still valid.

Answer: The one-year leaf certificates expired; the ten-year CAs did not. `kubeadm certs renew all` on each control-plane node, a restart of the control-plane static pods and a fresh admin kubeconfig restore access.

**Now you, with some steps given.** A new administrator `dana` in the group `platform-admins` needs a client certificate signed by the cluster CA without anyone touching the CA key. Which steps produce it?

1. Create a private key and a certificate request with the subject `/CN=dana/O=platform-admins` using `openssl`.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain which certificates a Kubernetes cluster needs and which component trusts which.

Sit it: `make sit UNIT=PLT-501/kthw/u01`
