# AWS Certified Solutions Architect Associate SAA-C03: Tutorials Dojo Study Guide and Cheat Sheets: Test Forms

`CLD-502` · [assignment sheets](bonso_saa.md) · [answer key](bonso_saa.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Secure architectures: policy evaluation and network filters

`CLD-502/bonso_saa/u01`

**Form A**

- **a1.** Role R in account A has an identity policy that allows `s3:GetObject` on `arn:aws:s3:::shared-data/*`. The bucket `shared-data` belongs to account B and its bucket policy mentions no principal from account A. Objects are not encrypted with a customer key. Can R read an object? If not, name the smallest change that fixes it and say why widening R's policy to `s3:*` does not.
- **a2.** A web server sits in a public subnet. Its security group allows inbound TCP 443 from `0.0.0.0/0`. The subnet's network ACL allows inbound TCP 443 from `0.0.0.0/0` and outbound TCP 443 to `0.0.0.0/0`, and denies everything else. Clients time out. Why, and what is the fix? Why would a new outbound rule on the security group not help?

**Form B**

- **b1.** A queue in account B has a queue policy that allows `sqs:SendMessage` to the principal `arn:aws:iam::111111111111:root`, where 111111111111 is account A. Role R in account A has no SQS statement in its identity policies. Can R send a message to the queue? If not, name the smallest change and say why allowing more actions in the queue policy does not help.
- **b2.** An instance in a private subnet calls an external HTTPS API through a NAT gateway. The private subnet's network ACL allows outbound TCP 443 to `0.0.0.0/0`, and inbound it allows only TCP 443 from the VPC range. Calls time out. Why, and what is the fix? Why would an inbound rule for 443 on the instance's security group not help?

**Explain (both forms).** Explain how AWS decides whether a request is allowed when identity policies, a resource policy, a permissions boundary and an SCP are all present.

## u02: VPC routing, endpoints, DNS and load balancing

`CLD-502/bonso_saa/u02`

**Form A**

- **a1.** VPCs A `10.0.0.0/16`, B `10.1.0.0/16` and C `10.2.0.0/16` have peering connections A to B and B to C with correct routes. A ping from A to C fails. Why? Give two fixes, and say how many connections each fix needs if the estate grows to 20 VPCs that must all reach each other.
- **a2.** Instances in two Availability Zones send messages to SQS through a NAT gateway that stays for other traffic. Stated prices: NAT processing 0.045 USD per GB; an interface endpoint costs 0.01 USD per hour in each Availability Zone and 0.01 USD per GB; a month has 730 hours. Above what monthly volume is an interface endpoint in both zones cheaper than the NAT path, and what is saved at 1000 GB?

**Form B**

- **b1.** A hub VPC has a Site-to-Site VPN to the data centre and is peered with spoke VPCs S1 and S2. Can an instance in S1 reach the data centre through the hub's VPN? If not, name the fix, and say how many connections a full mesh of the hub and 12 spokes would need compared with the fix.
- **b2.** Instances in three Availability Zones call a service through a NAT gateway that stays for other traffic. Stated prices: NAT processing 0.048 USD per GB; an interface endpoint costs 0.011 USD per hour in each Availability Zone and 0.01 USD per GB; a month has 720 hours. Above what monthly volume is an interface endpoint in all three zones cheaper, and which path is cheaper at 400 GB?

**Explain (both forms).** Explain the difference between a gateway endpoint and an interface endpoint and when each is the right choice.

## u03: Resilient architectures: recovery targets, scaling and decoupling

`CLD-502/bonso_saa/u03`

**Form A**

- **a1.** A service needs 6 instances to carry peak load and must still carry it after losing one Availability Zone. How many instances must run, spread evenly, in 3 zones and in 2 zones? Which layout is cheaper?
- **a2.** An order service publishes each order event once. Billing, shipping and analytics must each receive every event, work at their own pace, and a failure in one must not block the others. Which design, and why does one SQS queue read by all three fail?

**Form B**

- **b1.** A service needs 8 instances to carry peak load and must still carry it after losing one Availability Zone. How many instances must run, spread evenly, in 2 zones and in 4 zones? Which layout is cheaper?
- **b2.** A ledger service receives about 50 updates per second. Updates for the same account must be applied in the order sent and none may be applied twice; updates for different accounts may run in parallel. Which queue design, and why does a standard SQS queue fail?

**Explain (both forms).** Explain the four disaster recovery strategies on AWS in order of cost and what each gives for RTO and RPO.

## u04: High-performing architectures: storage, database capacity and the edge

`CLD-502/bonso_saa/u04`

**Form A**

- **a1.** One read capacity unit gives one strongly consistent read per second of an item up to 4 KB, or two eventually consistent reads; one write capacity unit gives one write per second of an item up to 1 KB; item sizes round up. Items are 2.5 KB. The table must serve 400 eventually consistent reads, 80 strongly consistent reads and 30 writes per second. How many read and write capacity units?
- **a2.** A game uses its own UDP protocol to servers behind Network Load Balancers in two Regions. Players need the nearest healthy Region, failover within seconds, and customers' firewalls allow-list fixed IP addresses. Which service goes in front, and why not CloudFront?

**Form B**

- **b1.** One read capacity unit gives one strongly consistent read per second of an item up to 4 KB, or two eventually consistent reads; one write capacity unit gives one write per second of an item up to 1 KB; item sizes round up. Items are 5 KB. The table must serve 600 eventually consistent reads, 50 strongly consistent reads and 40 writes per second. How many read and write capacity units?
- **b2.** A site serves images and style sheets over HTTPS from one S3 bucket to users on four continents. Distant users see slow pages, and the team also wants fewer requests to reach the bucket. Which service goes in front, and why not AWS Global Accelerator?

**Explain (both forms).** Explain how to choose between EBS, EFS, S3 and instance store for a workload.

## u05: Cost-optimized architectures: purchasing options and storage classes

`CLD-502/bonso_saa/u05`

**Form A**

- **a1.** A service runs 20 instances all the time and 12 more for 10 hours every day of a 30-day month (720 hours). On demand costs 0.20 USD per hour; a commitment gives 35% off every committed hour, used or not. How many instances should be committed, and what is the monthly cost?
- **a2.** 40000 GB are kept for a year. The standard class costs 0.023 USD per GB-month. An archive class costs 0.004 USD per GB-month plus 0.03 USD per GB retrieved. 2% is retrieved each month. What is the monthly cost of each, and at what monthly retrieval share would they cost the same?

**Form B**

- **b1.** A service runs 8 instances all the time and 10 more for 18 hours every day of a 30-day month (720 hours). On demand costs 0.50 USD per hour; a commitment gives 30% off every committed hour, used or not. How many instances should be committed, and what is the monthly cost?
- **b2.** 25000 GB sit in a standard class at 0.025 USD per GB-month. An infrequent-access class costs 0.010 USD per GB-month plus 0.02 USD per GB retrieved. 60% of the data is read each month. What is the monthly cost of each, and at what monthly retrieval share would they cost the same?

**Explain (both forms).** Explain how to match EC2 purchasing options to the parts of a workload.
