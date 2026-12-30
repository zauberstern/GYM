# Cilium documentation: Assignment Sheets

`SEC-701` · The Cilium Authors · Stable version online, sections Networking (Kubernetes Networking, eBPF Datapath), Security (Overview of Network Policy) and Observability (Network Observability with Hubble) · [course reading page](README.md) · [test forms](cilium_docs.tests.md) · [answer key](cilium_docs.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Cilium: services without kube-proxy, identity policy and Hubble flows

`SEC-701/cilium_docs/u01` · read: Networking: Kubernetes Networking, the page Kubernetes Without kube-proxy, and eBPF Datapath; Security: Overview of Network Policy (layer 3, layer 4, layer 7 and DNS-based rules); Observability: Network Observability with Hubble · 5 hours

The edition's own exercises: Work through the documentation's kube-proxy-free installation on a local kubeadm cluster and keep the validation output.

**Before reading, attempt these two questions.**

1. Cilium does not key its policy on pod IP addresses. What does it key on, and where does that value come from?
2. What does a Hubble flow with verdict `DROPPED` and reason `Policy denied` tell you that a capture of an unanswered SYN does not?

**Worked example.** A CiliumNetworkPolicy selects `app: api` and has one ingress rule: `fromEndpoints` with `app: web`, and `toPorts` with port 8080 TCP and the HTTP rule `method: GET`, `path: /v1/.*`. What happens to (a) `GET /v1/items` from a `web` pod, (b) `POST /v1/items` from a `web` pod, (c) `GET /v1/items` from a `batch` pod, and (d) a connection opened by the `api` pod to a database?

1. The policy has an ingress rule, so `api` pods are in default deny for ingress; it has no egress rule, so egress stays open.
2. (a) matches identity, port, method and path, so the proxy forwards it.
3. (b) passes layer 3 and 4 but fails the HTTP rule; the proxy answers with status 403 and the connection stays up.
4. (c) fails at layer 3: the identity of `batch` is not allowed, so the SYN is dropped and the client times out.
5. (d) is egress from `api`, which this policy does not restrict.

Answer: (a) forwarded, (b) refused with HTTP 403, (c) dropped at the packet level, (d) allowed.

**Now you, with some steps given.** A kubeadm cluster was initialised with `--skip-phases=addon/kube-proxy` and Cilium was installed with `kubeProxyReplacement=true` and nothing else. The Cilium agents cannot reach the API server at 10.96.0.1 port 443 and never become ready. Why, what is the fix, and how do you confirm afterwards that Cilium is handling Services?

1. 10.96.0.1 is the ClusterIP of the `kubernetes` Service; a ClusterIP only works once something on the node translates it.
2. With no kube-proxy, the only component that could translate it is the Cilium agent itself, which has not started yet.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how Cilium serves a ClusterIP without kube-proxy, and why policy keyed on identity keeps working when pods are replaced.

Sit it: `make sit UNIT=SEC-701/cilium_docs/u01`
