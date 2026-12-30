# AWS Certified Solutions Architect Associate SAA-C03: Tutorials Dojo Study Guide and Cheat Sheets: Answer Key

`CLD-502` · [assignment sheets](bonso_saa.md) · [test forms](bonso_saa.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Secure architectures: policy evaluation and network filters

**Opening questions**

1. No. An explicit deny overrides every allow.
2. Yes. Security groups are stateful, so the reply to an allowed inbound connection leaves without an outbound rule.

**The steps left to you**

1. Check each action against the SCP's allow list.
2. For (c), apply the rule for an explicit deny.

Answer: (a) No, EC2 is not on the allow list. (b) Yes. (c) No, the explicit deny wins over the administrator policy.

**Form A**

- **a1.** No. Access across accounts needs an allow on both sides: the identity policy in A and a resource policy in B. The fix is a bucket policy statement in B that allows `s3:GetObject` to role R (or to account A). Widening R's own policy fails because account A cannot grant access to a resource that account B owns.
- **a2.** A network ACL is stateless. The reply leaves from port 443 to the client's ephemeral port, and the outbound rule only allows destination port 443. Add an outbound ACL rule allowing TCP to ports 1024 to 65535. The security group is stateful and already lets the reply out, so changing it does nothing.

**Form B**

- **b1.** No. The queue policy lets account A use the queue, but a role in A still needs an identity policy that allows `sqs:SendMessage` on that queue's ARN; across accounts both sides must allow. Adding actions to the queue policy fails because account B's half is already in place and the missing half is in account A.
- **b2.** The reply arrives with source port 443 and the instance's ephemeral port as destination, and its source address is still the external server. The stateless ACL has no inbound rule for that. Add an inbound ACL rule allowing TCP ports 1024 to 65535 from `0.0.0.0/0`. The security group is stateful and already accepts replies to connections the instance opened.

**Explanation: one point for each**

- Everything starts as denied; a request needs an allow that applies to it.
- An explicit deny in any of the policies ends the evaluation with a deny.
- An SCP and a permissions boundary never grant anything; they only cap what identity policies can grant.
- Inside one account an allow from an identity policy, within those caps, is enough, and a resource policy can also grant access to a principal it names.
- Across accounts both the caller's identity policy and the resource's policy must allow the action.

## u02: VPC routing, endpoints, DNS and load balancing

**Opening questions**

1. Its route table has a route to an internet gateway. An instance in it still needs a public address to be reached from outside.
2. No. Peering is not transitive. A and C need their own peering connection, or all three attach to a transit gateway.

**The steps left to you**

1. Multiply the volume that no longer passes the NAT gateway by the per-GB price.

Answer: 2000 x 0.045 = 90 USD a month.

**Form A**

- **a1.** Peering is not transitive, so B does not forward between A and C. Fix 1: peer A with C; for 20 VPCs a full mesh needs 20 x 19 / 2 = 190 peering connections. Fix 2: a transit gateway; 20 attachments. The transit gateway is the one that scales.
- **a2.** The endpoint's fixed cost is 2 x 730 x 0.01 = 14.60 USD and it saves 0.035 USD per GB, so it is cheaper above 14.60 / 0.035 = 417 GB. At 1000 GB: NAT 45.00 USD, endpoint 14.60 + 10.00 = 24.60 USD, saving 20.40 USD.

**Form B**

- **b1.** No. A peering connection does not let the peer use the other VPC's VPN, Direct Connect, internet gateway or NAT gateway. The fix is a transit gateway with the VPN and every VPC attached. A full mesh of 13 VPCs needs 13 x 12 / 2 = 78 peering connections and still would not carry the VPN traffic; the transit gateway needs 13 VPC attachments and one VPN attachment.
- **b2.** Fixed cost 3 x 720 x 0.011 = 23.76 USD; saving 0.038 USD per GB; break-even 23.76 / 0.038 = 625 GB. At 400 GB the NAT path costs 19.20 USD and the endpoint 23.76 + 4.00 = 27.76 USD, so the NAT path is cheaper.

**Explanation: one point for each**

- A gateway endpoint is a target in the route table and exists for S3 and DynamoDB only.
- It has no hourly or per-GB charge, so it is the default for S3 and DynamoDB traffic from inside the VPC.
- An interface endpoint is a network interface with a private address in a subnet, available for most services, and is billed per hour per Availability Zone and per GB.
- A gateway endpoint serves only the VPC it is in; an interface endpoint can also be reached from on-premises networks and peered VPCs through its private address.
- Both keep the traffic off the internet and off the NAT gateway, and an endpoint policy can restrict what is reachable through either.

## u03: Resilient architectures: recovery targets, scaling and decoupling

**Opening questions**

1. RTO is the longest acceptable time from failure until service is restored. RPO is the longest acceptable span of data loss, measured back from the moment of failure.
2. The Multi-AZ standby is for availability: synchronous replication and automatic failover. The read replica is for read scaling: asynchronous replication, and it becomes a primary only by promotion.

**The steps left to you**

1. Multiply the growth rate by the 600 seconds of the peak.
2. Divide the backlog by the net drain rate after the peak.

Answer: Backlog 120000 messages; the net drain rate is 60 per second, so it clears in 2000 seconds, about 33 minutes. No order is lost, it only waits.

**Form A**

- **a1.** 3 zones: 3 per zone, 9 in total, so 6 remain (50% extra). 2 zones: 6 per zone, 12 in total (100% extra). Three zones are cheaper.
- **a2.** An SNS topic that fans out to three SQS queues, one per consumer, each with a dead-letter queue. With a single queue each message goes to only one of the consumers, so two of the three would miss it.

**Form B**

- **b1.** 2 zones: 8 per zone, 16 in total. 4 zones: 3 per zone, 12 in total, so 9 remain after a loss. Four zones are cheaper.
- **b2.** An SQS FIFO queue with the account number as message group ID and deduplication switched on. A standard queue delivers at least once and only in best-effort order, so an update can arrive twice or out of order.

**Explanation: one point for each**

- Backup and restore: cheapest; RPO equals the backup interval and RTO is the restore time, usually hours.
- Pilot light: data is replicated continuously and compute is switched off until failover; RPO of seconds to minutes, RTO of tens of minutes.
- Warm standby: a reduced copy of the whole stack runs all the time and is scaled up at failover; RTO of minutes.
- Multi-site active-active: full capacity in both places serving traffic; RTO near zero at the highest cost.
- The choice is the cheapest strategy that meets both stated targets; RPO is fixed by how data is copied, RTO by how much is already running.

## u04: High-performing architectures: storage, database capacity and the edge

**Opening questions**

1. EFS, a shared file system that many instances in several zones can mount. An EBS volume belongs to one zone and normally one instance; S3 is object storage behind an API, not a POSIX file system.
2. It lowers latency and database load for reads that repeat. It does nothing for writes and can return stale data until an entry expires or is invalidated.

**The steps left to you**

1. Halve the read units because the reads are eventually consistent.
2. Compute the write units from the size in whole KB.

Answer: 450 read capacity units (300 x 3 / 2) and 450 write capacity units (50 x 9).

**Form A**

- **a1.** Reads: one 4 KB block per item, so 400 / 2 + 80 = 280 read units. Writes: 2.5 KB rounds up to 3, so 30 x 3 = 90 write units.
- **a2.** AWS Global Accelerator: fixed anycast addresses, UDP and TCP, and routing to the nearest healthy endpoint. CloudFront is a cache for HTTP and HTTPS content; it does not carry a custom UDP protocol and does not give fixed addresses.

**Form B**

- **b1.** Reads: 5 KB is 2 blocks, so 600 x 2 / 2 + 50 x 2 = 700 read units. Writes: 40 x 5 = 200 write units.
- **b2.** Amazon CloudFront: it caches the objects at edge locations, so distant users are served nearby and most requests never reach the origin. Global Accelerator only improves the network path; it caches nothing, so every request still goes to the bucket's Region.

**Explanation: one point for each**

- EBS: a block device for one instance in one Availability Zone, with low latency; for boot volumes and databases.
- EFS: a shared file system that many instances in several zones mount at once and that grows on its own.
- S3: object storage behind an API, with the lowest price per GB and no practical size limit; objects are replaced whole, not edited in place.
- Instance store: the fastest local disk, lost when the instance stops; only for scratch data or data replicated elsewhere.
- The deciding questions are the access pattern (block, shared file or object), how many clients write at once, and the latency and durability required.

## u05: Cost-optimized architectures: purchasing options and storage classes

**Opening questions**

1. Spot capacity: the largest discount, and the instances can be reclaimed at short notice, which this job tolerates.
2. Such classes charge for retrieval per GB, bill a minimum object size and bill a minimum storage duration, so small, short-lived or often-read objects cost more than in the standard class.

**The steps left to you**

1. Compute the storage charge in the infrequent-access class.
2. Add the retrieval charge for 500 GB.

Answer: Infrequent access: 125.00 + 5.00 = 130.00 USD, a saving of 100.00 USD a month.

**Form A**

- **a1.** Break-even use is 65%. The peak instances run 300 of 720 hours (41.7%), so only the 20 baseline instances are committed: 20 x 720 x 0.13 = 1872.00 USD plus 12 x 300 x 0.20 = 720.00 USD, in total 2592.00 USD. Committing all 32 would cost 2995.20 USD.
- **a2.** Standard 920.00 USD. Archive 160.00 + 800 x 0.03 = 184.00 USD, a saving of 736.00 USD. They are equal when 0.03 x share = 0.019, a retrieval share of 63.3% a month.

**Form B**

- **b1.** Break-even use is 70%. The peak instances run 540 of 720 hours (75%), so all 18 are committed: 18 x 720 x 0.35 = 4536.00 USD. Committing only the 8 baseline instances would cost 2016.00 + 10 x 540 x 0.50 = 4716.00 USD.
- **b2.** Standard 625.00 USD. Infrequent access 250.00 + 15000 x 0.02 = 550.00 USD, a saving of 75.00 USD. They are equal when 0.02 x share = 0.015, a retrieval share of 75% a month.

**Explanation: one point for each**

- A commitment (Reserved Instances or Savings Plans) fits the steady baseline and is paid whether the capacity is used or not.
- On demand fits short or unpredictable peaks where a commitment would sit idle.
- Spot fits interruptible, fault-tolerant work and gives the largest discount, with the risk of losing the instance at short notice.
- A commitment pays off only above a break-even use of one minus the discount.
- Right-size and scale automatically first, so that the commitment covers what is really needed.
