# Cilium documentation: Answer Key

`SEC-701` · [assignment sheets](cilium_docs.md) · [test forms](cilium_docs.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Cilium: services without kube-proxy, identity policy and Hubble flows

**Opening questions**

1. On a numeric security identity. Each distinct set of security-relevant labels gets one identity, and all pods with the same labels share it.
2. That the datapath itself discarded the packet because of policy, at which endpoint, and the identities, namespaces and pod names of source and destination.

**The steps left to you**

1. Name the two installation values that give the agent a direct address for the API server.
2. Name one check on the Cilium side and one on the iptables side that shows Services are served from eBPF maps.

Answer: The agent needs the API server to start but is itself the component that would make the ClusterIP reachable. Set `k8sServiceHost` and `k8sServicePort` to the real address and port of the API server (for example the control plane endpoint and 6443). Afterwards the agent's status output reports the kube-proxy replacement as enabled and its service list shows the ClusterIPs with their backends, while `iptables-save` on a node contains no `KUBE-SVC` chains.

**Form A**

- **a1.** (a) Forwarded. (b) Dropped: `db` is in default deny for ingress and `web` is not allowed. (c) Dropped: the rule only opens port 5432. (d) Forwarded: the policy has no egress section, so `db` is not in default deny for egress. (e) Forwarded: no policy selects `api`, so it has no default deny at all.
- **a2.** It proves the attempt reached the datapath and was discarded there by network policy: a new connection (SYN) from a pod of tenant B, with identity 48213, to the database pod of tenant A on port 5432 was dropped, so the block was a control and not an accident of routing. The command is `hubble observe --verdict DROPPED --from-namespace tenant-b --to-namespace tenant-a`. Drops are counted in `hubble_drop_total`, labelled with the reason, once the drop metric is enabled.

**Form B**

- **b1.** The policy puts `pay` in default deny for egress, so its DNS queries are dropped and the name never resolves. Cilium also learns which addresses belong to a name only by seeing the DNS answers in its DNS proxy. The extra rule must (1) allow egress to the cluster DNS pods on port 53, and (2) carry a DNS rule on that port, for example `rules: dns:` with `matchPattern: "*"`, so the queries pass through the proxy. Allowing port 53 without the DNS rule lets names resolve but leaves the name-to-address mapping unknown, so the connection to port 443 is still dropped.
- **b2.** At layer 7: the connection was allowed, and the proxy refused this one request because no HTTP rule allows `DELETE` on that path. The client received an HTTP 403 response. Methods and paths are only visible when a layer 7 rule sends the port through the proxy; with a layer 4 rule the request would have been forwarded and recorded only as TCP. The command is `hubble observe --namespace tenant-a --protocol http --verdict DROPPED`.

**Explanation: one point for each**

- eBPF programs attached at the socket layer and at the network devices look the Service address up in a hash map of backends; there is no chain of rules to walk.
- For connections opened by pods and host processes the translation happens once, at connect time, so no per-packet address rewriting is needed.
- The agent needs a direct address for the API server, because the `kubernetes` ClusterIP does not work until the agent runs.
- An identity belongs to a set of labels, and each endpoint's policy map lists allowed identities and ports; a replacement pod with the same labels only adds an address-to-identity entry.
- Hubble reads the events of the same datapath, so every forwarded or dropped flow is recorded with identities, verdict and reason.
