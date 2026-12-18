# Storage & Database Decision Table

## Storage

| Service | Use when |
|---------|----------|
| **S3** | Objects, data lake, backups, static web origin |
| **S3 Glacier / Instant Retrieval / Deep Archive** | Archival access patterns (match retrieval time to class) |
| **EBS** | EC2 block volumes; snapshots via Backup/DLM |
| **Instance store** | Ephemeral high IOPS; data disposable |
| **EFS** | Shared POSIX file for many Linux instances (Regional/One Zone modes) |
| **FSx** | Specialty file (Windows, Lustre, NetApp, OpenZFS) |
| **Storage Gateway** | Hybrid file/volume/tape bridge to AWS |

## Databases

| Service | Use when |
|---------|----------|
| **RDS** | Managed relational; Multi-AZ HA |
| **Aurora** | MySQL/Postgres-compatible, higher performance/features, Global DB themes |
| **DynamoDB** | Key-value/document at scale; serverless; single-digit ms |
| **ElastiCache / MemoryDB** | Cache / ultra-low latency key-value |
| **Redshift** | Warehouse / OLAP |
| **OpenSearch** | Search/log analytics |
| **Neptune / QLDB / Timestream / Keyspaces / DocumentDB** | Purpose-built (graph, ledger, time series, Cassandra-/Mongo-compatible cues) |

## Consistency / HA traps

| Trap | Truth |
|------|-------|
| Read replica for HA failover | Replicas primarily scale reads; Multi-AZ is HA pattern for RDS |
| DynamoDB always cheapest | Watch RCU/WCU / on-demand vs provisioned + indexes |
| One DB fits all | Pro loves **purpose-built** multi-DB designs |

## One-line rules

1. **Shared file across instances → EFS/FSx**; **single instance block → EBS**; **objects → S3**.  
2. **Relational + transactions → RDS/Aurora**; **massive key-value → DynamoDB**.  
3. Pick DB from **access pattern**, not familiarity.
