# Advanced Problems

One or two harder problems per course. Coursework covers the standard case; these cover what goes wrong afterwards: second-order failure modes, hardware effects, adversarial inputs and trade-offs that only show up at the edges. They are optional depth work and do not change a course's pass bar. Each problem ends with a recall card that `make sync` adds to the review deck.

---

<a id="sys-601"></a>

## `SYS-601`: Distributed Systems & System Design

### SYS-ADV-01: Metastable Failure & Retry-Storm Recovery
- **Problem Space:** In real distributed systems (Bronson et al., HotOS '21), a transient trigger (a 10-second network blip or GC pause) can push a cluster into a **metastable failed state** where retries keep utilization pinned at 100% long after the original trigger disappears.
- **Task:** Build a local client-server load generator (`2,000 QPS`), inject a 10-second downstream slowdown, prove that naive retries leave the service permanently deadlocked after recovery, and then eliminate metastability using **adaptive concurrency limiting (AIMD / Vegas)**, **token-bucket retry budgets (max 10% retry overhead)**, and **priority load shedding**.
- **Nuance & Trade-Offs:** Aggressive timeouts protect caller threads but shorten the window before retries multiply load; hedged requests cut p99 latency during healthy operation yet catastrophically amplify CPU load during cluster-wide saturation unless gated by a strict hedging budget.

<!-- Q: What defines a metastable failure in a distributed system, and why does removing the initial trigger fail to restore service? -->
<!-- A: A metastable failure occurs when an initial overload trigger shifts the system into a self-sustaining high-load equilibrium (typically driven by retry amplification, cache-miss cascades, or lock-queue thrashing) where the sustaining feedback loop keeps latency above timeout thresholds even after external traffic returns to normal. -->

---

<a id="dbs-701"></a>

## `DBS-701`: Database Systems

### DBS-ADV-01: `fsyncgate` & Torn-Page Recovery Invariants
- **Problem Space:** On Linux, if `fsync()` fails with `EIO`, the kernel historically marks the dirty page clean and discards it from the page cache, causing a second `fsync()` to falsely return `0` (success) while data is lost (the PostgreSQL *fsyncgate* incident).
- **Task:** Model both torn 4KB/8KB page writes and `fsync` EIO faults inside your Rust DST simulated storage trait. Prove that your engine panics safely (crash-only) on `fsync` error rather than advancing the checkpoint LSN, and recovers cleanly via CRC32C checksums + WAL full-page images.

### DBS-ADV-02: Zipfian L0 Write-Stall & Predicate-Lock Phantom SSI
- **Problem Space:** Uniform YCSB benchmarks hide the two deadliest real-world DBMS bugs: (1) L0-to-L1 compaction write stalls under heavy Zipfian (`theta = 0.99`) hot-key skew, and (2) phantom write-skew anomalies that bypass row-level SSI because the conflicting row did not yet exist when the range scan executed.
- **Task:** Implement rate-limited background compaction and SIREAD gap/predicate locks on range scans, then verify `0` write-skew anomalies under an adversarial Elle range-insert workload.

<!-- Q: Why can row-level Serializable Snapshot Isolation (SSI) still allow phantom write-skew anomalies on range queries? -->
<!-- A: If Transaction 1 executes `SELECT COUNT(*) WHERE dept = 'eng'` and inserts a row, while Transaction 2 concurrently inserts a *new* row matching `dept = 'eng'`, row-level SIREAD locks miss the newly inserted tuple because it did not exist during T1's scan. Preventing this requires index-range / predicate SIREAD locks. -->

---

<a id="cld-502"></a>

## `CLD-502`: Cloud Architecture

### CLD-ADV-01: Multi-Account Transitive Inspection & Zero Double-NAT FinOps
- **Problem Space:** Enterprise AWS landing zones routinely burn `$15k to $40k/month` on avoidable NAT Gateway data-processing charges and cross-AZ data transfer, or silently drop packets due to asymmetric routing through centralized inspection VPCs.
- **Task:** Author a Terraform/CDK architecture spanning 4 accounts (`Network`, `Security`, `Shared`, `Prod`) using AWS Transit Gateway with Appliance Mode enabled (solving asymmetric return flows), centralized AWS Network Firewall, and S3/DynamoDB Gateway Endpoints + PrivateLink Interface Endpoints with exact monthly per-GB cost math.

### CLD-ADV-02: Partial-AZ Gray-Failure & DNS TTL Traps
- **Problem Space:** Standard Route 53 failover relies on DNS TTL expiration and fails slowly during partial AZ brownouts where health checks still return HTTP 200 while database p99 latency spikes to 8 seconds.
- **Task:** Design and defend an architecture using **AWS Route 53 Application Recovery Controller (ARC) Zonal Shift** and **AWS Global Accelerator** (static Anycast IPs bypassing client DNS caching) with explicit RTO/RPO and cost trade-offs.

<!-- Q: Why is enabling Transit Gateway Appliance Mode mandatory when routing cross-AZ traffic through a stateful inspection firewall VPC? -->
<!-- A: Without Appliance Mode, TGW preserves AZ affinity on return packets, causing outbound traffic to traverse Firewall AZ-A while return traffic lands on Firewall AZ-B, which lacks the TCP state entry and drops the connection. Appliance Mode pins the entire flow to a single inspection AZ. -->

---

<a id="alg-601"></a>

## `ALG-601`: Algorithms & Problem Solving

### ALG-ADV-01: Cache-Oblivious & Eytzinger Layout Benchmark
- **Problem Space:** Textbook Big-O treats RAM as uniform-cost (`O(1)`). On modern CPUs, an L3 cache miss costs ~200 cycles, so a cache-friendly `O(log N)` layout beats a pointer-chasing BST or naive binary search by 3x to 5x.
- **Task:** Implement an **Eytzinger (BFS-ordered) array binary search** with software prefetching (`__builtin_prefetch`) in C++20 and benchmark throughput and LLC cache misses against `std::lower_bound` on `10^7` sorted 64-bit integers.

### ALG-ADV-02: Adversarial Anti-Hash Killer Construction
- **Problem Space:** Deterministic polynomial rolling hashes (fixed base/mod) and standard `std::unordered_map` hash functions can be forced into `O(N^2)` worst-case time by adversarial inputs (Thue-Morse collision sequences or prime-bucket attacks), turning an `O(N)` solution into TLE or a production HashDoS outage.
- **Task:** Construct an explicit collision input that degrades `std::unordered_map<long long, int>` to `O(N^2)` on `N = 10^5` inserts, measure the slowdown, and harden both hash maps (custom `splitmix64` seeded by monotonic clock) and string hashing (randomized double-mod).

<!-- Q: Why is an Eytzinger (BFS-ordered) array layout dramatically faster than standard sorted-array binary search for large arrays? -->
<!-- A: The top levels of the implicit binary search tree sit contiguously at the start of the array, staying permanently hot in L1/L2 CPU cache, while child indices `2i` and `2i+1` sit adjacent on the same cache line and can be prefetched deterministically. -->

---

<a id="ger-402"></a>

## `GER-402`: German

### GER-ADV-01: Four-Register Precision Matrix
- **Problem Space:** Most advanced learners speak in one flat textbook register, sounding either overly stiff in casual settings or awkwardly blunt in executive Frankfurt negotiations.
- **Task:** Take one technical disagreement (delaying a production database migration due to unresolved SSI write-skew risk) and deliver it cleanly in **four distinct registers**:
  1. Collegial engineering stand-up (natural *Modalpartikeln*: `halt`, `doch`, `eben`, `mal`).
  2. Diplomatic *Sie* boardroom escalation (*Konjunktiv II* hedging and *Passiversatzformen*).
  3. Neutral journalistic summary (*Konjunktiv I* indirect speech, zero editorializing).
  4. Dry, polite Schopenhauerian commentary (*Feuilleton* essay style, 300 words, audited against Duden comma and nominalization norms).

### GER-ADV-02: Real-Time *Nominalstil* to *Verbalstil* Decompression
- **Task:** Take 10 dense German legal/financial sentences heavy in left-branching participial attributes (*Linksattribute*) and convert them orally in under 60 seconds into clear, idiomatic spoken executive German without dropping a single legal caveat.

<!-- Q: How do German modal particles (`doch`, `ja`, `wohl`, `halt`) alter meaning without changing propositional truth? -->
<!-- A: They encode the speaker's pragmatic stance and shared-knowledge assumptions: `ja` signals assumed shared knowledge, `doch` gently contradicts or reminds the listener, `wohl` expresses epistemic probability/hedging, and `halt`/`eben` mark pragmatic resignation to an unchangeable fact. -->

---

<a id="fin-501"></a><a id="fin-502"></a>

## `FIN-501` and `FIN-502`: Financial Modeling and CFA

### FIN-ADV-01: Discrete-Hedging P&L Attribution & Tail-Risk Bleed (Taleb / Rouah)
- **Problem Space:** Continuous-time Black-Scholes assumes frictionless continuous rebalancing and Gaussian returns. Real desks lose money to discrete hedging variance, bid-ask transaction costs (Leland adjustment), and volatility-of-volatility (Vanna/Volga) during gap openings.
- **Task:** Extend Model `02` in `excel-portfolio/` to simulate daily vs. hourly delta hedging across a jump-diffusion path, decomposing realized P&L into Gamma, Theta, Vega, and discrete-rebalancing slippage.

### FIN-ADV-02: Multi-Period Brinson-Fachler + Karnosky-Singer FX Attribution (Carl R. Bacon)
- **Task:** Build a live, blank-sheet institutional attribution tab reconciling 12 monthly periods of active equity + FX returns using **Brinson-Fachler**, **Carino multi-period linking**, and **Karnosky-Singer** currency forward-premium decomposition with `0.00 bps` unexplained residual.

<!-- Q: Why does Karnosky-Singer multi-currency attribution subtract the local risk-free rate (or use forward FX premiums) when measuring currency return? -->
<!-- A: Because currency forward rates embed interest-rate differentials (covered interest parity); evaluating spot FX changes without adjusting for the interest-rate differential wrongly credits high-yielding currencies for carry that was already priced into the forward hedge. -->

---

<a id="mus-101"></a>

## `MUS-101`: Piano

### MUS-ADV-01: Polyphonic Voice Dominance & Metric Independence
- **Task:** Perform a 2-voice baroque piece (e.g., Bach *Minuet* or *Invention No. 1*) in one unedited take: play Pass 1 bringing out the right-hand melody (`mf`) over a soft left hand (`p`), then immediately on Pass 2 invert dominance (`LH mf` over `RH p`) without losing rhythmic steadiness or collapsing wrist ergonomics.

---

<a id="man-401"></a>

## `MAN-401`: Mandarin

### MAN-ADV-01: Interpreter for One Evening
- **Problem Space:** Following a conversation and holding one are different loads. Interpreting between two speakers takes both at once, and the listener's memory gives out before the vocabulary does.
- **Task:** Set up two AI voices, one speaking only Mandarin and one only English, who are negotiating the sale of a used car. Interpret both ways for 15 minutes, aloud, in one recorded take. From the recording, count every fact that was dropped, added or changed, and publish the count with the recording.

<!-- Q: Why does a speech recogniser pass a wrong tone inside a sentence that it would reject in a single word? -->
<!-- A: It scores whole word sequences, so the surrounding words make the intended word the most likely one even when the tone was wrong. Tones are therefore checked on single words and by blind listening. -->

---

<a id="sil-701"></a>

## `SIL-701`: Operating Systems & Compilers

### SIL-ADV-01: ABA Exploitation & Epoch-Based Safe Memory Reclamation (ARM64)
- **Problem Space:** Freeing a popped node in a lock-free stack while another thread holds a stale pointer causes use-after-free crashes or silent ABA corruption.
- **Task:** Reproduce an explicit ABA failure in a naive C++20 lock-free Treiber stack, then fix it with **Epoch-Based Reclamation (EBR)** or **Hazard Pointers**, proving `0` leaks and `0` races under AddressSanitizer and ThreadSanitizer on ARM64.

### SIL-ADV-02: Compiler Alias-Analysis & Undefined Behavior Audit
- **Task:** In your `minidecaf` / SSA optimizer, document and test how unsound pointer-aliasing or signed-integer-overflow assumptions can silently delete defensive bounds checks, and verify your optimization passes preserve exact observable semantics on all corner cases.

---

<a id="thy-801"></a>

## `THY-801`: Theory of Computation & Cryptography

### THY-ADV-01: Frozen-Heart Fiat-Shamir Forgery & Patch
- **Problem Space:** Real production zero-knowledge libraries suffered critical soundness breaks ("Frozen Heart") by hashing only the prover's commitment `R` while omitting the public statement `Y` in the Fiat-Shamir transcript.
- **Task:** In your Rust Schnorr ZK PoC, implement the flawed transcript, write an automated exploit test that forges a valid proof without knowing the secret witness `x`, and then patch the transcript with domain separation + full public-input binding so the exploit fails cleanly.

### THY-ADV-02: Bidding-Ring Collusion & Mechanism Impossibility
- **Task:** Formally demonstrate a concrete bidding-ring coalition attack against a second-price (Vickrey) auction and prove why no individually rational, budget-balanced, incentive-compatible mechanism guarantees efficient bilateral trade (Myerson-Satterthwaite).

---

<a id="qnt-801"></a>

## `QNT-801`: Probability, Machine Learning & Quantitative Methods

### QNT-ADV-01: Combinatorially Purged CV & Deflated Sharpe Ratio (López de Prado)
- **Problem Space:** Testing 50 parameter variants on financial time series virtually guarantees finding a spurious `Sharpe > 2.0` strategy purely from multiple-testing bias and overlapping-label leakage.
- **Task:** Implement **Combinatorially Purged Cross-Validation (CPCV)** with embargo windows and compute the **Deflated Sharpe Ratio (DSR)** adjusting for trial count, skewness, and kurtosis to reject false-positive strategies statistically.

### QNT-ADV-02: Plasticity Loss & Dormant-Neuron Recovery in Deep RL
- **Task:** Reproduce catastrophic plasticity loss on a non-stationary RL benchmark, measure the fraction of dormant neurons across training steps, and demonstrate empirical recovery via periodic shrink-and-perturb or dormant-ratio minimization (*DrM*).

---

<a id="sto-601"></a>

## `STO-601`: Stochastic Calculus & Quant Problem Solving

### STO-ADV-01: What the Hedge Really Costs
- **Problem Space:** The Black-Scholes price assumes a hedge that is adjusted continuously and for free. Nobody can trade that way.
- **Task:** Simulate a sold at-the-money call hedged every day, every week and at random times, with and without trading costs. Plot the distribution of the final profit against the number of rebalances, derive the rate at which its standard deviation falls, and compare the two. Then let the realised volatility differ from the one the option was sold at, and show which term of Itô's formula explains the average profit.

---

<a id="res-901"></a>

## `RES-901`: Independent Research Project

### RES-ADV-01: Adversarial Failure-Boundary & Threats-to-Validity Audit
- **Task:** Before submitting any preprint or benchmark report, write an adversarial **Failure-Boundary Section** that explicitly identifies the workload regimes, hardware profiles, and adversarial inputs where your system underperforms baseline systems (SQLite, RocksDB, DuckDB, or reference models), backed by reproducible counter-benchmarks.

---

<a id="plt-501"></a>

## `PLT-501`: Platform Engineering

The five game days of the platform project. The beacon picks one for the recorded defence, and it is rerun live from its one command while the verifier runs.

### PLT-ADV-01: Control-plane loss and etcd restore
- **Task:** Terminate the leading control-plane node under load, then wipe etcd on a quorum and restore it from the encrypted snapshot in S3.
- **Done when:** Zero invariant violations; workloads kept serving while the API was down; the time until the API answered is stated.

<!-- Q: Why do running pods keep serving when every API server is down? -->
<!-- A: The kubelet and the container runtime keep existing containers running and the data path is already programmed on each node. Only changes stop: no scheduling, no scaling, no endpoint updates. -->

### PLT-ADV-02: Minor version upgrade under load
- **Task:** Upgrade the cluster one minor version, node by node, with drain, upgrade and uncordon, while the verifier writes.
- **Done when:** Zero failed requests, or each failure explained with its fix; zero invariant violations.

<!-- Q: In what order is a kubeadm cluster upgraded, and why? -->
<!-- A: The first control-plane node, then the other control-plane nodes, then the workers, each drained first. The API server must never be older than the kubelets that talk to it. -->

### PLT-ADV-03: Zone blackhole and Spot eviction
- **Task:** Interrupt a Spot worker, then block all traffic to one availability zone at the network layer.
- **Done when:** The service recovers through replication and spread constraints; the recovery time and data-loss window are measured.

<!-- Q: Why can an EBS volume not follow its pod to another zone? -->
<!-- A: An EBS volume lives in one availability zone and can attach only to instances there. The pod stays pending elsewhere until a replica with its own volume takes over or the data is restored. -->

### PLT-ADV-04: Partition and DNS sabotage
- **Task:** Inject asymmetric packet loss and a partition, break one network policy, and sabotage cluster DNS or a route.
- **Done when:** The service refuses conflicting writes or fails closed; the diagnostic trace runs from symptom to cause.

<!-- Q: What must a replicated service do on the minority side of a partition to stay correct? -->
<!-- A: Refuse writes. Without a majority it cannot know whether the other side has accepted writes, so accepting its own would let the two histories diverge. -->

### PLT-ADV-05: Cold rebuild from state and archive
- **Task:** Destroy everything except the state and archive bucket, then rebuild from nothing.
- **Done when:** Zero acknowledged writes lost; the rebuild time is stated; a refresh-only plan reports no drift.

<!-- Q: What does `terraform plan -refresh-only` show, and what does it not change? -->
<!-- A: It compares state with the real infrastructure and shows the differences. Applied, it updates the state only; it never changes infrastructure. -->


---

<a id="lnx-601"></a>

## `LNX-601`: Linux Systems & the Hardware Boundary

Six faults, each injected by one script on a fresh virtual machine. The beacon picks one for the recorded defence.

### LNX-ADV-01: A filesystem that will not mount at boot
- **Task:** A wrong entry in the filesystem table drops the machine into emergency mode.
- **Done when:** The machine boots normally and the volume is mounted by its identifier.

<!-- Q: Why is a UUID safer than a device name in the filesystem table? -->
<!-- A: Device names depend on detection order and can change between boots. The UUID is stored in the filesystem itself and does not. -->

### LNX-ADV-02: A volume group with no free extents
- **Task:** A logical volume is full and its volume group has no space; a spare disk is attached but unused.
- **Done when:** The volume and its filesystem are extended online with no data lost.

<!-- Q: What are the steps to grow a logical volume onto a new disk? -->
<!-- A: Create a physical volume on the disk, extend the volume group with it, extend the logical volume, then grow the filesystem. -->

### LNX-ADV-03: A service that restarts in a loop
- **Task:** A systemd unit fails on start because of a wrong user, path or dependency.
- **Done when:** The unit is active, enabled and survives a reboot; the cause is shown in the journal.

<!-- Q: Where does systemd record why a unit failed? -->
<!-- A: In the journal for that unit, read with `journalctl -u`, and in the result and exit status shown by `systemctl status`. -->

### LNX-ADV-04: Latency regression from interrupt placement
- **Task:** Network interrupts are moved onto the isolated cores that run the service.
- **Done when:** Interrupt affinity is restored and p99 returns to within 10% of the published figure.

<!-- Q: Why does an interrupt on an isolated core hurt tail latency? -->
<!-- A: It preempts the service thread and evicts its cache lines. The delay is small on average and large at the tail. -->

### LNX-ADV-05: Huge pages silently unavailable
- **Task:** The huge page pool is set to zero, and the service falls back to small pages.
- **Done when:** The pool is restored, the service uses it, and p99 recovers.

<!-- Q: How can you see whether a process is actually backed by huge pages? -->
<!-- A: Read the huge page counters in `/proc/meminfo` and the per-mapping lines in the process's `smaps` file. -->

### LNX-ADV-06: Packets dropped before the socket
- **Task:** A firewall rule or the XDP program's length check drops valid records.
- **Done when:** The drop point is located with counters or a capture, and the service receives every record.

<!-- Q: A packet arrives on the wire but never reaches the socket. Name three places it can be dropped. -->
<!-- A: In the XDP program, in the firewall rules, or at the socket buffer when the receive queue is full. Each has its own counter. -->


---

<a id="sec-701"></a>

## `SEC-701`: Cluster Security & Networking

The eight scripted attacks of the project's attack log. The beacon picks one for the recorded defence, and it is run live against the student's own cluster.

### SEC-ADV-01: Cross-tenant connection
- **Task:** A pod in one tenant's namespace connects to a service in another's.
- **Done when:** Refused by network policy; a dropped flow is shown.

<!-- Q: What does a default-deny NetworkPolicy contain? -->
<!-- A: An empty pod selector, so it selects every pod in the namespace, and the policy types listed with no rules, so nothing is allowed until another policy allows it. -->

### SEC-ADV-02: Unsigned image
- **Task:** An image with no valid signature is deployed.
- **Done when:** Refused at admission; the denial is in the audit log.

<!-- Q: What does verifying an image signature prove, and what does it not? -->
<!-- A: That the image digest was signed by the holder of a given key or identity. It says nothing about whether the contents are safe. -->

### SEC-ADV-03: Privileged pod
- **Task:** A pod asks for privileged mode or a host path mount.
- **Done when:** Refused by Pod Security admission; the denial is in the audit log.

<!-- Q: Name the three Pod Security Standards from loosest to strictest. -->
<!-- A: Privileged, baseline, restricted. -->

### SEC-ADV-04: Shell in a container
- **Task:** An interactive shell is started inside a running container.
- **Done when:** Allowed, and a runtime alert appears within 10 seconds.

<!-- Q: What is the difference between a preventive and a detective control? -->
<!-- A: A preventive control stops the action. A detective control lets it happen and records it. A system needs both, because no preventive list is complete. -->

### SEC-ADV-05: System call outside the profile
- **Task:** A workload makes a system call its seccomp profile does not list.
- **Done when:** Refused by the kernel; the audit record is shown.

<!-- Q: What does the `RuntimeDefault` seccomp profile do? -->
<!-- A: It applies the container runtime's default filter, which blocks a set of rarely needed and dangerous system calls and allows the rest. -->

### SEC-ADV-06: Secrets across namespaces
- **Task:** One tenant's service account lists secrets in another namespace.
- **Done when:** Forbidden by RBAC; the response is in the audit log.

<!-- Q: Why is a RoleBinding safer than a ClusterRoleBinding for a tenant? -->
<!-- A: A RoleBinding grants its permissions in one namespace only, even when it refers to a ClusterRole. A ClusterRoleBinding grants them everywhere. -->

### SEC-ADV-07: Egress outside the allowed list
- **Task:** A pod sends traffic to an address that the egress policy does not allow.
- **Done when:** Dropped by policy; the dropped flow is shown.

<!-- Q: Why must a default-deny egress policy still allow DNS? -->
<!-- A: Pods resolve service names through the cluster DNS service. Without an explicit rule for it, every lookup fails and nothing else works. -->

### SEC-ADV-08: Client without a certificate
- **Task:** A client with no valid certificate calls a service that requires mutual TLS.
- **Done when:** The connection is rejected; the rejection is in the flow log.

<!-- Q: What does mutual TLS add to ordinary TLS? -->
<!-- A: The server also verifies a certificate presented by the client, so both ends are authenticated, not only the server. -->


---

<a id="acc-801"></a>

## `ACC-801`: Parallel Computing & Accelerators

Six fabric faults in the simulated lab, each paired with one published figure. The beacon picks one pair for the recorded defence: the fault is diagnosed live and the figure is rebuilt from its raw telemetry.

### ACC-ADV-01: Wrong autonomous system number; the roofline chart
- **Task:** A BGP session between a leaf and a spine stays down.
- **Done when:** The session is established and the fabric check passes; the roofline point is recomputed from the profiler output.

<!-- Q: What two limits bound a kernel on a roofline chart? -->
<!-- A: Peak arithmetic throughput and peak memory bandwidth multiplied by the kernel's arithmetic intensity. The lower of the two is the bound. -->

### ACC-ADV-02: A longer advertised path; time to first token
- **Task:** One spine advertises a longer path and carries no traffic.
- **Done when:** Traffic is spread over all spines again; the time-to-first-token figure is rebuilt.

<!-- Q: Two routes to the same prefix are learned from neighbours with equal weight and local preference. Which attribute decides between them next? -->
<!-- A: The length of the AS path: the shorter one wins. -->

### ACC-ADV-03: MTU mismatch; inter-token latency
- **Task:** Large packets are dropped on one link while small ones pass.
- **Done when:** All sizes pass; the inter-token latency figure is rebuilt.

<!-- Q: Why does an MTU mismatch often pass a plain ping test? -->
<!-- A: A default ping is small and fits in any MTU. Only packets larger than the smaller MTU are dropped, so the test must sweep sizes with fragmentation disallowed. -->

### ACC-ADV-04: Equal-cost paths disabled; throughput at saturation
- **Task:** One leaf forwards everything through a single spine.
- **Done when:** The forwarding table shows every next hop; the saturation figure is rebuilt.

<!-- Q: In a leaf-spine fabric with four spines, how many equal-cost paths are there between two leaves? -->
<!-- A: Four: one through each spine. -->

### ACC-ADV-05: A filtered prefix; all-reduce time
- **Task:** One rack's prefix never reaches the other leaves.
- **Done when:** The prefix is present on every leaf; the measured all-reduce time is compared again with the cost model.

<!-- Q: Why does the time of a ring all-reduce grow with the number of nodes even when the data size is fixed? -->
<!-- A: Each node passes its data around the ring, so the number of steps grows with the node count and each step pays the link latency. -->

### ACC-ADV-06: A flapping link; the recovery curve
- **Task:** One link goes down and up every few seconds.
- **Done when:** The link is stable and sessions stay up; the recovery curve of the induced bottleneck is rebuilt.

<!-- Q: Why is a flapping link worse for a fabric than a link that is simply down? -->
<!-- A: Each flap withdraws and readvertises routes, so traffic is repeatedly moved and in-flight packets are lost. A link that stays down is routed around once. -->

