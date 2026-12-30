# Cilium documentation: Test Forms

`SEC-701` · [assignment sheets](cilium_docs.md) · [answer key](cilium_docs.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Cilium: services without kube-proxy, identity policy and Hubble flows

`SEC-701/cilium_docs/u01`

**Form A**

- **a1.** In namespace `tenant-a` one CiliumNetworkPolicy selects `app: db` and has a single ingress rule: `fromEndpoints` with `app: api`, `toPorts` with port 5432 TCP. No other policy exists. Say whether each flow is forwarded or dropped: (a) `api` to `db` on 5432, (b) `web` to `db` on 5432, (c) `api` to `db` on 9187, (d) `db` to an address on the internet, (e) `web` to `api` on 8080.
- **a2.** During a scripted attack Hubble prints `tenant-b/scan-7d (ID:48213) -> tenant-a/db-0:5432 (ID:31007) Policy denied DROPPED (TCP Flags: SYN)`. State what this line proves for the attack log, give a `hubble observe` command that lists only such flows between the two tenants, and name the Prometheus metric family in which Hubble counts them.

**Form B**

- **b1.** A CiliumNetworkPolicy selects `app: pay` and has one egress rule: `toFQDNs` with `matchName: api.bank.example`, and `toPorts` with port 443 TCP. Nothing else is allowed. The `pay` pod cannot connect to `api.bank.example`. Explain why, and state the two things the extra egress rule must contain for the name-based rule to work.
- **b2.** During a scripted attack Hubble prints `tenant-a/web-5c (ID:22110) -> tenant-a/api-9f:8080 (ID:22544) http-request DROPPED (HTTP/1.1 DELETE http://api:8080/v1/items/7)`. At which layer was this refused, what did the client receive, why did a plain layer 4 rule not produce such a record, and which `hubble observe` command lists only such flows in the namespace?

**Explain (both forms).** Explain how Cilium serves a ClusterIP without kube-proxy, and why policy keyed on identity keeps working when pods are replaced.
