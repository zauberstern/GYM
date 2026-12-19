<img src="../../assets/sigils/accademia_aetheria.jpg" align="right" width="84" alt="Accademia Aetheria" />

# `CLD-502` — High-Yield `SAA-C03` (Day 40) → `SAP-C02` (Day 90) Bridge & Trap Cards

> **Execution Strategy:** Do not wait 90 days for your first cloud credential. Clear **Associate (`SAA-C03`, `>= 800/1000`) by Day 40** using `plan/MASTER_CHECKLIST.md` Phases 1–2 + Labs `L01–L10`, then push straight into **Professional (`SAP-C02`, Gate C `>= 90% × 2`) by Day 90**.
> **Pretest Rule:** Answer the inline prompts below *before* opening `references/decision-tables/`.

---

## Core Architectural Decision Rules (Mnemonic Medium — Auto-Harvested to FSRS)

<!-- Q: How do you eliminate NAT Gateway data processing charges for private subnet traffic to S3 and DynamoDB? -->
<!-- A: Attach free VPC Gateway Endpoints (route-table based) for S3 and DynamoDB instead of paid Interface Endpoints (PrivateLink) or NAT Gateways. -->

<!-- Q: When must you choose AWS PrivateLink (Interface Endpoint) over VPC Peering for exposing a SaaS service to 500 customer VPCs? -->
<!-- A: When customer VPCs have overlapping CIDRs, require unidirectional private exposure without transitive routing, or exceed VPC peering limits (125 max). -->

<!-- Q: In AWS Organizations, if an SCP allows S3:* but an IAM user's identity policy denies s3:DeleteObject, what is the effective permission? -->
<!-- A: Explicit Deny always wins; furthermore, SCPs only set permission boundaries (guardrails) and never grant permissions by themselves. -->

<!-- Q: Why choose ElastiCache for Redis (Multi-AZ w/ Auto-Failover) over Memcached when the prompt specifies HA + persistence + sub-millisecond reads? -->
<!-- A: Memcached is multithreaded and simple but has NO native replication, Multi-AZ failover, or persistence; Redis supports Multi-AZ auto-failover, snapshots, and sorted sets. -->

<!-- Q: How do you protect an RDS/Aurora database from connection exhaustion caused by bursty AWS Lambda concurrency spikes? -->
<!-- A: Place Amazon RDS Proxy between Lambda and RDS to pool and multiplex connections, and pair with SQS + Lambda Reserved Concurrency for write smoothing. -->

<!-- Q: When designing Multi-Region Active-Active low-latency global failover with static Anycast IPs, which service beats CloudFront for non-HTTP TCP/UDP traffic? -->
<!-- A: AWS Global Accelerator (uses 2 static Anycast IPs over the AWS global backbone with instant health-checked regional failover for TCP/UDP/HTTP). -->

<!-- Q: What is the fastest, lowest-operational-overhead way to migrate a 40 TB on-premises PostgreSQL database with minimal downtime? -->
<!-- A: AWS DMS (Full Load + CDC) paired with AWS Snowball Edge if WAN bandwidth is constrained, or Direct Connect + DMS CDC for continuous replication cutover. -->

<!-- Q: How do you enforce least-privilege cross-account S3 access when Account B writes objects into Account A's bucket? -->
<!-- A: Enable S3 Object Ownership = Bucket Owner Enforced (disables ACLs) and grant Account B's IAM Role access via the Bucket Policy. -->
