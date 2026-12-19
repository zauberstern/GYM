"""
Bespoke, 100% original transformative knowledge catalog for all 48 System Design & Engineering
compendium resources. Zero verbatim excerpts, zero publisher copy, zero shadow-library strings.
Each entry maps a deterministic substring key to rich Problem Space, Solution Space,
End-to-End Trade-Offs (Pros/Cons/Alternatives), Thematic Mastery Map, and FSRS Recall Cards.
"""

from __future__ import annotations

# Each entry: (match_substring_lower, clean_title, authors, course, role, problem_space, solution_space, tradeoffs, units, qa_pairs)
SYS_CATALOG: list[dict] = [
    {
        "match": "philosophy of software design",
        "title": "A Philosophy of Software Design (2nd Ed.)",
        "authors": "John Ousterhout",
        "course": "SYS-601",
        "role": "Core software modularity & complexity-control monograph",
        "problem": [
            "Software projects rarely die from a single catastrophic bug; they suffocate under incremental **complexity** (change amplification, cognitive load, and unknown unknowns).",
            "Tactical programming ('just get the ticket working') compounds technical debt faster than teams can refactor, while dogmatic over-decomposition ('shallow classes' with 5-line methods) pushes complexity into caller glue code.",
        ],
        "solution": [
            "**Deep Modules:** Maximize functionality hidden behind a simple, narrow interface; pull complexity downward into the implementation rather than leaking configuration knobs to callers.",
            "**Information Hiding & Strategic Programming:** Invest 10–20% of design effort in clean abstractions, define errors out of existence where semantically sound, and write comments that capture *why* and non-obvious invariants rather than repeating code.",
        ],
        "tradeoffs": [
            ("Deep Modules vs. Micro-Decomposition", "Slashes cognitive load and change amplification across call sites.", "Over-generalizing too early creates speculative 'god modules' that resist legitimate domain splits.", "Rule of Three + Domain-Driven bounded contexts."),
            ("Define Errors Out of Existence", "Eliminates defensive boilerplate and rare crash paths in callers.", "Dangerous if applied to financial/safety invariants where silent swallowing masks corruption.", "Explicit Result/Error types at trust boundaries; fail-fast on invariant violation."),
            ("Strategic Investment (10–20%)", "Compounds velocity over multi-year codebases.", "Can slow early throwaway prototypes where product-market fit is still unvalidated.", "Time-boxed spike → deliberate rewrite before production hardening."),
        ],
        "units": [
            "Complexity Taxonomy: Change Amplification, Cognitive Load & Unknown Unknowns",
            "Strategic vs. Tactical Programming Economics",
            "Deep Modules, Interface Design & Information Hiding",
            "Pulling Complexity Downward & General-Purpose vs. Special-Purpose Design",
            "Defining Errors Out of Existence & Exception Aggregation",
            "Comments as Design Verification & Naming Precision",
        ],
        "qa": [
            ("What defines a 'deep module' in software design, and why do 'shallow modules' increase system complexity?",
             "A deep module provides rich functionality behind a narrow, simple interface (e.g., Unix file I/O). Shallow modules have interfaces nearly as complex as their implementations, forcing callers to juggle extra abstractions without reducing cognitive load."),
            ("When is 'defining errors out of existence' an anti-pattern?",
             "When silencing or normalizing an error violates a hard correctness, security, or financial invariant (e.g., ledger debit failure or auth mismatch), turning a loud failure into silent data corruption."),
        ],
    },
    {
        "match": "advanced algorithms and data structures",
        "title": "Advanced Algorithms and Data Structures",
        "authors": "Marcello La Rocca",
        "course": "ALG-601",
        "role": "Applied post-CLRS data structures for spatial, probabilistic & optimization workloads",
        "problem": [
            "Standard hash maps and balanced BSTs break down under modern systems workloads: nearest-neighbor geospatial queries, memory-constrained membership testing, fuzzy string matching, and NP-hard combinatorial scheduling.",
            "Engineers often reach for brute-force scans or external SaaS dependencies when a specialized in-memory structure solves the problem in microseconds with bounded memory.",
        ],
        "solution": [
            "**Priority & Probabilistic Structures:** D-way heaps for cache-friendly priority queues, Treaps (randomized BST + heap), and Bloom filters for sub-linear memory membership checks.",
            "**Spatial & Multi-Dimensional Indexing:** k-d trees, SS-trees, and R-tree intuition for range and k-NN queries in high-throughput search and mapping.",
            "**Metaheuristics & Graph Optimization:** Simulated annealing, genetic algorithms, and gradient-free search when exact dynamic programming is intractable.",
        ],
        "tradeoffs": [
            ("Bloom Filters", "Orders-of-magnitude memory reduction with O(k) lookup; zero false negatives.", "Non-zero false positives; standard Bloom filters cannot delete items (requires Counting/Cuckoo variants).", "Cuckoo filters, Quotient filters, or exact HashSet when RAM is abundant."),
            ("k-d Trees / Spatial Trees", "Sub-linear nearest-neighbor search in low dimensions (2D–10D).", "Suffers the 'curse of dimensionality' above ~20D, degrading toward O(N) linear scans.", "HNSW (Hierarchical Navigable Small World) or IVF-PQ for high-dimensional vector search."),
            ("Metaheuristics (Simulated Annealing / GA)", "Finds strong feasible solutions to NP-hard routing/scheduling problems.", "No optimality guarantee; sensitive to cooling schedules and hyperparameter tuning.", "ILP/SAT/SMT solvers (OR-Tools, Z3) for medium-sized exact instances."),
        ],
        "units": [
            "Cache-Friendly Priority Queues (D-Way Heaps) & Treaps",
            "Probabilistic Membership: Bloom Filters & False-Positive Sizing",
            "Prefix & String Indexing: Tries, Radix Trees & Disjoint Sets",
            "Spatial Partitioning: k-d Trees, SS-Trees & Nearest-Neighbor Search",
            "Graph Search, Shortest Paths & Planar Embedding",
            "Metaheuristics: Gradient Descent, Simulated Annealing & Genetic Algorithms",
        ],
        "qa": [
            ("Why do k-d trees degrade on 128-dimensional embeddings, and what replaces them in production?",
             "In high dimensions, almost all points are nearly equidistant and hyperspheres intersect nearly every axis-aligned hyperplane, forcing the search to visit most leaves (~O(N)). Production systems use approximate nearest-neighbor indexes like HNSW or IVF-PQ."),
        ],
    },
    {
        "match": "building multi-tenant saas",
        "title": "Building Multi-Tenant SaaS Architectures",
        "authors": "Tod Golding",
        "course": "SYS-601",
        "role": "Control-plane / application-plane SaaS isolation & noisy-neighbor architecture",
        "problem": [
            "Single-tenant deployments destroy unit economics and operational agility as customer counts scale, yet naive shared-database multi-tenancy triggers catastrophic cross-tenant data leaks, noisy-neighbor tail-latency spikes, and compliance rejection by enterprise buyers.",
        ],
        "solution": [
            "**Control Plane vs. Application Plane:** Separate tenant onboarding, identity, billing, metering, and tier management from core business microservices.",
            "**Spectrum of Isolation (Silo / Pool / Bridge):** Match tenant tiers to physical vs. logical isolation — dedicated VPC/DB for enterprise regulated tiers, pooled compute + Row-Level Security / scoped IAM credentials for standard tiers.",
            "**Tenant-Aware Observability & Throttling:** Propagate signed tenant context (`tenant_id`, `tier`) in every JWT/RPC header to drive per-tenant rate limits, cost attribution, and bulkhead isolation.",
        ],
        "tradeoffs": [
            ("Silo Model (Dedicated per Tenant)", "Strongest blast-radius isolation, trivial compliance & per-tenant cost tracking.", "High idle infrastructure cost, complex fleet-wide schema migrations, and account/VPC quota limits.", "Bridge model (pooled compute + siloed storage) or Pool model."),
            ("Pool Model (Shared Compute + DB)", "Highest infrastructure margin, instant onboarding, single deployment pipeline.", "Noisy-neighbor contention; one missing WHERE tenant_id clause causes a severe breach.", "PostgreSQL RLS + token-vended IAM session policies + cell-based sharding."),
        ],
        "units": [
            "SaaS Mental Model: Control Plane vs. Application Plane",
            "Tenant Isolation Models: Silo, Pool & Bridge Trade-Offs",
            "Tenant Onboarding, Identity Federation & Context Propagation",
            "Multi-Tenant Storage Partitioning & Row-Level Security",
            "Noisy-Neighbor Mitigation, Tiered Throttling & Cell Architectures",
            "Tenant-Aware Metering, Cost-Per-Tenant FinOps & Deployment Pipelines",
        ],
        "qa": [
            ("Why must tenant identity be derived from a cryptographically verified token rather than a client-supplied request parameter?",
             "Trusting a client-supplied tenant_id allows trivial horizontal privilege escalation (IDOR). Binding tenant_id inside a signed JWT/IAM session policy and enforcing it in middleware/RLS makes cross-tenant access structurally impossible."),
        ],
    },
    {
        "match": "building secure and reliable systems",
        "title": "Building Secure and Reliable Systems",
        "authors": "Heather Adkins, Betsy Beyer, Paul Blankinship, Piotr Lewandowski, Ana Oprea & Adam Stubblefield",
        "course": "SYS-601",
        "role": "Google SRE + Security Engineering synthesis for resilient production design",
        "problem": [
            "Security and reliability are frequently treated as opposing silos — security teams add brittle gates that hurt availability, while reliability teams bypass controls during outages, creating permanent backdoors.",
        ],
        "solution": [
            "**Design for Least Privilege & Zero Trust:** Authenticate every workload-to-workload RPC (mTLS/SPIFFE), eliminate ambient network trust, and minimize human access to production data via audited break-glass workflows.",
            "**Understandability & Invariant Simplicity:** Complex security policies fail open or cause self-inflicted outages; prefer simple, centrally enforced defaults and memory-safe/type-safe abstractions.",
            "**Resilience Under Adversarial Attack:** Engineer graceful degradation, multi-party authorization (MPA) for destructive actions, and rehearsed incident response (Crisis Management / ICS) for both outages and breaches.",
        ],
        "tradeoffs": [
            ("Zero-Trust Per-RPC Auth (mTLS/BeyondCorp)", "Eliminates lateral movement after perimeter compromise.", "Adds PKI/certificate rotation complexity and handshake latency if not pooled.", "Service mesh sidecars or kernel-level mTLS with short-lived certs."),
            ("Multi-Party Authorization (MPA)", "Prevents single-insider sabotage and fat-finger production wipes.", "Slows emergency mitigation during P0 outages if approver on-call isn't staffed.", "Pre-approved automated remediation runbooks + 24/7 shadow approver rotation."),
        ],
        "units": [
            "Intersection of Security & Reliability: CIA Triad vs. Availability",
            "Adversarial Threat Modeling & Attack-Tree Analysis",
            "Design for Least Privilege, Zero Trust & Understandability",
            "Resilient Implementation: Safe Libraries, Fuzzing & Memory Safety",
            "Testing, Continuous Verification & Chaos Security Drills",
            "Incident Response, Crisis Recovery & Blameless Postmortems",
        ],
        "qa": [
            ("Why can an overly complex access-control architecture degrade both security AND reliability simultaneously?",
             "Opaque rules cause engineers to misconfigure permissions during incidents—either locking out legitimate recovery services (outage) or granting wildcard `*` permissions to unblock work (security breach)."),
        ],
    },
    {
        "match": "cloud application architecture patterns",
        "title": "Cloud Application Architecture Patterns",
        "authors": "Kyle Brown, Bobby Woolf & Joseph Yoder",
        "course": "SYS-601",
        "role": "Cloud-native modernization, strangler-fig migration & distributed resilience patterns",
        "problem": [
            "Lift-and-shift migrations move monolithic bottlenecks onto cloud VMs without gaining elasticity, resilience, or cost efficiency — while big-bang rewrites stall for years and fail in cutover.",
        ],
        "solution": [
            "**Incremental Modernization:** Apply Strangler Fig, Anti-Corruption Layer (ACL), and Branch-by-Abstraction to peel bounded capabilities off legacy monoliths safely.",
            "**Cloud-Native Operational Patterns:** Twelve-Factor externalized config, health/readiness probes, Sidecar/Ambassador proxies, Circuit Breakers, Bulkheads, and Saga/Outbox patterns for distributed state.",
        ],
        "tradeoffs": [
            ("Strangler Fig Migration", "Delivers incremental business value with low rollback risk.", "Requires maintaining dual-write/sync bridges and routing layers during the transition window.", "Clean greenfield rebuild only when legacy domain is small and decoupled."),
            ("Event-Driven Choreography vs. Orchestration", "Loose coupling between producers and consumers.", "Harder to trace global workflow state and debug silent dead-letter drops.", "Explicit Saga Orchestrator (Temporal / Step Functions) for multi-step financial flows."),
        ],
        "units": [
            "Cloud-Native Foundations & Twelve-Factor Discipline",
            "Legacy Modernization: Strangler Fig & Anti-Corruption Layers",
            "Stateless Compute, Auto-Scaling & Ephemeral Infrastructure",
            "Resilience Patterns: Circuit Breaker, Bulkhead, Retry with Jitter",
            "Distributed State: Transactional Outbox, CQRS & Sagas",
            "Observability: Structured Logs, Distributed Tracing & SLOs",
        ],
        "qa": [
            ("What failure mode does the Transactional Outbox pattern solve?",
             "It solves the dual-write problem where a service commits to its local database and then crashes before publishing the corresponding event to Kafka/SQS—by writing both state and outbox event in one local ACID transaction and relaying asynchronously."),
        ],
    },
    {
        "match": "data contracts",
        "title": "Data Contracts: Developing Production-Grade Pipelines at Scale",
        "authors": "Chad Sanderson, Mark Freeman & Blythe Morrow",
        "course": "SYS-601",
        "role": "Producer-consumer schema governance & upstream data reliability",
        "problem": [
            "Upstream product engineers rename columns, change enum semantics, or alter nullability in OLTP databases without warning — silently breaking downstream ML features, executive dashboards, and financial reports.",
        ],
        "solution": [
            "**Explicit Producer-Consumer Contracts:** Define versioned schemas, semantic guarantees, SLAs (freshness, completeness), and ownership metadata as machine-enforced YAML/Protobuf/Avro artifacts in CI.",
            "**Shift-Left Validation:** Gate PRs and streaming ingestion with schema registries and compatibility checks (backward/forward/full) before bad data pollutes the lakehouse.",
        ],
        "tradeoffs": [
            ("Strict Upfront Data Contracts", "Stops silent pipeline breakages and aligns product & data ownership.", "Adds coordination friction for fast-moving product teams if applied to experimental tables.", "Tiered enforcement: strict contracts on Tier-1 revenue/ML entities, loose bronze ingestion for exploration."),
        ],
        "units": [
            "The Upstream/Downstream Chasm & Silent Data Breakage",
            "Anatomy of a Data Contract: Schema, Semantics, SLA & Ownership",
            "Schema Evolution Rules (Backward, Forward, Full Compatibility)",
            "CI/CD Enforcement, Schema Registries & Breaking-Change Alerts",
            "Organizational Adoption Without Bureaucratic Gridlock",
        ],
        "qa": [
            ("Why is syntactic schema validation alone insufficient for a production Data Contract?",
             "A column can remain a valid FLOAT while its semantic unit changes from cents to dollars or tax-inclusive to tax-exclusive; real contracts enforce semantic definitions, distribution bounds, and freshness SLAs alongside types."),
        ],
    },
    {
        "match": "data mesh",
        "title": "Data Mesh: Delivering Data-Driven Value at Scale",
        "authors": "Zhamak Dehghani",
        "course": "DBS-701 / SYS-601",
        "role": "Sociotechnical decentralized analytical data architecture",
        "problem": [
            "Centralized enterprise data warehouses and data lakes become organizational bottlenecks as domain count grows: a central data team lacks domain context, while domain teams treat analytical dumps as someone else's problem.",
        ],
        "solution": [
            "**Four Core Principles:** (1) Domain-oriented decentralized ownership, (2) Data as a Product (discoverable, addressable, trustworthy, self-describing), (3) Self-serve data infrastructure platform, and (4) Federated computational governance.",
        ],
        "tradeoffs": [
            ("Decentralized Data Mesh", "Scales organizational throughput across dozens of autonomous business domains.", "High platform-engineering overhead; fails catastrophically in small/mid-sized orgs lacking strong domain engineering maturity, resulting in fragmented data silos.", "Centralized Lakehouse (Iceberg/Snowflake/BigQuery) + dbt with domain-owned models for teams under ~200 engineers."),
        ],
        "units": [
            "Failure Modes of Monolithic Data Lakes & Warehouses",
            "Domain-Oriented Ownership & Bounded Data Contexts",
            "Data as a Product: SLOs, Lineage & Discoverability",
            "Self-Serve Data Platform Architecture",
            "Federated Computational Governance & Interoperability",
        ],
        "qa": [
            ("When is adopting a full Data Mesh an architectural anti-pattern?",
             "In small-to-medium organizations without dedicated platform engineers or mature domain teams—decentralizing without a self-serve platform and automated governance simply recreates ungoverned data silos."),
        ],
    },
    {
        "match": "dependency injection",
        "title": "Dependency Injection: Principles, Practices, and Patterns",
        "authors": "Mark Seemann & Steven van Deursen",
        "course": "SYS-601",
        "role": "Inversion of Control, Composition Root & testable modular architecture",
        "problem": [
            "Hard-coding `new ConcreteDependency()` or global singletons/Service Locators inside business logic tightly couples modules to databases, clocks, and networks — making deterministic unit testing impossible and refactoring perilous.",
        ],
        "solution": [
            "**Constructor Injection + Composition Root:** Declare volatile dependencies explicitly in constructors and wire the entire object graph once at the application entry point (Composition Root).",
            "**Pure DI vs. DI Containers:** Understand lifetimes (Transient, Scoped, Singleton) and prevent Captive Dependencies (a Singleton holding a Scoped DB connection).",
        ],
        "tradeoffs": [
            ("Pure DI (Manual Composition Root)", "Compile-time safety, zero reflection magic, trivial stack traces.", "Verbose wiring in massive apps with hundreds of graphs.", "Compile-time DI generators or lightweight containers scoped strictly to the Composition Root."),
            ("Service Locator Anti-Pattern", "Quick to drop into legacy code.", "Hides class dependencies behind a global lookup, causing runtime failures instead of compile-time errors.", "Explicit Constructor Injection."),
        ],
        "units": [
            "Volatile vs. Stable Dependencies & Loose Coupling",
            "Constructor, Method & Property Injection Patterns",
            "The Composition Root & Object Lifetime Management",
            "DI Anti-Patterns: Service Locator, Control Freak & Captive Dependencies",
            "Interception, Decorators & Cross-Cutting Concerns",
        ],
        "qa": [
            ("What is a Captive Dependency bug in Dependency Injection?",
             "It occurs when a longer-lived component (e.g., a Singleton) captures and holds a shorter-lived dependency (e.g., a per-request Scoped database session), causing stale state, thread-safety races, or disposed-object crashes."),
        ],
    },
    {
        "match": "designing data-intensive applications",
        "title": "Designing Data-Intensive Applications (DDIA)",
        "authors": "Martin Kleppmann",
        "course": "DBS-701 / SYS-601",
        "role": "The canonical bible of storage engines, replication, consensus & stream processing",
        "problem": [
            "Distributed data systems fail in partial, non-deterministic ways: network partitions, unbounded GC pauses, clock skew, split-brain leaders, and subtle isolation anomalies (write skew, phantom reads, lost updates).",
        ],
        "solution": [
            "**Storage Engine Physics:** Compare LSM-Trees + SSTables (write-optimized, sequential I/O, compaction trade-offs) against B-Trees (read-optimized, in-place page updates, WAL).",
            "**Replication & Partitioning:** Master leader-based, multi-leader, and leaderless (Dynamo/quorum) replication, plus key-range vs. hash partitioning and rebalancing.",
            "**Transactions & Consensus:** Distinguish Read Committed, Snapshot Isolation (MVCC), and Serializability (2PL, SSI); ground distributed agreement in Linearizability, Total Order Broadcast, and Raft/Paxos.",
            "**Derived Data & Event Logs:** Unify batch and stream processing via immutable append-only logs and deterministic state machines.",
        ],
        "tradeoffs": [
            ("LSM-Trees vs. B-Trees", "LSM excels at write-heavy workloads and compression; B-Trees offer predictable read latency and native single-location row locks.", "LSM suffers write/read amplification and compaction tail-latency spikes; B-Trees suffer random write I/O and page fragmentation.", "Hybrid engines or workload-matched choice (RocksDB/LSM vs. PostgreSQL/InnoDB B-Tree)."),
            ("Snapshot Isolation (MVCC) vs. Strict Serializability", "Readers never block writers; high OLTP concurrency.", "Vulnerable to Write Skew anomalies across disjoint rows.", "Serializable Snapshot Isolation (SSI) or explicit SELECT FOR UPDATE."),
            ("Leaderless Quorums (W+R>N)", "High write availability across multi-DC partitions.", "Sloppy quorums, concurrent conflict resolution, and read-repair/anti-entropy complexity.", "Raft/Paxos-backed consensus groups (Spanner, CockroachDB, TiKV)."),
        ],
        "units": [
            "Reliability, Scalability & Maintainability Foundations",
            "Storage Engines: B-Trees, LSM-Trees, SSTables & Columnar Compression",
            "Encoding & Schema Evolution (Protobuf, Avro, Thrift)",
            "Replication: Single-Leader, Multi-Leader & Leaderless Quorums",
            "Partitioning, Secondary Indexes & Request Routing",
            "Transactions & Isolation Levels (MVCC, 2PL, SSI, Write Skew)",
            "Distributed Failure Modes: Unreliable Networks, Clocks & Fencing Tokens",
            "Linearizability, Total Order Broadcast & Consensus (Raft/Paxos)",
            "Batch & Stream Processing, Event Sourcing & Derived Data",
        ],
        "qa": [
            ("Why does Snapshot Isolation (MVCC) still allow Write Skew, and how do you prevent it?",
             "Under Snapshot Isolation, two concurrent transactions read an overlapping snapshot, check a shared invariant, and update *disjoint* rows—so write-write conflict detection never triggers. Prevent it with Serializable Snapshot Isolation (SSI), explicit row locking (SELECT FOR UPDATE), or materializing conflicts onto a single lock row."),
            ("Why are physical wall-clock timestamps (LWW) dangerous for ordering distributed writes?",
             "NTP clocks drift and jump backward/forward, so a later write on a lagging node can receive a lower timestamp and be silently dropped by Last-Write-Wins. Use logical clocks (Lamport/Vector/HLC) or bounded-uncertainty clocks (TrueTime)."),
        ],
    },
    {
        "match": "designing distributed systems",
        "title": "Designing Distributed Systems (2nd Ed.)",
        "authors": "Brendan Burns",
        "course": "SYS-601",
        "role": "Container-native distributed system patterns (Single-Node, Serving & Batch)",
        "problem": [
            "Building distributed systems from ad-hoc scripts leads to duplicated networking, retry, sharding, and coordination code across every microservice.",
        ],
        "solution": [
            "**Single-Node Patterns:** Sidecar (logging/mTLS), Ambassador (local proxy to sharded backends), and Adapter (normalizing legacy metrics/interfaces).",
            "**Serving Patterns:** Replicated load-balanced stateless services, Sharded stateful caches/services, Scatter-Gather fan-out, and Ownership Election (leases/locks).",
            "**Batch & Event-Driven Patterns:** Work queues, Event-driven pipelines, and Coordinated Batch (Join/Barrier/MapReduce).",
        ],
        "tradeoffs": [
            ("Sidecar / Ambassador Containers", "Language-agnostic operational reuse (Envoy, telemetry, TLS) without modifying app code.", "Extra memory/CPU overhead per pod, localhost hop latency, and lifecycle shutdown ordering bugs.", "In-process libraries for ultra-low-latency quant/systems paths."),
            ("Scatter-Gather Fan-Out", "Parallelizes search/aggregation across shards for low mean latency.", "Amplifies tail latency (p99 is dictated by the slowest shard).", "Hedged requests, partial-result deadlines, and shard-pruning routing."),
        ],
        "units": [
            "Single-Node Patterns: Sidecar, Ambassador & Adapter",
            "Replicated Stateless Serving & Readiness/Liveness Probes",
            "Sharded Services & Consistent Hashing / Ambassador Routing",
            "Scatter-Gather & Tail-Latency Mitigation",
            "Leader Election, Leases & Distributed Locks",
            "Work Queues, Event-Driven Workflows & Coordinated Batch",
        ],
        "qa": [
            ("What distinguishes an Ambassador container from an Adapter container?",
             "An Ambassador proxies *outbound* communication from the app to external distributed services (e.g., sharded DB routing), whereas an Adapter transforms the app's *output/interface* into a standardized external format (e.g., Prometheus metrics)."),
        ],
    },
    {
        "match": "effective typescript",
        "title": "Effective TypeScript: 83 Specific Ways to Improve Your TypeScript (2nd Ed.)",
        "authors": "Dan Vanderkam",
        "course": "SYS-601",
        "role": "Type-level engineering, structural typing & soundness discipline",
        "problem": [
            "Teams treat TypeScript as 'JavaScript with `any` annotations', losing compile-time invariants while fighting confusing structural-type errors, bloated union types, and slow IDE type-checking.",
        ],
        "solution": [
            "**Types as Sets of Values:** Reason about `never`, `unknown`, unions, intersections, and assignability via set theory.",
            "**Make Invalid States Unrepresentable:** Replace bags of optional fields with discriminated unions, narrow types cleanly, prefer `unknown` over `any`, and validate external I/O boundaries at runtime (Zod/Valibot).",
        ],
        "tradeoffs": [
            ("Strict Type-Level Modeling (Discriminated Unions + Branded Types)", "Catches state-machine and unit-mismatch bugs at compile time.", "Overly clever recursive conditional types destroy compiler performance and readability.", "Keep domain types crisp and explicit; validate untrusted JSON at boundaries."),
        ],
        "units": [
            "TypeScript's Type System as Sets & Structural Typing",
            "Type Inference, Widening & Narrowing Discipline",
            "Making Invalid States Unrepresentable (Discriminated Unions)",
            "Taming `any` with `unknown`, Type Guards & Boundary Validation",
            "Generics, Mapped Types & Compiler Performance Hygiene",
        ],
        "qa": [
            ("Why is `unknown` strictly safer than `any` at API/JSON boundaries?",
             "`any` disables type-checking in both directions and silently propagates unchecked values; `unknown` accepts any value but forces explicit narrowing or runtime schema validation before any property access."),
        ],
    },
    {
        "match": "elasticsearch in action",
        "title": "Elasticsearch in Action",
        "authors": "Radu Gheorghe, Matthew Lee Hinman & Roy Russo",
        "course": "DBS-701 / SYS-601",
        "role": "Inverted-index search engine internals, Lucene segments & relevance tuning",
        "problem": [
            "Relational `LIKE '%term%'` queries trigger full-table scans and cannot handle tokenization, stemming, fuzzy typos, BM25 relevance scoring, or multi-faceted aggregations at scale.",
        ],
        "solution": [
            "**Inverted Index & Lucene Segments:** Immutable segments written via in-memory buffer + refresh (near-real-time search) and translog for durability, merged asynchronously in the background.",
            "**Distributed Sharding & Relevance:** Primary/replica shards, routing keys, custom analyzers, BM25 scoring, and filter-context caching vs. query-context scoring.",
        ],
        "tradeoffs": [
            ("Elasticsearch as Search/Analytics Index", "Millisecond full-text search, facets, and log analytics at petabyte scale.", "Poor as a primary system-of-record (no multi-doc ACID transactions, JVM GC pressure, shard-oversharding traps).", "Keep PostgreSQL/primary DB as source-of-record; sync via CDC/Outbox into ES/OpenSearch."),
        ],
        "units": [
            "Inverted Indexes, Analysis Pipelines & Tokenization",
            "Lucene Segments, Refresh Intervals & Translog Durability",
            "Query DSL: Scoring (BM25) vs. Cached Filter Context",
            "Aggregations, Faceting & Nested/Parent-Child Relations",
            "Cluster Sizing, Shard Strategy & Hot-Warm-Cold Tiers",
        ],
        "qa": [
            ("Why is Elasticsearch a poor choice as a primary system-of-record database?",
             "It is near-real-time (documents aren't searchable until segment refresh), lacks multi-document ACID transactions, and risks split-brain or data loss under aggressive indexing unless backed by a durable primary store + CDC."),
        ],
    },
    {
        "match": "elements of programming interviews",
        "title": "Elements of Programming Interviews in Python (EPI)",
        "authors": "Adnan Aziz, Tsung-Hsien Lee & Amit Prakash",
        "course": "ALG-601",
        "role": "Interview-calibrated algorithmic rigor, invariants & complexity proof drills",
        "problem": [
            "Knowing textbook algorithms passively fails under 45-minute live coding pressure where off-by-one boundary invariants, memory constraints, and unseen edge cases eliminate 95% of candidates.",
        ],
        "solution": [
            "**Invariant-First Problem Solving:** State loop invariants, base cases, and exact time/space complexity before coding; master bit manipulation, arrays/Dutch National Flag, linked-list pointer surgery, heaps, BSTs, DP state compression, and graph traversals.",
        ],
        "tradeoffs": [
            ("Curated High-Density Problem Bank (EPI)", "Deeply teaches reusable proof patterns and Pythonic space optimizations.", "Less breadth on modern competitive-programming topics (segment trees, flows, heavy-light decomposition).", "Pair with `ALG-801` ITMO/Codeforces stress-testing & CP-Algorithms."),
        ],
        "units": [
            "Primitive Types, Bit Manipulation & Array Invariants",
            "Strings, Linked Lists, Stacks & Queues",
            "Binary Trees, Heaps & Binary Search Trees",
            "Searching, Hash Tables & Sorting Trade-Offs",
            "Recursion, Backtracking, Dynamic Programming & Greedy",
            "Graphs, Concurrency & Algorithmic Design Patterns",
        ],
        "qa": [
            ("How does the Dutch National Flag partitioning invariant achieve O(N) time and O(1) extra space?",
             "It maintains four contiguous regions—less-than, equal-to, unclassified, and greater-than—using three pointers (`smaller`, `equal`, `larger`), shrinking the unclassified region by 1 on every iteration."),
        ],
    },
    {
        "match": "fluent python",
        "title": "Fluent Python (2nd Ed.)",
        "authors": "Luciano Ramalho",
        "course": "SYS-601",
        "role": "Idiomatic Python data model, protocols, metaprogramming & concurrency internals",
        "problem": [
            "Writing Java/C++-style Python ignores the Python Data Model, leading to verbose classes, memory-bloated objects, subtle mutable-default bugs, and GIL-bound concurrency bottlenecks.",
        ],
        "solution": [
            "**Python Data Model & Protocols:** Leverage dunder methods, structural subtyping (`typing.Protocol`), generators/iterators for lazy streaming, descriptors, and `__slots__` for memory efficiency.",
            "**Concurrency Model Selection:** Match workload to `asyncio` (high-concurrency I/O), `ThreadPoolExecutor` (blocking C/I/O), or `ProcessPoolExecutor` / C/Rust extensions (CPU-bound bypass of the GIL).",
        ],
        "tradeoffs": [
            ("Dynamic Metaprogramming & Descriptors", "Enables ultra-clean libraries/ORMs (Pydantic, SQLAlchemy).", "Hurts static analysis, IDE navigation, and onboarding readability when overused in app code.", "Prefer `@dataclass(slots=True, frozen=True)` and explicit composition in application layers."),
        ],
        "units": [
            "The Python Data Model, Sequences, Dicts & Hashing Internals",
            "Functions as First-Class Objects, Closures & Decorators",
            "Object References, Mutability, `__slots__` & Memory Layout",
            "Interfaces, Protocols, ABCs & Type-Hint Precision",
            "Iterators, Generators & Lazy Data Pipelines",
            "Concurrency: `asyncio`, Threads, Multiprocessing & GIL Mechanics",
        ],
        "qa": [
            ("When does Python `asyncio` underperform or stall compared to threads or processes?",
             "Any blocking CPU-bound computation or synchronous I/O call inside an `async def` coroutine blocks the entire single-threaded event loop, stalling all concurrent tasks; CPU work must be offloaded to processes or native extensions."),
        ],
    },
    {
        "match": "functional programming in php",
        "title": "Functional Programming in PHP",
        "authors": "Michael Bruno",
        "course": "SYS-601",
        "role": "Pure functions, immutability & algebraic composition in PHP",
        "problem": [
            "Mutable shared state, hidden side effects, and null-returning chains in legacy PHP applications cause non-deterministic bugs and tangled test suites.",
        ],
        "solution": [
            "**Pure Composition:** Separate deterministic domain transformations from I/O edges using immutable value objects (`readonly`), higher-order pipelines (`map`/`filter`/`reduce`), and explicit Option/Result-style error handling.",
        ],
        "tradeoffs": [
            ("Functional Composition in PHP", "Dramatically improves predictability and unit-testability.", "PHP lacks native tail-call optimization and concise algebraic data types, so deep functional abstractions can incur call-stack overhead and alienate idiomatic PHP teams.", "Pragmatic hybrid: immutable DTOs + pure domain services + standard PHP 8.x syntax."),
        ],
        "units": [
            "Pure Functions, Referential Transparency & Immutability",
            "Higher-Order Functions, Closures & Collection Pipelines",
            "Currying, Partial Application & Function Composition",
            "Safe Error Handling Without Null-Pointer Cascades",
            "Isolating Side Effects at Architectural Boundaries",
        ],
        "qa": [
            ("Why must deep recursion be avoided when applying functional patterns in PHP?",
             "PHP's Zend Engine does not guarantee Tail-Call Optimization (TCO), so recursive list processing overflows the call stack on large inputs; use iterative generators or collection pipelines instead."),
        ],
    },
    {
        "match": "fundamentals of data engineering",
        "title": "Fundamentals of Data Engineering",
        "authors": "Joe Reis & Matt Housley",
        "course": "DBS-701 / SYS-601",
        "role": "End-to-end data engineering lifecycle & undercurrent architecture",
        "problem": [
            "Data teams drown in tool hype (chasing the newest orchestrator or lakehouse engine) while neglecting lifecycle undercurrents: security, data quality, FinOps, schema governance, and serving SLAs.",
        ],
        "solution": [
            "**Data Engineering Lifecycle:** Reason systematically across Generation → Storage → Ingestion → Transformation → Serving, anchored by Security, Data Management, DataOps, Architecture, Orchestration, and Software Engineering.",
        ],
        "tradeoffs": [
            ("ELT (Lakehouse) vs. Classic ETL", "ELT preserves raw bronze history and leverages elastic cloud warehouse compute.", "Unchecked ELT creates runaway warehouse compute bills and tangled SQL 'spaghetti DAGs'.", "Modular dbt layers + cost-monitored incremental models + Iceberg/Parquet partitioning."),
        ],
        "units": [
            "The Data Engineering Lifecycle & Undercurrents",
            "Source Systems, CDC & Batch vs. Streaming Ingestion",
            "Storage Abstractions: Object Stores, Lakehouses & Table Formats",
            "Transformation Modeling (Kimball, OBT, Data Vault) & Orchestration",
            "Serving Analytics, ML Feature Stores & Reverse ETL",
        ],
        "qa": [
            ("What is the core architectural advantage of log-based Change Data Capture (CDC) over periodic `SELECT * WHERE updated_at > ?` polling?",
             "Log-based CDC (e.g., Debezium reading WAL/binlog) captures hard deletes and intermediate updates with minimal OLTP query load, whereas timestamp polling misses deletes and stresses production indexes."),
        ],
    },
    {
        "match": "high performance browser networking",
        "title": "High Performance Browser Networking (HPBN)",
        "authors": "Ilya Grigorik",
        "course": "SYS-601",
        "role": "TCP, TLS, HTTP/2, HTTP/3 (QUIC) & physical-layer latency engineering",
        "problem": [
            "Application engineers blame database queries while ignoring that TCP 3-way handshakes, TLS negotiation, slow-start congestion windows, and head-of-line blocking add hundreds of milliseconds to every user interaction.",
        ],
        "solution": [
            "**Latency Is Physics, Bandwidth Is Money:** Minimize round-trips via TCP Fast Open, TLS 1.3 (1-RTT/0-RTT), connection reuse, CDN edge termination, and HTTP/3 (QUIC over UDP) to eliminate TCP head-of-line blocking on lossy mobile links.",
        ],
        "tradeoffs": [
            ("HTTP/2 vs. HTTP/3 (QUIC)", "HTTP/2 multiplexes over a single TCP stream; HTTP/3 moves multiplexing to UDP so a single dropped packet doesn't stall unrelated streams.", "UDP is occasionally throttled/blocked by legacy corporate firewalls and incurs slightly higher CPU overhead than kernel-offloaded TCP.", "Serve HTTP/3 with automatic Alt-Svc fallback to HTTP/2."),
        ],
        "units": [
            "Latency vs. Bandwidth Physics & Speed-of-Light Bounds",
            "TCP Internals: 3-Way Handshake, Slow Start & Congestion Control",
            "TLS 1.3 Handshake, Session Resumption & OCSP Stapling",
            "Wireless & Mobile Radio State Machines",
            "HTTP/1.1 → HTTP/2 → HTTP/3 (QUIC) Evolution",
            "WebSockets, Server-Sent Events (SSE) & WebRTC Trade-Offs",
        ],
        "qa": [
            ("Why does HTTP/2 still suffer from Head-of-Line (HoL) blocking even though it multiplexes streams?",
             "HTTP/2 runs over a single TCP connection; if one TCP packet is lost, the OS kernel stalls delivery of all subsequent packets across *all* multiplexed streams until retransmission succeeds. QUIC/HTTP/3 fixes this with independent per-stream delivery over UDP."),
        ],
    },
    {
        "match": "high performance mysql",
        "title": "High Performance MySQL",
        "authors": "Baron Schwartz, Peter Zaitsev & Vadim Tkachenko (Silvia Botros / Jeremy Tinley)",
        "course": "DBS-701 / SYS-601",
        "role": "InnoDB internals, indexing physics, query execution & replication scaling",
        "problem": [
            "Applications scale smoothly to 100k rows and then collapse at 50M rows due to unindexed sort/join plans, wide primary keys bloating secondary indexes, replication lag, and unmonitored buffer-pool thrashing.",
        ],
        "solution": [
            "**InnoDB Clustered Index Physics:** Keep primary keys narrow and monotonic (avoid random UUIDv4 PKs that fragment B+Tree pages), design covering composite indexes matching leftmost-prefix + range rules, and diagnose execution plans via `EXPLAIN ANALYZE`.",
            "**Operational Scaling:** Tune `innodb_buffer_pool_size`, redo log sizing, semi-sync replication, and online schema migration (`gh-ost` / `pt-online-schema-change`).",
        ],
        "tradeoffs": [
            ("Clustered B+Tree Index (InnoDB)", "Single lookup fetches the entire row; range scans on PK are contiguous.", "Every secondary index stores the PK value (so wide PKs bloat all indexes) and requires a double lookup unless covered.", "Narrow 64-bit monotonic PK (or UUIDv7) + covering secondary indexes."),
        ],
        "units": [
            "MySQL Architecture & InnoDB Storage Engine Internals",
            "Schema Design, Data Types & Normalization vs. Denormalization",
            "B+Tree Indexing, Leftmost Prefix & Covering Indexes",
            "Query Optimizer Diagnostics (`EXPLAIN`) & Slow-Query Triage",
            "Replication Topologies, Failover & High Availability",
            "Backup, Point-in-Time Recovery & Zero-Downtime Migrations",
        ],
        "qa": [
            ("Why does using a random UUIDv4 as an InnoDB Primary Key severely degrade write throughput at scale?",
             "InnoDB stores table rows in a clustered B+Tree ordered by PK. Random UUIDv4 inserts hit arbitrary leaf pages, causing frequent page splits, ~50% page fill fragmentation, and random disk I/O when the index exceeds the buffer pool. Use monotonic IDs or UUIDv7 instead."),
        ],
    },
    {
        "match": "large scale apps with svelte",
        "title": "Large Scale Apps with Svelte and TypeScript",
        "authors": "Damiano Fusco",
        "course": "SYS-601",
        "role": "Compiled reactive frontend architecture, state boundaries & modular scaling",
        "problem": [
            "Frontend codebases rot as team size grows: global mutable stores become untraceable, API contracts drift from UI components, and virtual-DOM re-render overhead bloats bundles.",
        ],
        "solution": [
            "**Compiler-Driven Reactivity + Clean Boundaries:** Pair Svelte's compile-time reactivity with strict TypeScript API clients, feature-sliced state stores, i18n discipline, and deterministic unit/component testing.",
        ],
        "tradeoffs": [
            ("Svelte vs. React Ecosystem", "Smaller runtime bundle, less boilerplate, fine-grained compiled reactivity.", "Smaller third-party component ecosystem and hiring pool than React.", "Choose React for large enterprise hiring pools; Svelte/SvelteKit for lean, high-performance web apps."),
        ],
        "units": [
            "Feature-Sliced Project Architecture & TypeScript Discipline",
            "Reactive Store Design & State Boundary Isolation",
            "Typed API Clients, Mocking & Error-State Modeling",
            "Reusable Component Systems, Accessibility & Internationalization",
            "Automated Testing & Production Bundle Optimization",
        ],
        "qa": [
            ("What architectural risk arises when UI components directly invoke `fetch()` against backend URLs?",
             "It scatters URL formatting, auth headers, retry logic, and response parsing across presentation code; isolating a typed API client layer enables contract validation, centralized error handling, and deterministic mocking."),
        ],
    },
    {
        "match": "learn react with typescript",
        "title": "Learn React with TypeScript (3rd Ed.)",
        "authors": "Carl Rippon",
        "course": "SYS-601",
        "role": "Component architecture, hooks lifecycle, server-state management & typed UI",
        "problem": [
            "Ad-hoc `useEffect` data fetching and prop-drilled state create race conditions, stale closures, infinite re-render loops, and fragile refactors.",
        ],
        "solution": [
            "**Unidirectional Data Flow + Server-State Separation:** Separate local UI state from cached server state (TanStack Query / RSC), enforce strict prop/event contracts in TypeScript, and test user-visible behavior via Testing Library.",
        ],
        "tradeoffs": [
            ("Client-Side SPA vs. Server-Driven React (RSC/SSR)", "SPAs offer rich offline/interactive transitions.", "Heavy initial JS bundles and waterfall fetches if unmanaged.", "Hybrid SSR/streaming + dedicated server-state caching."),
        ],
        "units": [
            "Typed Components, Props & Generic UI Abstractions",
            "Hooks Discipline, Stale Closures & Rendering Lifecycle",
            "Server-State Caching vs. Client-State Management",
            "Routing, Forms & Accessible Validation Patterns",
            "Behavioral Component Testing & Performance Profiling",
        ],
        "qa": [
            ("Why is fetching API data directly inside a raw `useEffect` prone to race conditions?",
             "If a parameter changes rapidly, an older slower request can resolve *after* a newer faster request and overwrite state unless canceled with `AbortController` or managed by a deduplicating query cache."),
        ],
    },
    {
        "match": "lecture notes on collaborative software",
        "title": "Lecture Notes on Collaborative Software Projects",
        "authors": "Academic Software Engineering Monograph",
        "course": "SYS-601",
        "role": "Team engineering workflows, version-control hygiene & delivery rituals",
        "problem": [
            "Technically strong solo programmers frequently fail in multi-engineer codebases due to merge conflicts, unreviewed mega-PRs, ambiguous specs, and broken release cadence.",
        ],
        "solution": [
            "**Small-Batch Collaborative Engineering:** Enforce trunk-based/short-lived branches, atomic PRs, clear Definition-of-Done criteria, structured design reviews, and continuous integration gates.",
        ],
        "tradeoffs": [
            ("Trunk-Based Development vs. Long-Lived Feature Branches", "Eliminates merge hell and accelerates feedback.", "Requires feature flags and strong automated test coverage to keep `main` deployable.", "Short-lived PR branches (<2 days) + feature flags."),
        ],
        "units": [
            "Requirements Clarification & Scope Decomposition",
            "Branching Strategies, Code Review & Merge Discipline",
            "Issue Tracking, Estimation & Risk Visibility",
            "Continuous Integration, Release Management & Retrospectives",
        ],
        "qa": [
            ("Why do 2,000-line pull requests systematically lower codebase quality?",
             "Reviewer attention saturates past ~200–400 lines, shifting reviews from architectural defect detection to rubber-stamping ('LGTM') while increasing merge-conflict risk."),
        ],
    },
    {
        "match": "modern testing with php",
        "title": "Modern Testing with PHP",
        "authors": "Mauro Chojrin",
        "course": "SYS-601",
        "role": "Automated PHPUnit/Pest testing strategy, test doubles & refactoring safety nets",
        "problem": [
            "Untested legacy PHP services turn every production deploy into a manual regression gamble, while over-mocked test suites break on every internal refactor.",
        ],
        "solution": [
            "**Behavior-Driven Verification:** Combine fast unit tests for pure domain logic with targeted integration tests against real databases/HTTP boundaries, using stubs/fakes judiciously.",
        ],
        "tradeoffs": [
            ("High-Coverage Integration Tests vs. Pure Unit Tests", "Integration tests catch SQL/serialization bugs mocks miss.", "Slower execution and flakier setup if shared state isn't isolated per transaction.", "Test Pyramid / Honeycomb: pure domain unit tests + containerized DB integration tests."),
        ],
        "units": [
            "Testing Fundamentals & Deterministic Assertions",
            "Test Doubles: Dummies, Stubs, Spies, Mocks & Fakes",
            "Testing Database, HTTP & External Service Boundaries",
            "Test-Driven Refactoring of Legacy Code",
            "CI Pipelines, Static Analysis & Coverage Discipline",
        ],
        "qa": [
            ("What is the practical difference between a Stub and a Mock in unit testing?",
             "A Stub supplies canned indirect inputs to the system under test (state verification), whereas a Mock asserts that specific outbound interactions/calls occurred (behavior verification—which can over-couple tests to implementation details)."),
        ],
    },
    {
        "match": "mysql concurrency",
        "title": "MySQL Concurrency: Locking and Transactions",
        "authors": "Jesper Wisborg Krogh",
        "course": "DBS-701 / SYS-601",
        "role": "Deep InnoDB locking, gap locks, next-key locks, MVCC & deadlock forensics",
        "problem": [
            "Under real concurrent traffic, InnoDB's default `REPEATABLE READ` isolation introduces gap locks and next-key locks that cause unexpected deadlocks, lock-wait timeouts, and throughput cliffs.",
        ],
        "solution": [
            "**Lock-Granularity Mastery:** Understand Shared/Exclusive row locks, Intention locks, Gap locks, Next-Key locks, Insert Intention locks, and how InnoDB MVCC read views serve non-locking consistent reads.",
            "**Deadlock Forensics:** Diagnose lock graphs via `performance_schema.data_locks` and `SHOW ENGINE INNODB STATUS`, keep transactions short, access rows in deterministic order, and evaluate `READ COMMITTED` when gap-lock contention dominates.",
        ],
        "tradeoffs": [
            ("REPEATABLE READ (InnoDB Default) vs. READ COMMITTED", "REPEATABLE READ prevents phantom reads via next-key locks and provides a consistent transaction-wide snapshot.", "Gap/next-key locks dramatically increase deadlock rates on hot range inserts/updates.", "Use READ COMMITTED (disables gap locks for most operations) + row-based binlog when high write concurrency is required and phantom prevention isn't needed."),
        ],
        "units": [
            "ACID Transactions, Undo Logs & MVCC Read Views",
            "InnoDB Lock Taxonomy: Record, Gap, Next-Key & Intention Locks",
            "Isolation Levels & Locking Behavior Comparison",
            "Deadlock Detection, Wait-For Graphs & Forensics",
            "High-Concurrency Queue & Counter Anti-Patterns",
        ],
        "qa": [
            ("Why does InnoDB use Next-Key Locks (Record + Gap Locks) under REPEATABLE READ?",
             "To prevent phantom rows—locking both the existing index record and the gap before it so another transaction cannot insert a new row into a scanned range before the first transaction commits."),
        ],
    },
    {
        "match": "php 8 objects, patterns, and practice volume 1",
        "title": "PHP 8 Objects, Patterns, and Practice — Vol. 1 (OO & Design Patterns)",
        "authors": "Matt Zandstra",
        "course": "SYS-601",
        "role": "Modern PHP 8 object-oriented architecture & GoF enterprise design patterns",
        "problem": [
            "Procedural PHP scripts and bloated 'active record' controllers tangle business rules with persistence and rendering, making domain evolution expensive.",
        ],
        "solution": [
            "**Modern PHP 8 OO + Patterns:** Apply typed properties, union/intersection types, enums, attributes, and classic patterns (Strategy, Composite, Decorator, Factory, Data Mapper, Unit of Work) strictly where variation demands them.",
        ],
        "tradeoffs": [
            ("Enterprise Design Patterns (Data Mapper / Strategy)", "Decouples domain model from database schema and enables polymorphic extension.", "Premature pattern application creates indirection layers ('FactoryFactory') for simple CRUD.", "Start with clean typed services; introduce patterns only when a concrete axis of variation emerges."),
        ],
        "units": [
            "PHP 8 Type System, Enums, Attributes & Readonly Value Objects",
            "Object Design Principles: Composition over Inheritance & Encapsulation",
            "Creational Patterns: Factory Method, Abstract Factory & DI",
            "Structural & Behavioral Patterns: Composite, Decorator, Strategy, Observer",
            "Enterprise Patterns: Front Controller, Registry & Data Mapper",
        ],
        "qa": [
            ("When should you prefer the Decorator pattern over subclassing?",
             "When you need to combine multiple orthogonal behaviors dynamically at runtime (e.g., logging + caching + retry around a repository) without causing a combinatorial explosion of subclasses."),
        ],
    },
    {
        "match": "php 8 objects, patterns, and practice volume 2",
        "title": "PHP 8 Objects, Patterns, and Practice — Vol. 2 (Tooling, Testing & CI)",
        "authors": "Matt Zandstra",
        "course": "SYS-601",
        "role": "Professional PHP engineering lifecycle: Composer, standards, testing & automation",
        "problem": [
            "Code quality erodes rapidly without automated dependency management, static analysis, repeatable builds, and continuous verification.",
        ],
        "solution": [
            "**Automated Delivery Discipline:** Standardize PSR autoloading/style, Composer lockfile hygiene, PHPUnit regression suites, static analysis (PHPStan/Psalm), and reproducible CI/CD pipelines.",
        ],
        "tradeoffs": [
            ("Strict Static Analysis (PHPStan Level 8/9) in CI", "Eliminates entire classes of runtime null/type errors before deploy.", "High initial onboarding cost on legacy untyped codebases.", "Adopt incrementally via baseline files (`phpstan-baseline.neon`) while enforcing strict mode on new code."),
        ],
        "units": [
            "Composer Dependency Resolution & PSR Standards",
            "Automated Testing with PHPUnit & Coverage Discipline",
            "Static Analysis, Coding Standards & Automated Refactoring",
            "Continuous Integration & Zero-Downtime Deployment Pipelines",
        ],
        "qa": [
            ("Why should `composer.lock` always be committed for applications but omitted for reusable libraries?",
             "Applications need bit-for-bit reproducible dependency versions across dev/CI/prod, whereas libraries must test against the range of compatible versions declared in `composer.json`."),
        ],
    },
    {
        "match": "php 8 objects, patterns, and practice mastering",
        "title": "PHP 8 Objects, Patterns, and Practice (Complete Edition)",
        "authors": "Matt Zandstra",
        "course": "SYS-601",
        "role": "Comprehensive PHP 8 OO architecture, patterns & engineering tooling reference",
        "problem": [
            "Bridging the gap between ad-hoc PHP scripting and maintainable, strongly typed enterprise systems requires mastering both object design and automated delivery tooling.",
        ],
        "solution": [
            "**End-to-End PHP 8 Craft:** Synthesize strict PHP 8 typing, pragmatic GoF/enterprise patterns (Data Mapper, Strategy, Decorator), and automated CI/testing/static-analysis workflows.",
        ],
        "tradeoffs": [
            ("Full-Stack OO Architecture vs. Lean Framework Conventions", "Maximizes framework independence and domain clarity.", "Can duplicate abstractions already solved idiomatically by Symfony/Laravel.", "Keep domain logic framework-agnostic while leveraging framework infrastructure at the edges."),
        ],
        "units": [
            "Modern PHP 8 Object Model & Strict Typing",
            "OO Design Principles & Pattern Selection",
            "Enterprise Architecture & Persistence Patterns",
            "Composer, Static Analysis, PHPUnit & CI Automation",
        ],
        "qa": [
            ("How does the Data Mapper pattern differ from Active Record?",
             "Active Record couples persistence methods (`save()`, `find()`) directly onto domain models (1:1 with tables), whereas Data Mapper keeps domain objects persistence-ignorant and delegates SQL mapping to a separate layer."),
        ],
    },
    {
        "match": "php notes for professionals",
        "title": "PHP Notes for Professionals",
        "authors": "Community Technical Compendium",
        "course": "SYS-601",
        "role": "Rapid syntax, standard-library & runtime edge-case desk reference",
        "problem": [
            "PHP's historical standard library contains notorious type-juggling, encoding, error-handling, and security footguns (`==` vs `===`, `unserialize()`, SQL/XSS injection).",
        ],
        "solution": [
            "**Defensive Standard-Library Mastery:** Enforce strict comparisons (`===`), `declare(strict_types=1)`, PDO prepared statements, UTF-8 `mb_*` string handling, and CSPRNG (`random_bytes`) cryptography.",
        ],
        "tradeoffs": [
            ("Cookbook / Quick-Reference Compendium", "Fast lookup for idioms and edge-case behaviors.", "Mixes older PHP 5/7 habits with modern PHP 8 practices; lacks cohesive architectural narrative.", "Cross-check against PHP 8.x official docs and PHPStan rules."),
        ],
        "units": [
            "Strict Types, Type Juggling Traps & Error Handling",
            "Arrays, Iterators, Generators & SPL Data Structures",
            "PDO Prepared Statements, Streams & HTTP/cURL",
            "Security Hygiene: Password Hashing, CSRF, XSS & Serialization Safety",
        ],
        "qa": [
            ("Why is PHP's loose equality (`==`) a security vulnerability in authentication or token checks?",
             "Loose comparison performs implicit type juggling (e.g., magic hashes starting with `0e` treated as scientific-notation zero); always use `hash_equals()` for secrets and `===` for general comparisons."),
        ],
    },
    {
        "match": "php programming in the ai era",
        "title": "PHP Programming in the AI Era",
        "authors": "Doug Bierer & Rainier Sarabia",
        "course": "SYS-601",
        "role": "AI-assisted PHP workflows, LLM API integration & verification discipline",
        "problem": [
            "Integrating LLMs into web backends introduces non-deterministic latency, prompt-injection attacks, token-budget blowups, and subtle hallucinated code defects when AI output is accepted unverified.",
        ],
        "solution": [
            "**Structured AI Integration:** Treat LLM calls as untrusted, high-latency external I/O — isolate behind async queues/streaming, enforce strict JSON schema validation, cap token budgets, and verify AI-assisted code with static analysis + automated tests.",
        ],
        "tradeoffs": [
            ("Synchronous LLM Calls in PHP-FPM vs. Async Queue Workers", "Synchronous calls are simple to prototype.", "Tie up PHP-FPM worker pools for 5–30 seconds per request, causing cascading 504 timeouts under modest traffic.", "Offload LLM inference to background workers + SSE/WebSocket streaming."),
        ],
        "units": [
            "PHP 8 Modern Architecture for AI-Backed Services",
            "LLM API Integration, Structured Outputs & Streaming",
            "Prompt Injection Defense, Rate Limiting & Cost Controls",
            "Verification Discipline: Testing & Auditing AI-Generated Code",
        ],
        "qa": [
            ("Why can calling an LLM synchronously inside PHP-FPM rapidly take down an entire web application?",
             "PHP-FPM has a fixed pool of synchronous worker processes; if each LLM request holds a worker open for 10+ seconds, even modest concurrency exhausts all workers and starves health checks and normal endpoints."),
        ],
    },
    {
        "match": "prompting php and symfony",
        "title": "Prompting PHP and Symfony for Web Development",
        "authors": "Symfony & AI-Assisted Engineering Guide",
        "course": "SYS-601",
        "role": "Production Symfony 8 architecture, Messenger async flows & spec-driven generation",
        "problem": [
            "Vague prompting produces insecure, outdated framework code that ignores Symfony's dependency injection container, Messenger queues, Voter authorization, and Doctrine performance traps (N+1 queries).",
        ],
        "solution": [
            "**Spec-Driven Symfony Engineering:** Anchor every feature in explicit Symfony architectural constraints — DI autowiring, Messenger async transports, Security Voters, Doctrine query profiling, and PHPUnit/WebTestCase verification.",
        ],
        "tradeoffs": [
            ("Symfony Full-Stack Components", "Battle-tested DI, Security, Messenger, and HTTP Kernel abstractions.", "Steeper initial configuration curve than micro-frameworks.", "Use Symfony for long-lived, compliance-heavy backends; micro-frameworks for tiny stateless edge functions."),
        ],
        "units": [
            "Symfony HTTP Kernel, Routing & Service Container",
            "Doctrine ORM Hygiene & N+1 Query Elimination",
            "Authentication, Firewalls & Fine-Grained Security Voters",
            "Async Processing with Symfony Messenger & Retry/Failure Transports",
            "Automated Functional Testing & Production Hardening",
        ],
        "qa": [
            ("What is the Doctrine N+1 query problem and how do you eliminate it in Symfony?",
             "Lazy-loading an association inside a loop executes 1 query for the parent list plus N extra queries for each child; eliminate it with explicit DQL `JOIN FETCH`, batch hydration, or dedicated DTO projection queries."),
        ],
    },
    {
        "match": "python microservices development",
        "title": "Python Microservices Development",
        "authors": "Tarek Ziadé / Simon Harrison",
        "course": "SYS-601",
        "role": "Service boundaries, async Python APIs, container packaging & observability",
        "problem": [
            "Splitting a Python monolith prematurely into microservices trades in-process function calls for network latency, distributed tracing blind spots, version skew, and deployment fragility.",
        ],
        "solution": [
            "**Pragmatic Microservice Boundaries:** Design contract-first HTTP/gRPC APIs, isolate per-service databases, propagate correlation IDs/OpenTelemetry traces, enforce timeouts + retries with exponential backoff, and automate containerized CI/CD.",
        ],
        "tradeoffs": [
            ("Microservices vs. Modular Monolith", "Independent scaling, fault isolation, and team autonomy.", "Network serialization overhead, distributed transaction complexity, and operational tax.", "Default to a Modular Monolith; extract a microservice only for distinct scaling, security, or team-autonomy needs."),
        ],
        "units": [
            "Service Decomposition & Contract-First API Design",
            "Async Python Services (FastAPI/ASGI) & Data Validation",
            "Inter-Service Communication: REST, gRPC & Message Brokers",
            "Resilience: Timeouts, Circuit Breakers & Idempotency Keys",
            "Containerization, Structured Logging & Distributed Tracing",
        ],
        "qa": [
            ("Why must every retried mutating RPC between microservices carry an Idempotency Key?",
             "If a network timeout occurs *after* the server committed the write but *before* the client received the response, a blind retry will execute the mutation twice (e.g., double-charging a card) unless deduplicated via a persisted idempotency key."),
        ],
    },
    {
        "match": "solutions architect's handbook",
        "title": "Solutions Architect's Handbook",
        "authors": "Saurabh Shrivastava & Neelanjali Srivastav",
        "course": "SYS-601",
        "role": "Enterprise Solutions Architecture blueprint — NFRs, cloud migration & stakeholder trade-offs",
        "problem": [
            "Senior engineers transitioning to Solutions Architecture often over-index on code elegance while missing Non-Functional Requirements (NFRs: RTO/RPO, compliance, TCO, migration risk, and executive trade-off communication).",
        ],
        "solution": [
            "**NFR-Driven Architecture:** Translate business goals into measurable SLAs/SLOs, evaluate 6R cloud migration strategies, design multi-tier HA/DR and Zero-Trust security, and document every decision in lightweight ADRs.",
        ],
        "tradeoffs": [
            ("Enterprise Reference Architectures", "Provides a comprehensive checklist across security, data, DevOps, and cost.", "Broad survey depth means deep kernel/consensus internals must come from specialist monographs.", "Pair with DDIA, AWS Well-Architected Labs, and hands-on Terraform builds."),
        ],
        "units": [
            "Solutions Architecture Role, Stakeholder Alignment & ADRs",
            "Non-Functional Requirements: Scalability, HA, DR & FinOps",
            "Cloud Migration Strategies (Rehost, Replatform, Refactor)",
            "Security, Compliance & Identity Architecture",
            "Data Engineering, Event-Driven & Modern Cloud Patterns",
            "DevOps, Observability & Legacy Modernization",
        ],
        "qa": [
            ("How do RTO (Recovery Time Objective) and RPO (Recovery Point Objective) govern DR architecture cost?",
             "Lower RPO (near-zero data loss) forces synchronous or continuous replication, while lower RTO (seconds of downtime) requires pre-provisioned warm/active-active compute—driving exponential cost growth compared to Backup-and-Restore."),
        ],
    },
    {
        "match": "seriously good software",
        "title": "Seriously Good Software: Code That Works, Survives, and Wins",
        "authors": "Marco Faella",
        "course": "SYS-601",
        "role": "Multi-dimensional software quality trade-offs (Time, Space, Readability, Reliability, Thread Safety)",
        "problem": [
            "Engineers optimize blindly along one axis (usually raw speed or clever brevity) without realizing how every design choice trades off CPU time, memory footprint, readability, contract reliability, and concurrency safety.",
        ],
        "solution": [
            "**Quality-Axis Engineering:** Re-implement the same core abstraction (e.g., a connected-component water container network) across distinct optimization targets — proving concretely how data-structure choices shift O(1)/O(α(N))/O(N) costs and memory bytes per object.",
        ],
        "tradeoffs": [
            ("Time-Optimal vs. Space-Optimal Implementations", "Caching/union-find accelerates queries to near-O(1).", "Adds pointer/object-header memory overhead and invalidation complexity.", "Profile actual bottleneck first; pick the simplest structure that meets p99 + memory budgets."),
        ],
        "units": [
            "Software Quality Taxonomy: Functional vs. Non-Functional Axes",
            "Time Complexity Optimization (Union-Find & Amortized Costs)",
            "Space Efficiency & Memory-Layout Compression",
            "Design-by-Contract: Preconditions, Postconditions & Invariants",
            "Readability, Maintainability & Defensive Thread Safety",
        ],
        "qa": [
            ("Why does optimizing for minimum memory footprint often conflict with both readability and CPU speed?",
             "Bit-packing and flat primitive arrays eliminate object headers and pointers (saving 5–10× RAM), but require bitwise encoding/decoding logic and lose type-safe domain abstractions."),
        ],
    },
    {
        "match": "software architecture metrics",
        "title": "Software Architecture Metrics",
        "authors": "Christian Ciceri, Dave Farley, Neal Ford, Andrew Harmel-Law, Michael Keeling, Carola Lilienthal et al.",
        "course": "SYS-601",
        "role": "Quantitative architectural fitness functions, DORA metrics & coupling measurement",
        "problem": [
            "Architecture discussions devolve into subjective aesthetic debates ('this feels messy') while structural decay (cyclic dependencies, rising lead time, change-failure rate) goes unmeasured until delivery grinds to a halt.",
        ],
        "solution": [
            "**Automated Architectural Fitness Functions:** Measure what predicts delivery health — DORA metrics (Deployment Frequency, Lead Time, CFR, MTTR), module coupling/cohesion, cyclic dependency gates, and latency/error-budget SLOs enforced in CI.",
        ],
        "tradeoffs": [
            ("Quantitative Architecture Metrics", "Grounds refactoring investments in objective evidence.", "Subject to Goodhart's Law—if turned into individual KPIs (e.g., lines of code or raw coverage %), engineers game the metric and destroy real quality.", "Use metrics strictly as team-level diagnostic sensors paired with qualitative design reviews."),
        ],
        "units": [
            "Goal-Question-Metric (GQM) & Avoiding Goodhart's Law",
            "DORA Flow Metrics & Delivery Stability",
            "Structural Metrics: Coupling, Cohesion & Modularity Maturity",
            "Automated Architectural Fitness Functions in CI",
            "Operational Observability & SLO Error Budgets",
        ],
        "qa": [
            ("What is an Architectural Fitness Function and why should it run in CI?",
             "It is an automated objective test verifying a structural or operational invariant (e.g., 'domain layer never imports infrastructure' or 'p99 latency < 50ms'), preventing silent architectural drift on every pull request."),
        ],
    },
    {
        "match": "software architecture in practice",
        "title": "Software Architecture in Practice (4th Ed.)",
        "authors": "Len Bass, Paul Clements & Rick Kazman (SEI)",
        "course": "SYS-601",
        "role": "SEI canonical quality-attribute scenarios, architectural tactics & ATAM evaluation",
        "problem": [
            "Vague requirements like 'the system must be fast and secure' are untestable and lead to architectures that fail under real failure modes, traffic spikes, or team scaling.",
        ],
        "solution": [
            "**Quality Attribute Scenarios & Tactics:** Specify every NFR via a 6-part testable scenario (Source, Stimulus, Artifact, Environment, Response, Response Measure) and map it to concrete architectural tactics (Availability, Modifiability, Performance, Security, Testability).",
            "**ATAM (Architecture Tradeoff Analysis Method):** Identify sensitivity points and trade-off points *before* writing code.",
        ],
        "tradeoffs": [
            ("Formal SEI Architecture Evaluation (ATAM/ADD)", "Surfaces lethal architectural risks cheaply before implementation.", "Can feel heavy/waterfall if applied rigidly to small agile features.", "Use lightweight 6-part Quality Attribute Scenarios inside 1-page RFCs/ADRs."),
        ],
        "units": [
            "Quality Attribute Scenarios (6-Part Specification)",
            "Availability & Fault-Tolerance Tactics (Detect, Recover, Prevent)",
            "Performance & Latency Tactics (Resource Demand & Management)",
            "Modifiability, Security, Interoperability & Testability Tactics",
            "Attribute-Driven Design (ADD) & ATAM Trade-Off Analysis",
            "Architecture Documentation, Views & Technical Debt Economics",
        ],
        "qa": [
            ("What is the difference between a 'Sensitivity Point' and a 'Trade-off Point' in ATAM?",
             "A Sensitivity Point is an architectural property critical to achieving a single quality attribute (e.g., encryption key length for security); a Trade-off Point affects *multiple* attributes in opposite directions (e.g., adding replication improves availability but worsens write latency and cost)."),
        ],
    },
    {
        "match": "software engineering at google",
        "title": "Software Engineering at Google",
        "authors": "Titus Winters, Tom Manshreck & Hyrum Wright",
        "course": "SYS-601",
        "role": "Programming integrated over time — scaling teams, testing, code review & deprecation",
        "problem": [
            "Programming is producing code that works today; Software Engineering is keeping code changeable across years, thousands of engineers, and shifting dependencies — where Hyrum's Law turns every observable quirk into an implicit contract.",
        ],
        "solution": [
            "**Time, Scale & Trade-Offs:** Optimize for code readability over writability, enforce fast deterministic testing (Shift Left), standardize style via formatters, automate large-scale refactoring, and manage deprecation explicitly.",
        ],
        "tradeoffs": [
            ("Monorepo + Trunk-Based Development", "Atomic cross-repo refactors, single version of truth, unified tooling.", "Requires massive custom build/VCS investment (Bazel, Piper, Critique) to scale beyond hundreds of engineers.", "Polyrepo with strict semantic versioning and automated dependency bots for smaller orgs."),
        ],
        "units": [
            "Software Engineering = Programming Integrated Over Time",
            "Hyrum's Law, API Stability & Beyonce Rule",
            "Engineering Culture: Code Review, Knowledge Sharing & Style Guides",
            "Testing Engineering: Unit/Integration Hermeticity & Flake Elimination",
            "Build Systems, Dependency Management & Large-Scale Changes",
        ],
        "qa": [
            ("State Hyrum's Law and its implication for API and system design.",
             "With a sufficient number of users of an API, it does not matter what you promise in the contract: all observable behaviors of your system will be depended on by somebody—making backward-compatible evolution and deprecation discipline mandatory."),
        ],
    },
    {
        "match": "spanner",
        "title": "Spanner: Google's Globally-Distributed Database (OSDI Paper)",
        "authors": "James C. Corbett, Jeffrey Dean, Michael Epstein, Andrew Fikes et al.",
        "course": "DBS-701 / SYS-601",
        "role": "Primary seminal paper on External Consistency, TrueTime & globally distributed ACID",
        "problem": [
            "Traditional distributed databases forced a brutal choice: either accept weak eventual consistency across datacenters, or suffer catastrophic latency from a single global transaction coordinator.",
        ],
        "solution": [
            "**TrueTime + Commit Wait:** Bound physical clock uncertainty `ε` using GPS + atomic clocks (`TT.now() -> [earliest, latest]`), assign Paxos-leader timestamps, and wait out `2ε` before releasing locks/acknowledging commits — achieving **External Consistency (Strict Serializability)** globally.",
            "**Lock-Free Snapshot Reads:** Serve consistent historical reads locally from any sufficiently up-to-date replica without acquiring locks or running 2PC.",
        ],
        "tradeoffs": [
            ("Spanner (TrueTime + Paxos + 2PC)", "Global external consistency, SQL schemas, and lock-free local snapshot reads.", "Requires specialized GPS/atomic clock hardware (or tight NTP bounds) and incurs commit-wait latency proportional to `2ε` + cross-DC Paxos RTT.", "CockroachDB (HLC + read restarts without TrueTime hardware) or Dynamo/Cassandra when AP availability beats strict serializability."),
        ],
        "units": [
            "Spanner Architecture: Zones, Spanservers, Tablets & Paxos Groups",
            "TrueTime API & Bounded Clock Uncertainty (`ε`)",
            "Concurrency Control: 2PL, 2PC Over Paxos & Commit Wait",
            "External Consistency Proof & Lock-Free Read-Only Transactions",
            "Schema Change Transactions & Global Replication Trade-Offs",
        ],
        "qa": [
            ("Why must a Spanner read-write transaction perform a 'Commit Wait' before making its writes visible?",
             "To guarantee External Consistency: by waiting until `TT.after(s)` (at most `2ε`), Spanner ensures that any transaction T2 starting in real time after T1 commits is guaranteed to receive a strictly greater timestamp `s2 > s1`, despite clock uncertainty."),
        ],
    },
    {
        "match": "streaming systems",
        "title": "Streaming Systems: The What, Where, When, and How of Large-Scale Data Processing",
        "authors": "Tyler Akidau, Slava Chernyak & Reuven Lax",
        "course": "DBS-701 / SYS-601",
        "role": "Canonical unified batch/stream model — Event Time, Watermarks, Windows & Triggers",
        "problem": [
            "Real-world event streams arrive out-of-order and late (mobile offline buffering, network retries). Processing solely by ingestion/processing time corrupts aggregations, while Lambda Architectures force teams to maintain two duplicate codebases (batch + speed).",
        ],
        "solution": [
            "**The Four Questions Model:** Decouple *What* (transformations), *Where* (event-time windows: Fixed, Sliding, Session), *When* (Watermarks + Triggers), and *How* (Accumulating vs. Retracting refinements) — unifying batch as a special case of bounded streaming.",
        ],
        "tradeoffs": [
            ("Event-Time Watermarks + Late-Data Triggers", "Produces correct, deterministic analytics even under out-of-order mobile/IoT streams.", "Heuristic watermarks force an explicit completeness-vs-latency trade-off and require stateful checkpointing (Flink/Beam).", "Simple batch micro-windows when 15–60 minute latency is acceptable and operational simplicity dominates."),
        ],
        "units": [
            "Event Time vs. Processing Time Skew",
            "Windowing Models: Fixed, Sliding & Dynamic Session Windows",
            "Watermarks: Heuristic vs. Perfect Completeness Bounds",
            "Triggers, Accumulation Modes & Late-Data Retractions",
            "Exactly-Once State, Streams-and-Tables Duality & Persistent Joins",
        ],
        "qa": [
            ("Explain the difference between Event Time and Processing Time, and what a Watermark guarantees.",
             "Event Time is when an event actually occurred at the source; Processing Time is when the pipeline observes it. A Watermark `W(t)` asserts the system's belief that no more events with Event Time `< t` will arrive, enabling window closure."),
        ],
    },
    {
        "match": "sveltekit up and running",
        "title": "SvelteKit Up and Running",
        "authors": "Dylan Hildenbrand",
        "course": "SYS-601",
        "role": "Full-stack SSR/edge routing, progressive enhancement & adapter deployment",
        "problem": [
            "Client-only SPAs suffer slow First Contentful Paint, fragile client-side auth, and broken progressive enhancement when JS fails or loads slowly.",
        ],
        "solution": [
            "**Unified Server/Client Routing:** Co-locate server `load` functions, typed form actions (progressive enhancement), hooks middleware, and zero-config deployment adapters (Node, Cloudflare, Vercel).",
        ],
        "tradeoffs": [
            ("Full-Stack Meta-Framework (SvelteKit)", "Eliminates separate BFF boilerplate with end-to-end type safety.", "Couples frontend routing closely to server runtime semantics; edge runtimes restrict native Node APIs.", "Decoupled API backend (Rust/Go/Python) + thin SSR frontend for complex multi-client platforms."),
        ],
        "units": [
            "File-Based Routing, Layouts & Server Load Functions",
            "Form Actions, Progressive Enhancement & CSRF Protection",
            "Hooks, Middleware & Session Authentication",
            "SSR, Prerendering & Deployment Adapters",
        ],
        "qa": [
            ("Why do SvelteKit Form Actions improve resilience over client-only `fetch()` mutations?",
             "They work over standard HTML form POSTs even before JavaScript hydrates (progressive enhancement), while seamlessly upgrading to SPA-style optimistic updates once JS is active."),
        ],
    },
    {
        "match": "intensive interview workbook",
        "title": "System Design & Software Architecture Intensive Interview Workbook",
        "authors": "System Design Interview Drill Compendium",
        "course": "SYS-601",
        "role": "Timed 45-minute architecture whiteboard structure & capacity-math drills",
        "problem": [
            "Engineers with strong production experience still fail staff-level system design interviews because they dive into database schemas before scoping requirements, traffic math, and bottleneck trade-offs.",
        ],
        "solution": [
            "**4-Phase Whiteboard Protocol:** (1) Functional + Non-Functional Requirements (5 min) → (2) Back-of-the-Envelope QPS/Storage/Bandwidth Math (5 min) → (3) High-Level API & Data Flow (10 min) → (4) Deep-Dive Bottlenecks, Failure Modes & Trade-Offs (25 min).",
        ],
        "tradeoffs": [
            ("Structured Interview Drill Framework", "Prevents meandering and ensures bottleneck/failure-mode coverage under 45-min time pressure.", "Can sound robotic if recited mechanically without adapting to the specific system's hardest invariant.", "Anchor every drill on the 1–2 hardest invariants (consistency, tail latency, hot partitions)."),
        ],
        "units": [
            "Requirements Scoping & Hard-Invariant Identification",
            "Back-of-the-Envelope Capacity & Bandwidth Estimation",
            "API Design, Data Modeling & Partitioning Choices",
            "Deep-Dive Failure Modes, Hot-Key Mitigation & Trade-Off Defense",
        ],
        "qa": [
            ("What single mistake most commonly fails senior engineers in a 45-minute System Design interview?",
             "Jumping straight into drawing generic boxes (LB → App → DB → Redis) without quantifying scale, identifying the single hardest bottleneck (e.g., celebrity fan-out or double-spend), or defending concrete trade-offs."),
        ],
    },
    {
        "match": "alex-xu-vol-1",
        "title": "System Design Interview — An Insider's Guide (Vol. 1)",
        "authors": "Alex Xu",
        "course": "SYS-601",
        "role": "Canonical foundational system-design case studies & building-block repertoire",
        "problem": [
            "Translating abstract distributed-systems theory into concrete end-to-end architectures (rate limiters, consistent hashing, ID generators, news feeds, chat, search autocomplete) requires repeatable design patterns.",
        ],
        "solution": [
            "**Building-Block Synthesis:** Master Token Bucket/Sliding Window rate limiting, Consistent Hashing with virtual nodes, Snowflake 64-bit IDs, Fan-out-on-Write vs. Fan-out-on-Read hybrid feeds, WebSocket chat presence, and Trie-based autocomplete.",
        ],
        "tradeoffs": [
            ("Fan-Out-on-Write vs. Fan-Out-on-Read (News Feed)", "Fan-out-on-write gives instant O(1) timeline reads.", "Explodes write amplification for celebrities with 50M followers (hot-key storm).", "Hybrid approach: fan-out-on-write for normal users + fan-out-on-read merged at query time for high-follower accounts."),
            ("Visual Case-Study Format (Vol. 1)", "Fastest way to internalize standard interview building blocks.", "Glosses over deep consensus, kernel I/O, and production operational failure modes.", "Layer DDIA + Spanner + real load-testing benchmarks on top of every case study."),
        ],
        "units": [
            "Scaling Zero to Millions & Back-of-the-Envelope Estimation",
            "Rate Limiter, Consistent Hashing & Key-Value Store",
            "Unique ID Generator (Snowflake) & URL Shortener",
            "Web Crawler, Notification System & News Feed",
            "Chat System, Search Autocomplete & Video/Cloud Storage",
        ],
        "qa": [
            ("Why do production Consistent Hashing rings use Virtual Nodes (vnodes)?",
             "With only one point per physical server on the hash ring, key distribution is uneven and a single node failure dumps 100% of its load onto one neighbor. Virtual nodes smooth key variance and spread recovery load across the entire cluster."),
        ],
    },
    {
        "match": "alex-xu-vol-2",
        "title": "System Design Interview — An Insider's Guide (Vol. 2)",
        "authors": "Alex Xu & Sahn Lam",
        "course": "SYS-601",
        "role": "Advanced domain-specific architectures: geospatial, fintech, metrics & distributed queues",
        "problem": [
            "Staff-level designs demand domain-specific invariants beyond generic CRUD: spatial indexing (Geohash/Quadtree/S2), double-entry financial ledgers, high-cardinality time-series ingestion, and exactly-once payment workflows.",
        ],
        "solution": [
            "**Specialized Production Blueprints:** Design Proximity/Maps services, Distributed Message Queues (Kafka log segments), Metrics Monitoring (TSDB), Ad-Click Aggregation (Flink/MapReduce), Hotel Reservations (pessimistic/optimistic locking), Distributed Email, S3-like Object Storage, Payment Systems, Digital Wallets, and Stock Exchanges.",
        ],
        "tradeoffs": [
            ("Quadtree vs. Geohash for Proximity Search", "Quadtree adapts cell density to population (dense cities vs. oceans); Geohash maps 2D to 1D prefix strings easy to index in Redis/SQL.", "Quadtree requires in-memory tree rebalancing; Geohash suffers boundary-edge artifacts requiring 8-neighbor lookups.", "Google S2 / Uber H3 hexagonal indexes for uniform neighbor distance."),
            ("Optimistic Locking vs. Pessimistic Locking (Inventory/Reservations)", "Optimistic locking avoids DB lock contention when conflicts are rare.", "High retry thrashing on hot inventory (concert tickets / flash sales).", "Pessimistic row locks, serialized partition queues, or Redis Lua atomic decrements."),
        ],
        "units": [
            "Proximity Service, Nearby Friends & Google Maps Architecture",
            "Distributed Message Queue & Metrics Monitoring (TSDB)",
            "Ad Click Event Aggregation & Real-Time Gaming Leaderboard",
            "Hotel Reservation System & Distributed Email Service",
            "S3-Like Object Storage, Payment System & Digital Wallet",
            "Low-Latency Stock Exchange Matching Engine",
        ],
        "qa": [
            ("Why must a Payment System maintain an immutable double-entry Ledger alongside payment state?",
             "Double-entry accounting enforces the mathematical invariant that total debits equal total credits across every transaction, enabling automated reconciliation against external PSPs and auditable recovery from partial failures."),
        ],
    },
    {
        "match": "the art of code",
        "title": "The Art of Code",
        "authors": "Sandrine Banas / Dylan Beattie (Software Aesthetics Monograph)",
        "course": "SYS-601",
        "role": "Code elegance, communicative clarity & craft aesthetics",
        "problem": [
            "Software written purely to satisfy a compiler becomes unreadable archaeological rubble within 12 months, destroying team velocity and pride of craft.",
        ],
        "solution": [
            "**Communicative Clarity:** Treat source code as technical literature read 10× more often than written — favor symmetry, crisp naming, minimal accidental complexity, and expressive domain idioms.",
        ],
        "tradeoffs": [
            ("Aesthetic Cleverness vs. Boring Clarity", "Elegant idioms compress noise and reveal intent instantly.", "Over-clever one-liners and esoteric tricks hurt onboarding and debugging at 3 AM.", "Optimize for the 'principle of least astonishment' for a tired on-call engineer."),
        ],
        "units": [
            "Code as Human Communication & Cognitive Ergonomics",
            "Naming, Symmetry & Visual Structure",
            "Eliminating Accidental Complexity Without Over-Abstraction",
            "Sustainable Craftsmanship Across Long-Lived Teams",
        ],
        "qa": [
            ("How do you distinguish genuine code elegance from harmful 'cleverness'?",
             "Genuine elegance reduces the reader's mental state required to verify correctness; cleverness compresses characters at the cost of forcing the reader to mentally emulate obscure language edge cases."),
        ],
    },
    {
        "match": "data warehouse lifecycle toolkit",
        "title": "The Data Warehouse Lifecycle Toolkit (2nd Ed.)",
        "authors": "Ralph Kimball, Margy Ross, Warren Thornthwaite, Joy Mundy & Bob Becker",
        "course": "DBS-701 / SYS-601",
        "role": "Dimensional modeling — Star Schemas, Fact/Dimension grains & Slowly Changing Dimensions",
        "problem": [
            "Running analytical BI queries directly against 3NF OLTP schemas causes brutal multi-way joins, inconsistent business KPI definitions across departments, and lost historical attribute states.",
        ],
        "solution": [
            "**Kimball Dimensional Modeling:** Declare exact Fact table grain first, design Conformed Dimensions shared across business processes, and preserve historical truth via Slowly Changing Dimensions (SCD Type 1/2/3).",
        ],
        "tradeoffs": [
            ("Kimball Star Schema vs. One Big Table (OBT)", "Star schemas enforce conformed dimensions, clean SCD Type 2 history, and compact updates.", "Requires joins at query time (though modern columnar engines like ClickHouse/Snowflake/DuckDB join fast).", "Use Star Schema as the governed gold modeling layer; materialize OBT views only for specific BI tool latency needs."),
        ],
        "units": [
            "Business Dimensional Lifecycle & Enterprise Bus Matrix",
            "Fact Table Grains: Transaction, Periodic Snapshot & Accumulating Snapshot",
            "Conformed Dimensions & Slowly Changing Dimensions (SCD Types 1–6)",
            "ETL/ELT Architecture, Surrogate Keys & Late-Arriving Facts",
            "Analytical Serving, Aggregations & BI Governance",
        ],
        "qa": [
            ("Why should dimensional Fact tables join to Dimension tables via integer Surrogate Keys rather than natural business keys?",
             "Surrogate keys decouple the warehouse from upstream source-system key reuse/renaming and allow SCD Type 2 to store multiple historical versions of the same natural entity cleanly."),
        ],
    },
    {
        "match": "product-minded engineer",
        "title": "The Product-Minded Engineer",
        "authors": "Drew Hoskins",
        "course": "SYS-601",
        "role": "Staff-level product intuition, ROI prioritization & user-impact engineering",
        "problem": [
            "Purely ticket-driven engineers build technically polished systems that solve the wrong user problem, miss revenue levers, or over-engineer low-leverage features.",
        ],
        "solution": [
            "**Outcome-First Engineering:** Connect every architectural choice to user behavior, funnel metrics, time-to-value, and business unit economics; instrument experiments before committing to heavy platform bets.",
        ],
        "tradeoffs": [
            ("Product-Velocity Focus vs. Deep Platform Rigor", "Ships high-ROI user value rapidly and earns executive trust.", "Unchecked speed without engineering guardrails accumulates crippling reliability debt.", "Balance 80% high-leverage product impact with 20% non-negotiable architectural hygiene."),
        ],
        "units": [
            "Understanding Business Models, Unit Economics & User Empathy",
            "Translating Ambiguous Product Goals into Crisp Technical Specs",
            "Instrumentation, Experimentation & Data-Informed Iteration",
            "Influencing Roadmaps & Communicating Trade-Offs to Non-Technical Leaders",
        ],
        "qa": [
            ("Why does a Product-Minded Engineer question the *problem statement* before optimizing the technical solution?",
             "The highest-leverage engineering optimization is eliminating an unnecessary requirement or simplifying a workflow—saving months of build and maintenance cost that no code optimization could recover."),
        ],
    },
    {
        "match": "think distributed systems",
        "title": "Think Distributed Systems",
        "authors": "Dominik Tornow",
        "course": "SYS-601",
        "role": "Formal mental models of failure, partial execution, durable execution & consensus",
        "problem": [
            "Distributed systems feel chaotic when reasoned about informally via happy-path sequence diagrams; real bugs hide in crash-recovery interleavings, duplicate deliveries, and ambiguous timeouts.",
        ],
        "solution": [
            "**First-Principles Formal Models:** Model systems explicitly as state machines communicating over asynchronous unreliable channels; master Safety vs. Liveness, At-Least-Once + Idempotency, Durable Execution (workflows), and Replicated State Machines.",
        ],
        "tradeoffs": [
            ("Durable Execution Engines (Temporal / Restate) vs. Ad-Hoc Queues", "Eliminates hand-rolled retry/state-machine glue and survives arbitrary process crashes seamlessly.", "Requires deterministic workflow replay rules and adds an orchestration cluster dependency.", "Use Durable Execution for multi-step sagas/payments; simple stateless queues for independent fire-and-forget jobs."),
        ],
        "units": [
            "Partial Failure, Asynchronous Networks & Indistinguishable Timeouts",
            "Safety vs. Liveness Properties & Formal Invariants",
            "Delivery Semantics: At-Most-Once, At-Least-Once & Effectively-Once",
            "Crash-Recovery, Write-Ahead Logging & Durable Execution",
            "Replication, Consensus & Distributed State Machines",
        ],
        "qa": [
            ("Why is 'Exactly-Once Delivery' over an asynchronous network mathematically impossible, and how do real systems achieve 'Effectively-Once Processing'?",
             "A sender cannot distinguish a lost request from a lost acknowledgment after a timeout, so retries are mandatory (at-least-once). Systems achieve effectively-once *effects* by pairing at-least-once delivery with idempotent, deduplicated state transitions."),
        ],
    },
    {
        "match": "unit testing principles",
        "title": "Unit Testing: Principles, Practices, and Patterns",
        "authors": "Vladimir Khorikov",
        "course": "SYS-601",
        "role": "The 4 Pillars of a good test, Classical vs. London schools & refactoring resistance",
        "problem": [
            "Many '90% coverage' test suites become a net negative — breaking on every harmless refactor (false positives) while still letting real production regressions slip through.",
        ],
        "solution": [
            "**Four Pillars Framework:** Optimize every test for (1) Protection against regressions, (2) **Resistance to refactoring** (test observable behavior, not internal mocks), (3) Fast feedback, and (4) Maintainability.",
            "**Humble Object & Functional Core:** Separate complex domain logic (pure unit tests, zero mocks) from out-of-process controllers (targeted integration tests; mock only unmanaged external dependencies).",
        ],
        "tradeoffs": [
            ("Classical (Detroit) vs. London (Mockist) School", "Classical tests real collaborating domain objects, delivering high refactoring resistance.", "London school isolates every class with mocks, causing brittle tests coupled to internal call sequences.", "Classical school for domain core; mocks strictly at unmanaged external boundaries (SMTP, payment gateways)."),
        ],
        "units": [
            "The Four Pillars of a Valuable Unit Test",
            "Classical vs. London School of Unit Testing",
            "Mocks vs. Stubs & Managed vs. Unmanaged Dependencies",
            "Refactoring Toward the Humble Object / Functional Core Pattern",
            "Integration Testing Databases Without Brittle Mocks",
        ],
        "qa": [
            ("According to Khorikov, which external dependencies should you mock vs. test with real instances in integration tests?",
             "Use real instances for *managed* out-of-process dependencies you own (like your application's PostgreSQL DB); mock only *unmanaged* external dependencies visible to third parties (like an email provider or Stripe API)."),
        ],
    },
    {
        "match": "web programming with php and mysql",
        "title": "Web Programming with PHP and MySQL: A Practical Guide",
        "authors": "Max Bramer",
        "course": "DBS-701 / SYS-601",
        "role": "Foundational HTTP request-response lifecycle, relational CRUD & server-side mechanics",
        "problem": [
            "High-level frameworks hide raw HTTP mechanics, session cookies, and SQL execution — leaving engineers helpless when debugging headers, encodings, or query failures.",
        ],
        "solution": [
            "**First-Principles Web Mechanics:** Ground web development in raw HTTP GET/POST semantics, relational SQL queries, parameterized statements, and explicit session/cookie state management.",
        ],
        "tradeoffs": [
            ("Raw PHP + MySQL First-Principles Learning", "Demystifies HTTP, cookies, and SQL without framework magic.", "Production apps built without modern routing, DI, CSRF tokens, and ORM/query builders invite security regressions.", "Use for mental-model clarity; build production systems on hardened modern frameworks."),
        ],
        "units": [
            "HTTP Request/Response Lifecycle, Forms & Headers",
            "Relational Schema Basics & Parameterized SQL Queries",
            "Sessions, Cookies & State Across Stateless HTTP",
            "Input Validation & Web Security Fundamentals",
        ],
        "qa": [
            ("Why do parameterized SQL statements (prepared statements) neutralize SQL Injection?",
             "They transmit the SQL query structure and user-supplied data parameters separately to the database parser, making it impossible for user input characters to alter the query's AST."),
        ],
    },
    {
        "match": "working effectively with legacy code",
        "title": "Working Effectively with Legacy Code",
        "authors": "Michael C. Feathers",
        "course": "SYS-601",
        "role": "Characterization tests, seams & safe surgical refactoring of untested production systems",
        "problem": [
            "Real-world engineers inherit massive revenue-generating codebases with zero tests ('Legacy Code = code without tests'). You need tests to refactor safely, yet you must refactor to get the code under test — the Legacy Code Dilemma.",
        ],
        "solution": [
            "**Seams & Characterization Tests:** Identify Seams (places where behavior can be altered without editing code in place), apply minimal dependency-breaking techniques (Extract Interface, Parameterize Constructor, Sprout Method/Class), lock down current behavior with Characterization Tests, and then refactor safely.",
        ],
        "tradeoffs": [
            ("Sprout/Wrap Method vs. Full Structural Rewrite", "Delivers safe, tested incremental changes to live revenue systems without halting feature delivery.", "Leaves legacy structure intact until enough seams accumulate for deeper cleanup.", "Always prefer incremental seams + characterization tests over high-risk big-bang rewrites."),
        ],
        "units": [
            "The Legacy Code Dilemma & Mechanics of Safe Change",
            "Seams: Preprocessing, Link & Object Seams",
            "Characterization Tests (Locking Down Existing Behavior)",
            "Sprout Method, Sprout Class & Wrap Method Techniques",
            "Dependency-Breaking Catalog & Breaking Monster Classes",
        ],
        "qa": [
            ("What is a Characterization Test, and how does it differ from a normal unit test?",
             "A Characterization Test documents and locks down what legacy code *actually does today* (bugs and all) rather than what a spec says it *should* do—creating a safety net against unintended regressions during refactoring."),
        ],
    },
    {
        "match": "release it",
        "title": "Release It!: Design and Deploy Production-Ready Software (2nd Ed.)",
        "authors": "Michael T. Nygard",
        "course": "SYS-601",
        "role": "Production survivability, cascading-failure anatomy & stability patterns",
        "problem": [
            "Systems that pass 100% of unit and staging tests still collapse in production when an upstream dependency slows from 20ms to 30s — exhausting thread pools, triggering retry storms, and cascading across every healthy service in the fleet.",
        ],
        "solution": [
            "**Stability Antipattern Forensics:** Recognize Integration Points, Chain Reactions, Cascading Failures, Blocked Threads, Unbounded Result Sets, and SLA Inversion *before* they page you at 3 AM.",
            "**Hardened Stability Patterns:** Enforce explicit timeouts on every socket/RPC, Circuit Breakers (Closed → Open → Half-Open), Bulkheads (isolated thread/connection pools per dependency), Shed Load (fast-fail 503 with `Retry-After`), Backpressure, and Chaos Engineering.",
        ],
        "tradeoffs": [
            ("Circuit Breakers + Aggressive Timeouts", "Prevents slow downstream dependencies from draining upstream worker pools and stops cascading outages.", "Poorly tuned thresholds can trip prematurely on normal traffic bursts or hide partial degradations if fallback paths are untested.", "Combine adaptive concurrency limits (Little's Law / Vegas) with jittered exponential backoff and synthetic canary probes."),
            ("Bulkhead Isolation (Separate Pools per Dependency)", "Contains failure of a low-priority dependency (e.g., recommendations) so checkout stays 100% online.", "Reduces global pool utilization efficiency compared to a single shared pool.", "Mandatory for Tier-1 revenue paths; optional for non-critical background batch workers."),
        ],
        "units": [
            "Anatomy of Production Outages & Stability Antipatterns",
            "Integration Points, Blocked Threads & Cascading Failures",
            "Stability Patterns: Timeouts, Circuit Breakers & Bulkheads",
            "Steady State, Fail Fast, Handshaking & Load Shedding",
            "Capacity Planning, Pool Sizing & Queueing Theory Under Load",
            "Zero-Downtime Releases, Feature Flags & Production Telemetry",
        ],
        "qa": [
            ("Why can adding naive automatic retries to a failing microservice turn a minor slowdown into a total fleet outage?",
             "When a downstream service is already overloaded, naive immediate retries multiply incoming QPS by 3–5× (a retry storm), pinning CPU/connections at 100% even after the original spike passes. Mitigate with retry budgets, exponential backoff + full jitter, and circuit breakers."),
            ("What is SLA Inversion and how do Bulkheads + Fallbacks break it?",
             "SLA Inversion occurs when a critical service synchronously depends on a less-reliable service, making its effective availability the *product* of all downstream SLAs (`0.999 * 0.99 = 0.989`). Isolate non-critical calls in bounded Bulkheads with degraded static/cached fallbacks."),
        ],
    },
]
