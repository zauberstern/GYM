# Networking and Kubernetes: A Layered Approach: Test Forms

`SEC-701` · [assignment sheets](strong_lancey.md) · [answer key](strong_lancey.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: The wire: Ethernet, IP, TCP, TLS and reading a capture

`SEC-701/strong_lancey/u01`

**Form A**

- **a1.** Two captures are taken on a client pod. In capture 1 the client sends `[S]` to 10.244.2.7 port 5432 at 0 s, 1 s, 3 s and 7 s and nothing comes back. In capture 2 the client sends `[S]` to 10.244.2.8 port 5432 and receives `[R.]` within a millisecond. For each capture say what happened to the SYN and name one likely cause.
- **a2.** A client verifies a server chain on 2026-05-10. The leaf is valid from 2026-03-01 to 2026-05-30 and has the subject alternative name `DNS:api.shop.svc`. The intermediate is valid from 2025-05-01 to 2026-05-01. The root is valid until 2035. The client connects to the name `api.shop.svc`. Does verification succeed? Name every check that fails.

**Form B**

- **b1.** Two captures are taken on a client pod. In capture 1 the client sends `[S]` to 10.244.4.9 port 6379 and receives an ICMP message `10.244.4.9 tcp port 6379 unreachable`. In capture 2 the client completes `[S]`, `[S.]`, `[.]` with 10.244.4.10 port 6379 and the server then sends `[F.]` before any data. For each capture say at which layer the connection failed and name one likely cause.
- **b2.** A mesh issues workload certificates valid for 24 hours. A server presents a leaf valid from 2026-06-01 00:00 UTC to 2026-06-02 00:00 UTC with the name `URI:spiffe://cluster.local/ns/pay/sa/api`; the intermediate and root are valid for years. The client's clock reads 2026-05-31 23:50 UTC, and the client's policy only allows the peer identity `spiffe://cluster.local/ns/pay/sa/web`. Name the two independent reasons the connection is refused.

**Explain (both forms).** Explain how you decide from a packet capture at which layer a failing connection breaks, and what you check next at each layer.

## u02: Linux networking: routing, netfilter, iptables, nftables and conntrack

`SEC-701/strong_lancey/u02`

**Form A**

- **a1.** A node's `filter` table has `-P FORWARD DROP` and these rules in order: (1) `-A FORWARD -m conntrack --ctstate RELATED,ESTABLISHED -j ACCEPT`, (2) `-A FORWARD -s 10.244.0.0/16 -d 10.244.0.0/16 -p tcp --dport 8080 -j ACCEPT`, (3) `-A FORWARD -s 10.244.1.0/24 -j REJECT`, (4) `-A FORWARD -d 10.244.2.0/24 -p tcp --dport 5432 -j ACCEPT`. Give the verdict and the deciding rule for these new connections: (a) 10.244.1.4 to 10.244.2.7 TCP 8080, (b) 10.244.1.4 to 10.244.2.7 TCP 5432, (c) 10.244.3.9 to 10.244.2.7 TCP 5432, (d) 10.244.3.9 to 10.244.2.7 UDP 53.
- **a2.** Pod 10.244.1.4 on node 1 connects to the ClusterIP 10.96.0.50 port 80. kube-proxy in iptables mode picks the endpoint 10.244.2.8 port 8080 on node 2. Give the source and destination address and the destination port of the request as seen by `tcpdump` (a) inside the client pod and (b) inside the server pod, and of the reply as seen (c) inside the client pod.

**Form B**

- **b1.** A node runs this nftables chain: `chain forward { type filter hook forward priority 0; policy drop; ct state established,related accept; ip saddr 10.20.0.0/16 tcp dport 443 accept; ip daddr 10.20.5.0/24 drop; ip saddr 10.20.5.0/24 udp dport 53 accept; }`. Give the verdict and the deciding statement for these new flows: (a) 10.20.1.3 to 10.20.5.8 TCP 443, (b) 10.20.1.3 to 10.20.5.8 TCP 22, (c) 10.20.5.8 to 10.20.9.2 UDP 53, (d) 10.20.5.8 to 10.20.9.2 TCP 53.
- **b2.** A NodePort Service on port 30080 has `externalTrafficPolicy: Cluster` and one endpoint, 10.244.2.8 port 8080, on node 2. A client at 203.0.113.7 connects to node 1 at 192.168.1.11 port 30080. With kube-proxy in iptables mode, which source address does the server pod see, why, and what changes if the policy is set to `Local`?

**Explain (both forms).** Explain the path of the first packet and of the later packets of a connection from a pod to a ClusterIP when kube-proxy runs in iptables mode.

## u03: Network namespaces, CNI, overlays, MTU and secondary interfaces

`SEC-701/strong_lancey/u03`

**Form A**

- **a1.** A node's CNI configuration has the fragment `"type": "bridge", "bridge": "cni0", "isGateway": true, "ipMasq": true, "ipam": {"type": "host-local", "subnet": "10.244.3.0/24"}`. Which address does `cni0` get, which address does the first pod get, how many pods can receive an address, and with which source address does a pod's packet to 8.8.8.8 leave the node?
- **a2.** A pod carries the annotation `k8s.v1.cni.cncf.io/networks: storage-net`, and `storage-net` is a NetworkAttachmentDefinition in the pod's namespace that uses macvlan on the node's `eth1` with the range 192.168.50.0/24. Which interfaces does the pod have, which one carries its default route, and does a default-deny NetworkPolicy in the namespace filter traffic on the second interface?

**Form B**

- **b1.** A node's `host-local` IPAM configuration reads `"subnet": "10.244.8.0/25", "rangeStart": "10.244.8.10", "rangeEnd": "10.244.8.100", "gateway": "10.244.8.1"`. How many pods on this node can receive an address, which is the highest address the /25 itself could hold for a host, and what happens to the next pod scheduled once the range is used up?
- **b2.** A pod in namespace `tenant-b` carries the annotation `k8s.v1.cni.cncf.io/networks: tenant-a/backup-net@bk0`. What is the pod asking Multus for, what will the extra interface be called, and which Multus setting makes a multi-tenant cluster refuse this request?

**Explain (both forms).** Explain what happens between the kubelet deciding to start a pod and the pod having a working address, and who does each step.

## u04: Services, cluster DNS, and Gateway API across namespaces

`SEC-701/strong_lancey/u04`

**Form A**

- **a1.** A Gateway `shared-gw` in namespace `infra` has a listener with `allowedRoutes: namespaces: from: Selector` and the selector `matchLabels: gateway-access: "true"`. Namespace `tenant-a` carries that label and `tenant-b` does not. Each tenant creates an HTTPRoute with a `parentRefs` entry naming `shared-gw` in `infra`. Which route serves traffic, how does the other tenant see the refusal, and what would happen with `allowedRoutes` left out?
- **a2.** Namespace `web` has a policy that denies all egress, plus one that lets pods labelled `app: front` send TCP to pods labelled `app: api` on port 8080. From a `front` pod, a request to `http://api.web.svc:8080` fails with a name resolution timeout, while a request to the pod IP of `api` succeeds. What is missing, and what exactly must the extra rule allow?

**Form B**

- **b1.** An HTTPRoute in namespace `tenant-b` is attached to a Gateway and lists a `backendRefs` entry for the Service `billing` in namespace `tenant-a`, port 8080. No other objects exist. What happens to requests on this route, which status condition shows it, and which object, in which namespace, would allow the reference?
- **b2.** A namespace denies all egress except UDP port 53 to the cluster DNS pods. Most lookups work, but one name with many address records fails. A capture shows the UDP query, a UDP response with the `TC` flag set, then `[S]` segments to 10.96.0.10 port 53 retransmitted with no answer. Explain the capture and give the fix.

**Explain (both forms).** Explain how Gateway API splits the work of exposing `https://shop.example.com/cart` between the platform owner and a tenant, and where each can see why a route does not work.
