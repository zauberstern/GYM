# AWS Certified Solutions Architect Associate SAA-C03: Tutorials Dojo Study Guide and Cheat Sheets: Assignment Sheets

`CLD-502` · Jon Bonso · Tutorials Dojo e-book for SAA-C03, 2022, 288 pages; sections are not numbered, so pointers use section titles · [course reading page](README.md) · [test forms](bonso_saa.tests.md) · [answer key](bonso_saa.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Secure architectures: policy evaluation and network filters

`CLD-502/bonso_saa/u01` · read: Sections AWS IAM (all four subsections, ending with IAM Policy Evaluation Logic), AWS Key Management Service, AWS Web Application Firewall and AWS CloudTrail; in the Amazon EC2 section, Security Groups And Network Access Control Lists · 6 hours

The edition's own exercises: The sample questions in the section Sample SAA-C03 Practice Test Questions that concern IAM and network filters

**Before reading, attempt these two questions.**

1. An IAM user has one policy that allows `s3:*` on all resources and a second policy that denies `s3:DeleteObject` on the bucket `logs`. Can the user delete an object in `logs`?
2. A security group allows inbound TCP 443 from `0.0.0.0/0` and every outbound rule has been removed. Can the instance answer an HTTPS request from a client?

**Worked example.** An IAM user has an identity policy that allows `s3:GetObject` and `s3:PutObject` on `arn:aws:s3:::reports/*`. A permissions boundary on the user allows `s3:GetObject` and `ec2:Describe*` on all resources. The bucket is in the same account, has no bucket policy, and no SCP applies. Can the user read an object in `reports`? Can the user write one?

1. No policy contains an explicit deny, so the decision rests on the allows.
2. With a permissions boundary the effective permissions are the actions allowed by both the identity policy and the boundary.
3. `s3:GetObject` is in both. `s3:PutObject` is only in the identity policy, so it is implicitly denied.

Answer: Read is allowed; write is denied.

**Now you, with some steps given.** One SCP is the only SCP in effect at every level from the organization root to a member account, and it allows only `s3:*` and `dynamodb:*`. A role in that account has `AdministratorAccess`. Can the role (a) launch an EC2 instance, (b) put an item into a DynamoDB table? (c) A statement denying `dynamodb:DeleteTable` is added to the SCP. Can the role delete a table?

1. An SCP grants nothing; it sets the most that identity policies in the account can grant.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how AWS decides whether a request is allowed when identity policies, a resource policy, a permissions boundary and an SCP are all present.

Sit it: `make sit UNIT=CLD-502/bonso_saa/u01`

<a id="u02"></a>

## u02: VPC routing, endpoints, DNS and load balancing

`CLD-502/bonso_saa/u02` · read: Sections Amazon VPC (all subsections), Amazon Route 53, AWS Elastic Load Balancing, AWS Direct Connect, and in the comparison section Interface Endpoint vs Gateway Endpoint vs Gateway Load Balancer Endpoint · 6 hours

**Before reading, attempt these two questions.**

1. What makes a subnet a public subnet?
2. VPC A is peered with B, and B with C. Can an instance in A reach an instance in C through B?

**Worked example.** A VPC `10.0.0.0/16` has a public subnet whose route table sends `0.0.0.0/0` to an internet gateway, and a private subnet whose route table sends `0.0.0.0/0` to a NAT gateway in the public subnet. Instance P is in the private subnet with no public address. Can P download patches from the internet? Can a host on the internet open a connection to P?

1. Outbound: P's default route leads to the NAT gateway, which has a public address and a route to the internet gateway, so the request leaves and the reply is translated back.
2. Inbound: P has no public address and no route from the internet gateway leads to it; a NAT gateway only passes replies to connections opened from inside.

Answer: P can download patches. A host on the internet cannot open a connection to P.

**Now you, with some steps given.** Instances in private subnets upload 2000 GB a month to S3 in the same Region through a NAT gateway. Stated prices: NAT gateway 0.045 USD per hour and 0.045 USD per GB processed; a gateway endpoint for S3 has no charge. The NAT gateway stays for other traffic. How much does adding the gateway endpoint save per month?

1. The hourly NAT charge does not change, because the gateway stays.

1 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain the difference between a gateway endpoint and an interface endpoint and when each is the right choice.

Sit it: `make sit UNIT=CLD-502/bonso_saa/u02`

<a id="u03"></a>

## u03: Resilient architectures: recovery targets, scaling and decoupling

`CLD-502/bonso_saa/u03` · read: Sections Disaster Recovery in AWS (under AWS Basics), Amazon EC2 Auto Scaling, Amazon RDS High Availability and Fault Tolerance, Amazon Aurora, Amazon Simple Notification Service, Amazon Simple Queue Service and Amazon Kinesis; in the Route 53 section, Active-Active Failover and Active-Passive Failover · 6 hours

**Before reading, attempt these two questions.**

1. Define RTO and RPO in one sentence each.
2. An RDS database has a Multi-AZ standby and a read replica. Which one is for availability and which for read scaling, and how do they replicate?

**Worked example.** A workload needs RTO 1 hour and RPO 5 minutes at the lowest cost. Restoring its 500 GB database from a snapshot has been measured at 6 hours. Options: (A) nightly snapshots copied to a second Region; (B) pilot light: a cross-Region read replica runs all the time and the application tier is launched from templates at failover, measured at 40 minutes; (C) warm standby with a reduced fleet always running; (D) active-active in two Regions. Which option?

1. A: RPO is up to 24 hours and RTO at least 6 hours, so it fails both targets.
2. B: the replica lags by seconds, so RPO holds, and 40 minutes is inside the RTO.
3. C and D also meet the targets but keep more compute running, so they cost more than B.

Answer: B, pilot light.

**Now you, with some steps given.** Orders arrive in an SQS queue at 300 messages per second for 10 minutes. Five workers each process 20 messages per second. How large is the backlog when the peak ends, and how long does it take to drain if arrivals then fall to 40 per second?

1. During the peak the queue grows by 300 - 100 = 200 messages per second.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain the four disaster recovery strategies on AWS in order of cost and what each gives for RTO and RPO.

Sit it: `make sit UNIT=CLD-502/bonso_saa/u03`

<a id="u04"></a>

## u04: High-performing architectures: storage, database capacity and the edge

`CLD-502/bonso_saa/u04` · read: Sections Amazon EC2 (instance types, storage with highest IOPS, placement groups), Amazon Elastic Block Store, Amazon Elastic File System, Amazon FSx, Amazon Simple Storage Service, Amazon DynamoDB (including Caching with DynamoDB DAX), Amazon CloudFront and AWS Global Accelerator; in the comparison section, Amazon S3 vs EBS vs EFS and AWS Global Accelerator vs Amazon CloudFront · 5 hours

**Before reading, attempt these two questions.**

1. Twenty Linux instances in three Availability Zones must read and write the same directory tree at the same time. Which storage service fits, and why not EBS or S3?
2. What does a read cache in front of a database improve, and what does it cost?

**Worked example.** One read capacity unit gives one strongly consistent read per second of an item up to 4 KB, or two eventually consistent reads; one write capacity unit gives one write per second of an item up to 1 KB; item sizes round up. A table holds items of 6 KB and must serve 100 strongly consistent reads and 20 writes per second. How many read and write capacity units are needed?

1. A 6 KB item needs 2 read units per strongly consistent read (6 / 4 rounded up), so 100 x 2 = 200 read units.
2. A 6 KB item needs 6 write units per write, so 20 x 6 = 120 write units.

Answer: 200 read capacity units and 120 write capacity units.

**Now you, with some steps given.** One read capacity unit gives one strongly consistent read per second of an item up to 4 KB, or two eventually consistent reads; one write capacity unit gives one write per second of an item up to 1 KB; item sizes round up. A table holds items of 9 KB and must serve 300 eventually consistent reads and 50 writes per second. How many read and write capacity units are needed?

1. A 9 KB item rounds up to 3 blocks of 4 KB for reading.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how to choose between EBS, EFS, S3 and instance store for a workload.

Sit it: `make sit UNIT=CLD-502/bonso_saa/u04`

<a id="u05"></a>

## u05: Cost-optimized architectures: purchasing options and storage classes

`CLD-502/bonso_saa/u05` · read: Sections AWS Pricing (under AWS Basics), Instance Purchasing Options (in the Amazon EC2 section), S3 Standard vs S3 Standard-IA vs S3 One Zone-IA vs S3 Intelligent Tiering, Amazon S3 Pricing Details, Amazon S3 Glacier, and the section Comparison of AWS Services and Features · 5 hours

**Before reading, attempt these two questions.**

1. A nightly batch job can be stopped and restarted at any point without losing work. Which EC2 purchasing option fits, and what is the risk?
2. Why can moving many small, short-lived objects to an infrequent-access storage class raise the bill?

**Worked example.** A service runs 10 instances all the time and 6 more for 8 hours on each of 22 working days. The on-demand price is 0.10 USD per hour. A one-year commitment gives 40% off for every committed hour, used or not. A month has 730 hours. How many instances should be committed, and what is the monthly cost?

1. A committed instance costs 60% of on-demand for all 730 hours, so it pays only if the instance runs more than 60% of the time.
2. The 10 baseline instances run 100% of the time: commit them, 10 x 730 x 0.06 = 438.00 USD.
3. The 6 peak instances run 176 of 730 hours, 24%: leave them on demand, 6 x 176 x 0.10 = 105.60 USD.

Answer: Commit 10 instances: 543.60 USD a month (committing all 16 would cost 700.80 USD; all on demand 835.60 USD).

**Now you, with some steps given.** 10000 GB of logs sit in a standard class at 0.023 USD per GB-month. An infrequent-access class costs 0.0125 USD per GB-month plus 0.01 USD per GB retrieved. 5% of the data is read each month. What does each class cost per month, and what is saved?

1. Standard: 10000 x 0.023 = 230.00 USD.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how to match EC2 purchasing options to the parts of a workload.

Sit it: `make sit UNIT=CLD-502/bonso_saa/u05`
