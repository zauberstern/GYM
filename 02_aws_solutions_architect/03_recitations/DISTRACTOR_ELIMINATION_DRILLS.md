<img src="../../assets/sigils/collegium_cloud_citadel.svg" align="right" width="68" alt="Citadella Nubium" />

# 🎯 AWS Solutions Architect — Distractor Elimination Recitations

> **Method:** Every AWS exam question gives 4 plausible architectures. Never just pick the right answer — explicitly state **why each of the 3 distractors fails** (Cost, High Availability, Security, Operational Overhead, or Hard Service Limit).

## Classic Exam Trade-Off Traps ("Why Distractors Fail")

| Keyword in Prompt | Winning AWS Pattern | Trap to Eliminate |
| :--- | :--- | :--- |
| *"Sub-millisecond cache + HA failover"* | **ElastiCache for Redis (Multi-AZ w/ Auto-Failover)** | Memcached (no native Multi-AZ replication/failover) |
| *"Cut NAT Gateway data charges to S3/DynamoDB"* | **VPC Gateway Endpoints (Free!)** | Interface Endpoints (PrivateLink charges hourly + per-GB) |
| *"Unpredictable spiky serverless DB"* | **DynamoDB On-Demand** or **Aurora Serverless v2** | Provisioned RDS without Read Replicas / Proxy |
| *"Cross-account private SaaS exposure without VPC peering CIDRs"* | **AWS PrivateLink (NLB + Endpoint Service)** | VPC Peering (fails on overlapping CIDRs, transitive routing) |
| *"Decouple 100k+ TPS bursty writes to RDS"* | **SQS + Lambda (with Reserved Concurrency) + RDS Proxy** | Direct API Gateway → Lambda → RDS (exhausts DB connections) |

## Weekly Recitation Protocol (Thu 60m)
1. Pull **20 mixed-domain questions** from all previously covered phases (interleaved!).
2. For every miss, log the **exact architectural constraint missed** in [`../plan/ERROR_LOG_TEMPLATE.md`](../plan/ERROR_LOG_TEMPLATE.md).
