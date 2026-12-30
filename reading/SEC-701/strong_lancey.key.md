# Networking and Kubernetes: A Layered Approach: Answer Key

`SEC-701` · [assignment sheets](strong_lancey.md) · [test forms](strong_lancey.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: The wire: Ethernet, IP, TCP, TLS and reading a capture

**Opening questions**

1. 1460 bytes: 1500 minus 20 bytes of IPv4 header and 20 bytes of TCP header.
2. SYN, then SYN with ACK, then ACK. `tcpdump` prints `[S]`, `[S.]` and `[.]`.

**The steps left to you**

1. Compute the number of addresses in a /24.
2. Read the third octet of the pod address to name its node range.

Answer: 256 node ranges of 256 addresses each (254 once the network and broadcast addresses are left out). The pod is in 10.244.37.0/24.

**Form A**

- **a1.** Capture 1: the SYN or its reply is being discarded silently; the sender retransmits with doubling gaps. Likely causes are a policy or firewall rule with a drop action, or no route back. Capture 2: the SYN reached a host whose TCP stack answered with a reset, so the path works and nothing listens on that port (or a rule rejects with a TCP reset). A drop points at the network or policy; a reset points at the destination host.
- **a2.** It fails. The name matches and the leaf is inside its validity period, but the intermediate expired on 2026-05-01, nine days earlier, so the chain is not valid. Every certificate in the chain must be valid at the time of the check. The fix is a renewed intermediate and a leaf served with the new chain.

**Form B**

- **b1.** Capture 1: a closed TCP port answers with a reset, not with ICMP, so the ICMP port unreachable comes from a packet filter rule with a reject action (the default reject type of iptables) on the host or on the path. The failure is at the network layer, by policy. Capture 2: the handshake completed, so routing, policy and the listener are fine; the application accepted and closed the connection. The failure is in the application, for example a connection limit or an access list in the server itself.
- **b2.** First, by the client's clock the leaf is not yet valid (its start is 10 minutes in the future), so chain verification fails; the fix is clock synchronisation, or issuing with a start time set slightly in the past. Second, even with a valid chain the peer identity is `.../sa/api`, not `.../sa/web`, so authorisation refuses it. Authentication (is the chain valid) and authorisation (is this identity allowed) are separate checks.

**Explanation: one point for each**

- No ARP or neighbour reply for the next hop means the fault is on the local link or in the address plan, before IP routing matters.
- A SYN that is retransmitted with no answer means a silent drop or a missing return route; capture at the destination to see whether the SYN arrived.
- A reset or an ICMP unreachable is an active refusal: a reset comes from a host with no listener, an ICMP reject usually from a filter rule.
- A completed handshake followed by a TLS alert points at certificates: validity dates, trust chain, name or client certificate.
- A completed handshake and TLS session with an error status or an early close is an application fault, and the network is cleared.

## u02: Linux networking: routing, netfilter, iptables, nftables and conntrack

**Opening questions**

1. The `nat` table: `PREROUTING` for packets arriving on an interface, `OUTPUT` for locally generated packets.
2. By conntrack. Only the first packet of a connection traverses the `nat` table; the connection entry then rewrites later packets the same way and reverses the change on replies.

**The steps left to you**

1. Match 10.244.1.9 and 192.168.1.13 against the /24 routes.
2. Find which route is left for 10.244.3.4 and say where the packet goes.

Answer: 10.244.0.5: direct on `cni0`. 10.244.1.9: via 192.168.1.12 on `eth0`. 192.168.1.13: direct on `eth0`. 10.244.3.4: only the default route matches, so it goes to 192.168.1.1, the outside gateway. That is the fault: the route for the pod range of a fourth node is missing.

**Form A**

- **a1.** (a) Accepted by rule 2. (b) Rejected by rule 3, which comes before rule 4; the sender gets an ICMP port unreachable. (c) Accepted by rule 4. (d) No rule matches, so the chain policy drops it silently. Replies to (a) and (c) are accepted by rule 1.
- **a2.** (a) 10.244.1.4 to 10.96.0.50 port 80: the rewrite happens on node 1 after the packet leaves the pod. (b) 10.244.1.4 to 10.244.2.8 port 8080: the destination was rewritten and the source kept. (c) The reply appears to come from 10.96.0.50 port 80: conntrack on node 1 reverses the translation before the packet enters the client pod. The ClusterIP never appears on the wire between the nodes.

**Form B**

- **b1.** (a) Accepted by the `tcp dport 443` rule, which comes before the drop for the 10.20.5.0/24 destination. (b) Dropped by `ip daddr 10.20.5.0/24 drop`. (c) Accepted by the last rule. (d) No rule matches, so the chain policy drops it. Replies to (a) and (c) are accepted by the `ct state` rule.
- **b2.** The pod sees an address of node 1, not 203.0.113.7. Node 1 rewrites the destination to the pod and also masquerades the source, so that the reply returns through node 1 where conntrack can reverse both changes. With `Local` the node does not masquerade and the client address is kept, but a node only serves endpoints of its own: node 1 has none, so connections to node 1 are dropped and the client or load balancer must use node 2.

**Explanation: one point for each**

- The ClusterIP is not assigned to any interface; it exists only as a match in the `nat` table rules on every node.
- The first packet passes `PREROUTING` (or `OUTPUT` for host processes), jumps to the Service chain and one endpoint chain is picked at random.
- The endpoint chain rewrites the destination to a pod address and port, and conntrack records the mapping.
- Later packets and replies never traverse the `nat` rules again; conntrack applies and reverses the recorded translation.
- Rules are walked in sequence, so the cost of the first packet and of every rule update grows with the number of Services, which is what IPVS and eBPF maps avoid.

## u03: Network namespaces, CNI, overlays, MTU and secondary interfaces

**Opening questions**

1. It connects the pod's network namespace to the host's. One end is `eth0` inside the pod; the other end sits in the host namespace, attached to a bridge or routed directly.
2. 50 bytes: the inner Ethernet header (14), the VXLAN header (8), the outer UDP header (8) and the outer IPv4 header (20).

**The steps left to you**

1. Add up the inner Ethernet, VXLAN, UDP and outer IPv6 headers.
2. Subtract the overhead from 1500, then subtract the inner IPv4 and TCP headers.

Answer: Overhead $14 + 8 + 8 + 40 = 70$ bytes, pod MTU 1430, MSS 1390.

**Form A**

- **a1.** `host-local` takes the first address of the subnet, 10.244.3.1, as the gateway, and `isGateway` assigns it to `cni0`. The first pod gets 10.244.3.2. Pods can use 10.244.3.2 to 10.244.3.254, which is 253 addresses. `ipMasq` makes the node masquerade traffic from this network to destinations outside it, so the packet leaves with the node's own address.
- **a2.** The pod has `lo`, `eth0` from the cluster's default network and `net1` from the attachment. The default route and the pod IP reported in the pod status stay on `eth0`. A standard NetworkPolicy is enforced by the plugin of the default network and covers `eth0` only; traffic on `net1` bypasses it. The secondary network needs its own control, for example a separate multi-network policy implementation or isolation in the underlying network.

**Form B**

- **b1.** 10 to 100 inclusive is 91 addresses, so 91 pods. A /25 starting at 10.244.8.0 ends at 10.244.8.127 (broadcast), so the highest host address is 10.244.8.126. For the 92nd pod the plugin's ADD call fails because no address is free; the sandbox cannot be created, the pod stays in `ContainerCreating` and its events show the failed sandbox creation with the IPAM error.
- **b2.** It asks for an extra interface from the NetworkAttachmentDefinition `backup-net` that lives in namespace `tenant-a`, and the part after `@` names the interface `bk0` (without it the name would be `net1`). By default Multus accepts a reference into another namespace, so tenant B could join tenant A's network. Setting `namespaceIsolation` to true in the Multus configuration makes it refuse attachments from other namespaces, and the pod then fails to start with a sandbox error.

**Explanation: one point for each**

- The container runtime creates the pod sandbox with a new network namespace that all containers of the pod share.
- The runtime, not the kubelet, calls the CNI plugins listed in the node's configuration with the ADD command and the path of the namespace.
- The main plugin creates the interface, typically a veth pair with one end moved into the namespace, and wires the host end to a bridge, a route or an eBPF program.
- The IPAM plugin allocates an address from the node's range, and the plugin sets the address and routes inside the namespace.
- The result goes back to the runtime and into the pod status; on deletion the runtime calls DEL so the address is released.

## u04: Services, cluster DNS, and Gateway API across namespaces

**Opening questions**

1. The name has fewer than 5 dots, so the resolver first tries it with each search domain appended, getting a negative answer each time, and only then asks for `example.com` itself.
2. For a headless Service, one address record per ready pod behind it. For a ClusterIP Service, the single virtual address of the Service.

**The steps left to you**

1. Count the names tried with `ndots:5`, including the final absolute one.
2. Compare 3 dots with `ndots:2` and say which name is tried first.
3. State what a trailing dot does.

Answer: With `ndots:5`: four names, three failing search attempts and then the name itself. With `ndots:2`: the name is tried as written first, so one. Writing the name with a trailing dot, `payments.internal.example.com.`, makes it absolute and skips the search list.

**Form A**

- **a1.** Only the route in `tenant-a` attaches. The route in `tenant-b` is not attached; its status for that parent shows the condition `Accepted` as false with the reason `NotAllowedByListeners`. With `allowedRoutes` left out the default is `from: Same`, so only routes in `infra` itself could attach and both tenant routes would be refused.
- **a2.** The DNS query is blocked by the default deny. Add an egress rule to the cluster DNS pods: a `to` entry combining a `namespaceSelector` for `kubernetes.io/metadata.name: kube-system` with a `podSelector` for `k8s-app: kube-dns`, on port 53 for both UDP and TCP. Connections to the Service address then work as well, because policy is applied to the pod the connection is translated to.

**Form B**

- **b1.** A reference across namespaces is not honoured without consent from the target namespace. The route's `ResolvedRefs` condition is false with the reason `RefNotPermitted`, and requests that match the rule get a 500 response. A ReferenceGrant in `tenant-a`, the namespace of the Service, allows it: `from` lists group `gateway.networking.k8s.io`, kind `HTTPRoute`, namespace `tenant-b`, and `to` lists the core group and kind `Service`. For a zero-trust cluster the absence of the grant is the control.
- **b2.** The answer did not fit in the UDP response, so the server set the truncation flag and the resolver retried over TCP. The policy only allows UDP 53, so the TCP SYN is dropped and the lookup times out. Allow TCP port 53 to the DNS pods as well as UDP.

**Explanation: one point for each**

- A GatewayClass names the controller that implements gateways; it is installed with the infrastructure.
- A Gateway, owned by the platform operator, defines listeners: port, protocol, hostname, TLS certificate and which namespaces may attach routes.
- An HTTPRoute, owned by the tenant, attaches with `parentRefs` and matches hostnames, paths and headers to backends.
- A backend or certificate in another namespace needs a ReferenceGrant created in that namespace, so the owner of the target consents.
- Status conditions report each step: `Accepted` and `Programmed` on the Gateway, `Accepted` and `ResolvedRefs` per parent on the route.
