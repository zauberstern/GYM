# Connectivity Decision Table

## VPC-to-VPC / hybrid path selection

| Option | Transitive routing | Typical use | Avoid when |
|--------|-------------------|-------------|------------|
| **VPC Peering** | No (non-transitive) | Few VPCs, simple pairwise, low ops | Many VPCs (mesh explosion); need shared inspection |
| **Transit Gateway** | Yes (hub-and-spoke) | Many VPCs, hybrid hub, centralized routing | Tiny 2-VPC lab only (overkill/cost) |
| **AWS PrivateLink** | N/A (service endpoint pattern) | Expose service privately across accounts/VPCs without peering | You need full network reachability between VPCs |
| **Site-to-Site VPN** | Via CGW/TGW attachment | Quick hybrid, encrypted over Internet, backup to DX | Consistent multi-Gbps / strict latency SLA alone |
| **Direct Connect** | Private dedicated | Steady high throughput, consistent network performance | Short-term burst only; no DX lead time |
| **DX + VPN backup** | Hybrid resilience | Production hybrid needing failover path | Cost-insensitive single path OK |

## Direct Connect flavors (exam cues)

| Flavor | Cue |
|--------|-----|
| Dedicated connection | 1/10/100 Gbps at DX location; you manage LOA-CFA |
| Hosted connection | Partner-provisioned; capacity from partner |
| Hosted VIF | VIF on someone else’s DX (partner/account patterns) |

## DNS hybrid

| Need | Prefer |
|------|--------|
| Resolve Route 53 private hosted zones from on-prem | Route 53 Resolver **inbound** endpoints |
| Resolve on-prem DNS from VPC | Resolver **outbound** endpoints + forwarding rules |
| Simple public DNS routing | Route 53 public hosted zone + routing policies |

## One-line rules

1. **Many VPCs + hybrid → TGW**; two VPCs simple → peering.  
2. **Publish a service privately to consumers → PrivateLink**, not peering mesh.  
3. **Production hybrid throughput/consistency → DX**; **VPN** for crypto overlay / backup / speed-to-deploy.  
4. **Non-transitive** is the classic peering trap.
