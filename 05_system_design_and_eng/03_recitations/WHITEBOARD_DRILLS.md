# 🧱 System Design — 45-Minute Whiteboard Recitation Drills

> **Method:** Every prompt must follow the **4-Step Staff Loop**:
> `1. Clarify & Back-of-the-Envelope (5m)` → `2. High-Level API & Data Model (10m)` → `3. Deep-Dive Bottlenecks & Failure Modes (20m)` → `4. Trade-offs & Observability (10m)`.

## Core Drill Queue (Alex Xu Vol 1 & 2 + DDIA)
1. **Rate Limiter + Distributed Counter** (Token bucket, Redis Lua atomicity, race conditions)
2. **Real-Time Order Book / Payment Ledger** (Idempotency keys, double-entry ledger, Spanner/serializable isolation)
3. **Notification / Webhook Fan-Out at 100k RPS** (Kafka partitioning, DLQ, exponential backoff, circuit breakers)
4. **Metrics & Distributed Tracing Pipeline** (Time-series ingestion, downsampling, cardinality explosion)
5. **Proximity / Geo-Search Service** (QuadTree vs Geohash, read/write ratio, cache invalidation)
