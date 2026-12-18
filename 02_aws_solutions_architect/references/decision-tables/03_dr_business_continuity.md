# DR & Business Continuity Decision Table

## Map RTO/RPO → strategy

| Strategy | RTO | RPO | Relative cost | Notes |
|----------|-----|-----|---------------|-------|
| **Backup & restore** | Hours–days | Hours (backup frequency) | Lowest | OK if long outage acceptable |
| **Pilot light** | Tens of minutes–hours | Low–moderate | Low–medium | Core data replicated; scale out on disaster |
| **Warm standby** | Minutes | Low | Medium–high | Scaled-down always-on replica env |
| **Multi-site active/active** | Near-zero | Near-zero | Highest | Multi-Region active; complex consistency |

## Supporting choices

| Requirement | Prefer |
|-------------|--------|
| DB failover within Region | RDS/Aurora **Multi-AZ** |
| Read scaling / regional read locality | Read replicas (async — RPO ≠ 0) |
| Cross-Region DB DR | Cross-Region replica / Aurora Global features as applicable |
| Block/file backup automation | AWS Backup / DLM snapshots |
| Server replication DR | Elastic Disaster Recovery (exam awareness) |
| Traffic shift | Route 53 health checks + failover / weighted / latency |

## One-line rules

1. Read **RTO/RPO numbers first**, then pick strategy — not the reverse.  
2. **Multi-AZ ≠ Multi-Region**; Multi-AZ handles AZ failure, not Region failure.  
3. Active/active only when business pays for complexity + near-zero downtime.  
4. Always look for **tested** recovery (exam loves “test DR / game day”).
