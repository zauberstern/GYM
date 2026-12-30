# AWS Certified Solutions Architect - Professional Exam Guide (SAP-C02): Answer Key

`CLD-502` · [assignment sheets](sard_wadia.md) · [test forms](sard_wadia.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Access control and multi-account structure

**Opening questions**

1. Yes. SCPs do not apply to the management account, which is one reason to run no workloads in it.
2. No long-lived keys to leak or rotate, one identity per person, access that ends when the central identity is removed, and every assumption of a role is logged.

**The steps left to you**

1. List the SCPs on the path from the root to X and to Y.
2. Check each request against the denies on its path.

Answer: (a) denied by the Region rule inherited from Workloads, (b) allowed, (c) denied by the Sandbox rule, (d) allowed, because the Sandbox rule is not on Y's path.

**Form A**

- **a1.** `s3:CreateBucket` succeeds; `lambda:CreateFunction` is denied. An action must be allowed by an SCP at every level from the root down to the account, and the Prod OU does not allow Lambda. An allow lower down cannot restore what a level above leaves out.
- **a2.** IAM Identity Center connected to the corporate identity provider, with permission sets assigned to groups per account. IAM users in each account mean 40 sets of long-lived credentials per person and no single place to remove a leaver.

**Form B**

- **b1.** (a) Denied: the explicit deny at the OU wins over the account's allow of `s3:*`. (b) Allowed: permitted at the root, the OU and the account. (c) Denied: DynamoDB is not allowed at the account level, and an action must be allowed at every level.
- **b2.** A role in the customer's account that trusts the vendor's account only when the request carries an external ID unique to this customer, with a read-only policy. Without the external ID another customer of the vendor could give the vendor this role's ARN and have the vendor read this customer's data on their behalf (the confused deputy problem).

**Explanation: one point for each**

- It sets the maximum permissions for the accounts under the root or OU it is attached to.
- It never grants access; identity or resource policies must still allow the action.
- It applies to every principal in a member account, including that account's root user, and not to the management account.
- A deny anywhere on the path from root to account wins, and an action must be allowed at every level of the path.
- Typical uses are guardrails: restrict Regions, protect audit logging, forbid leaving the organization.

## u02: Networks and cost visibility across accounts

**Opening questions**

1. Routing decides by destination range. If two VPCs own the same addresses the route tables cannot tell which one a packet is for.
2. It is a single point of failure and it is not encrypted by itself. A Site-to-Site VPN over the internet is the cheap backup, with lower and less predictable throughput.

**The steps left to you**

1. Compute 2 to the power 8.
2. Add the sizes of the six subnets and compare with 4096.
3. Subtract the reserved addresses from 256.

Answer: 256 VPCs. The subnets use 3 x (256 + 1024) = 3840 of 4096 addresses, so they fit. A /24 offers 251 addresses.

**Form A**

- **a1.** The longest matching prefix wins. `10.20.30.7`: virtual private gateway (/24). `10.20.99.1`: peering connection (/16). `10.99.0.1`: transit gateway (/8). `10.0.5.5`: local (/16 beats /8).
- **a2.** Before: 20 x 730 x 0.045 + 3000 x 0.045 = 657.00 + 135.00 = 792.00 USD. After: 65.70 + 135.00 + 3000 x 0.02 = 260.70 USD, saving 531.30 USD. The 18 NAT gateways removed save 591.30 USD of fixed cost, which the extra 0.02 USD per GB uses up at 29565 GB a month.

**Form B**

- **b1.** The longest matching prefix wins. `10.10.5.200`: peering connection (the /22 covers 10.10.4.0 to 10.10.7.255). `10.11.0.9`: virtual private gateway (the /14 covers 10.8 to 10.11). `10.12.0.1`: transit gateway (/8). `8.8.8.8`: NAT gateway (default route).
- **b2.** Before: 18 x 730 x 0.045 + 12000 x 0.045 = 591.30 + 540.00 = 1131.30 USD. After: 98.55 + 540.00 + 12000 x 0.02 = 878.55 USD, saving 252.75 USD. The 15 NAT gateways removed save 492.75 USD of fixed cost, which the extra 0.02 USD per GB uses up at 24637.5 GB a month.

**Explanation: one point for each**

- Peering joins two VPCs directly, is not transitive and has no hourly or processing charge; it suits a few VPCs.
- A transit gateway is a hub with transitive routing and its own route tables for segmentation, billed per attachment hour and per GB; it suits many VPCs and hybrid links.
- PrivateLink exposes one service through an endpoint, not a network, and only in the direction from consumer to provider.
- Peering and transit gateways need ranges that do not overlap; PrivateLink works even when they do.
- The choice follows from the number of VPCs, whether whole networks or one service must be reachable, and the per-GB cost at the expected volume.

## u03: New solutions: security controls, reliability and business continuity

**Opening questions**

1. A data key encrypts the data; a KMS key encrypts the data key. Only the encrypted data key is stored with the data.
2. No. Only the data is replicated and the core pieces exist; the application servers are started at failover.

**The steps left to you**

1. Name the statement needed in K's key policy.
2. Name the statement needed in R's identity policy.
3. Recall who controls the key policy of an AWS managed key.

Answer: K's key policy must allow `kms:Decrypt` to R (or to account B), and R's identity policy must allow `kms:Decrypt` on K. The policy of an AWS managed key cannot be edited, so such objects cannot be shared across accounts until they are encrypted again with a customer managed key.

**Form A**

- **a1.** Option 2: RPO 30 minutes and RTO 5 hours meet both targets. Option 1 fails the RPO (up to 24 hours). It saves (5300 - 650) x 12 = 55800 USD a year against pilot light.
- **a2.** 0.9999 x 0.999 x 0.9995 = 0.99840, so 99.84%, about 69 minutes of downtime in 43200 minutes. Two independent chains: 1 - 0.0016 squared = 99.99974%.

**Form B**

- **b1.** Option 2, pilot light: replication lag of seconds meets the RPO and 40 minutes meets the RTO. Option 1 fails both. It saves (10000 - 5300) x 12 = 56400 USD a year against warm standby.
- **b2.** 0.9995 x 0.995 x 0.9999 = 0.99440, so 99.44%, about 242 minutes of downtime in 43200 minutes. Two copies in parallel give 1 - 0.005 squared = 99.9975% for the tier and 99.94% for the chain, about 27 minutes.

**Explanation: one point for each**

- The RPO fixes how data is protected: backups at an interval, continuous asynchronous replication, or synchronous replication.
- The RTO fixes how much runs in the recovery site beforehand: nothing, data only, a reduced stack, or full capacity.
- The design is the cheapest strategy whose measured values meet both targets.
- The RTO includes detection, the decision to fail over and the switch of traffic, not only the start of servers.
- The values count only if a recovery test has shown them, so failover and failback are automated and rehearsed.

## u04: New solutions: performance, deployment strategy and cost efficiency

**Opening questions**

1. Blue/green. It needs a second full environment for the length of the release.
2. A small share of traffic goes to the new version first; its metrics are watched, and the rest follows only if they stay healthy.

**The steps left to you**

1. Compute the GB-seconds: calls x seconds x GB.
2. Multiply by the price and add the request charge.
3. Compute the instance cost and compare.

Answer: 3000000 GB-seconds cost 50.10 USD, so 56.10 USD in total against 73.00 USD for the instances. The function is cheaper.

**Form A**

- **a1.** Overall rate = 0.5% + 3.5% x share. At 20% it is 1.2%; at 30% it is 1.55%. The alarm fires at the third step, 30% of traffic, at minute 10.
- **a2.** Function: 20.00 USD for requests plus 50000000 GB-seconds x 0.0000167 = 835.00 USD, in total 855.00 USD. Instances: 438.00 USD. The instances are cheaper by 417.00 USD a month.

**Form B**

- **b1.** Overall rate = 1% + 5% x share. At 15% it is 1.75%; at 20% it is 2.0%. The alarm fires at the fourth step, 20% of traffic, at minute 6.
- **b2.** Function: 4.00 USD for requests plus 600000 GB-seconds x 0.0000167 = 10.02 USD, in total 14.02 USD. Instances: 58.40 USD. The function is cheaper by 44.38 USD a month.

**Explanation: one point for each**

- In-place rolling needs no extra environment, lowers capacity during the release unless a batch is added, and rolls back slowly.
- Blue/green keeps full capacity and rolls back by switching traffic, at the price of a second environment for a while.
- Canary limits the damage of a bad version to a small share of users and needs metrics and alarms that can judge it.
- Old and new versions run side by side in every style, so data and interface changes must stay compatible in both directions.
- The choice follows from the stated limits on capacity loss, rollback time and extra cost.

## u05: Continuous improvement of existing solutions

**Opening questions**

1. CloudTrail records API calls: who did what, when and from where. CloudWatch records metrics and logs of how resources behave and raises alarms on them.
2. A deployed resource no longer matches its template or policy because someone changed it by hand. Drift detection on the stack or continuous configuration rules find it.

**The steps left to you**

1. Divide the backlog by the acceptable backlog per worker.
2. Subtract the workers that already run.

Answer: 20 workers are needed; add 12.

**Form A**

- **a1.** Move sessions to a shared store (ElastiCache or DynamoDB); put the upload directory on EFS so that file paths stay the same; run the instances in an Auto Scaling group across at least two Availability Zones behind an Application Load Balancer with health checks. Sticky sessions keep a user on one instance, so the session and the files are still lost when that instance dies.
- **a2.** 20 workers keep up. Clearing 90000 messages in 600 seconds needs another 150 per second, 6 more workers: 26 in total.

**Form B**

- **b1.** Move carts to a shared store (ElastiCache or DynamoDB) so that any instance can serve any user; write invoices to shared storage (EFS for unchanged paths, or S3); then run the instances in an Auto Scaling group across Availability Zones. A longer stickiness period only delays the loss: the cart still disappears when its instance does.
- **b2.** 8 workers keep up. Clearing 48000 messages in 300 seconds needs another 160 per second, 4 more workers: 12 in total.

**Explanation: one point for each**

- Operational excellence: everything deployed from code, with metrics, logs, alarms and runbooks.
- Security: least privilege, encryption at rest and in transit, and detective controls that are watched.
- Reliability: no single point of failure, automatic scaling and recovery, and recovery that has been tested.
- Performance efficiency: resource types that fit the load, measured, with caching where reads repeat.
- Cost optimization: right-sizing, the purchasing option that fits each part, and removal of idle resources.

## u06: Migration and modernization

**Opening questions**

1. Retire, retain, rehost, relocate, repurchase, replatform and refactor.
2. Transfer time is volume divided by usable bandwidth; for tens of terabytes that can be weeks, longer than the deadline, and the link is shared with production traffic.

**The steps left to you**

1. Check which option changes the database engine and what that means for the code.
2. Pick the option that meets all three constraints.

Answer: Replatform to RDS for SQL Server: same engine, so no code change, and the service takes over patching and backups. Refactoring to another engine means converting schema and code, which breaks the second and third constraints.

**Form A**

- **a1.** $1.6 \times 10^{15}$ bits at $3.5 \times 10^{8}$ bits per second take 4571429 seconds, about 52.9 days, so the link is not enough. Meeting 14 days needs $1.6 \times 10^{15} / (14 \times 86400 \times 0.7)$, about 1.89 Gbps; otherwise offline transfer devices.
- **a2.** Convert the schema and code objects with the AWS Schema Conversion Tool; run an AWS Database Migration Service task with full load and ongoing change data capture; validate; when the lag is near zero stop writes, let it drain and switch the application. An export and import needs writes stopped for the whole copy, which is hours, and does not convert the schema.

**Form B**

- **b1.** $2.4 \times 10^{14}$ bits at $10^{8}$ bits per second take 2400000 seconds, about 27.8 days, so the link is not enough. Meeting 10 days needs $2.4 \times 10^{14} / (864000 \times 0.5)$, about 556 Mbps.
- **b2.** Run an AWS Database Migration Service task with full load and ongoing change data capture (native binary log replication also works); validate; when the lag is near zero stop writes, let it drain and switch the application. No schema conversion is needed because source and target are the same engine. A dump and restore alone needs writes stopped for the whole copy, far longer than 10 minutes.

**Explanation: one point for each**

- Retire and retain: switch the workload off, or leave it where it is for now.
- Rehost and relocate: move it unchanged, onto EC2 or onto the same virtualization platform in the cloud.
- Repurchase: replace it with a bought product, usually software as a service.
- Replatform changes a component to a managed service without changing the core of the application; refactor redesigns the application for cloud services.
- The decision weighs deadline and risk against the running cost and agility gained: rehost is fastest, refactor gains most and costs most.
