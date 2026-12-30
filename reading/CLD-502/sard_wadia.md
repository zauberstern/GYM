# AWS Certified Solutions Architect - Professional Exam Guide (SAP-C02): Assignment Sheets

`CLD-502` · Patrick Sard and Yohan Wadia · Packt, 2024, first edition · [course reading page](README.md) · [test forms](sard_wadia.tests.md) · [answer key](sard_wadia.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Access control and multi-account structure

`CLD-502/sard_wadia/u01` · read: Chapter 1 (Determining an Authentication and Access Control Strategy for Complex Organizations) and Chapter 3 (Designing a Multi-Account AWS Environment for Complex Organizations) · 5 hours

The edition's own exercises: The online practice questions for these chapters, reached as described in the closing chapter Accessing the Online Practice Resources

**Before reading, attempt these two questions.**

1. An SCP that denies `ec2:*` is attached to the organization root. Can an administrator in the management account still launch instances there?
2. Why give people access to other accounts through roles with temporary credentials and not through an IAM user in each account?

**Worked example.** User U in account A has an identity policy allowing `sts:AssumeRole` on role R in account B. R's trust policy allows the principal account A with the condition that `aws:MultiFactorAuthPresent` is true. U has signed in without MFA and calls `AssumeRole`. What happens, and what can U do in account B once the call succeeds?

1. Across accounts both sides must allow: U's identity policy does.
2. The trust policy's allow applies only when the condition holds; without MFA it does not match, so there is no allow on B's side and the call is denied.
3. After signing in with MFA the call succeeds, and the session has exactly R's permissions; U's permissions in account A do not come along.

Answer: Denied without MFA. With MFA, U acts in B with role R's permissions only.

**Now you, with some steps given.** The root has `FullAWSAccess`. OU Workloads has `FullAWSAccess` and an SCP denying `ec2:RunInstances` unless `aws:RequestedRegion` is `eu-central-1` or `eu-west-1`. Its child OU Sandbox has `FullAWSAccess` and an SCP denying `iam:CreateUser`. Account X is in Sandbox, account Y directly in Workloads. An administrator role tries: (a) X launches an instance in `us-east-1`, (b) X launches one in `eu-west-1`, (c) X creates an IAM user, (d) Y creates an IAM user. Which succeed?

1. A deny in an SCP is inherited by every OU and account below it.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain what a service control policy can and cannot do.

Sit it: `make sit UNIT=CLD-502/sard_wadia/u01`

<a id="u02"></a>

## u02: Networks and cost visibility across accounts

`CLD-502/sard_wadia/u02` · read: Chapter 2 (Designing Networks for Complex Organizations) and Chapter 4 (Ensuring Cost Optimization) · 5 hours

The edition's own exercises: The online practice questions for these chapters, reached as described in the closing chapter Accessing the Online Practice Resources

**Before reading, attempt these two questions.**

1. Why must VPCs that are joined through a transit gateway have ranges that do not overlap?
2. What are two weaknesses of a single Direct Connect connection, and what is a cheap backup for it?

**Worked example.** A company replicates 2 Gbps steadily to AWS, needs consistent latency, and the link must survive the loss of one Direct Connect location. Assume one VPN tunnel carries at most 1.25 Gbps. Options: (A) one 10 Gbps Direct Connect connection; (B) two Direct Connect connections at two locations; (C) one Direct Connect connection with a VPN as backup; (D) VPN only. Which option?

1. A fails: one connection at one location is lost with that location.
2. C and D fail: a VPN tunnel cannot carry 2 Gbps, and latency over the internet is not consistent.
3. B keeps full, predictable capacity when one location is lost, provided each connection alone can carry 2 Gbps.

Answer: B, two Direct Connect connections at two locations.

**Now you, with some steps given.** An organization reserves `10.64.0.0/12` for AWS and gives each account one `/20` VPC. How many VPCs fit? Each VPC gets a public `/24` and a private `/22` in each of 3 Availability Zones. Does that fit in a `/20`, and how many instance addresses does a `/24` subnet offer if AWS reserves 5 addresses in every subnet?

1. Going from a /12 to a /20 leaves 8 bits to number the VPCs.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain when to connect VPCs in different accounts with VPC peering, with a transit gateway, and with PrivateLink.

Sit it: `make sit UNIT=CLD-502/sard_wadia/u02`

<a id="u03"></a>

## u03: New solutions: security controls, reliability and business continuity

`CLD-502/sard_wadia/u03` · read: Chapter 5 (Determining Security Requirements and Controls), Chapter 6 (Meeting Reliability Requirements) and Chapter 7 (Ensuring Business Continuity) · 5 hours

The edition's own exercises: The online practice questions for these chapters, reached as described in the closing chapter Accessing the Online Practice Resources

**Before reading, attempt these two questions.**

1. In envelope encryption, which key encrypts the data and which key encrypts that key, and what is stored next to the data?
2. In a pilot light setup, are the application servers running in the recovery Region?

**Worked example.** A workload needs RTO 30 minutes and RPO 1 minute. Measured options for a second Region, with monthly cost: backup and restore, 500 USD, RTO 8 hours, RPO 24 hours; pilot light, 5300 USD, RTO 45 minutes, RPO seconds; warm standby, 10000 USD, RTO 10 minutes, RPO seconds; active-active, 25000 USD, RTO near zero. Which option?

1. Backup and restore fails both targets.
2. Pilot light meets the RPO, and its 45 minutes miss the 30-minute RTO.
3. Warm standby and active-active meet both; warm standby costs 15000 USD a month less.

Answer: Warm standby.

**Now you, with some steps given.** Objects in a bucket in account A are encrypted with a customer managed KMS key K in account A. Role R in account B is allowed `s3:GetObject` by the bucket policy and by its own identity policy, and still gets an access denied error. What is missing? What changes if the objects were encrypted with the AWS managed key for S3?

1. Reading the object also needs `kms:Decrypt` on K, and K is in another account.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how to turn a stated RTO and RPO into a disaster recovery design.

Sit it: `make sit UNIT=CLD-502/sard_wadia/u03`

<a id="u04"></a>

## u04: New solutions: performance, deployment strategy and cost efficiency

`CLD-502/sard_wadia/u04` · read: Chapter 8 (Meeting Performance Objectives), Chapter 9 (Establishing a Deployment Strategy) and Chapter 10 (Designing for Cost Efficiency) · 4 hours

The edition's own exercises: The online practice questions for these chapters, reached as described in the closing chapter Accessing the Online Practice Resources

**Before reading, attempt these two questions.**

1. Which deployment style keeps full capacity during the release and allows rollback by switching traffic back, and what does it cost?
2. What is a canary release?

**Worked example.** A service runs on 40 instances. During a release the capacity must never fall below 40 and rollback must take under a minute; extra cost during the release hour is accepted. Options: in-place rolling update in batches of 10; rolling update with an additional batch of 10; blue/green. Which option?

1. In-place rolling takes 10 instances out at a time, so capacity falls to 30.
2. Rolling with an additional batch keeps 40 in service, but rollback means deploying the old version again batch by batch, which takes far longer than a minute.
3. Blue/green starts 40 new instances beside the old ones and moves traffic at the load balancer; rollback is moving it back.

Answer: Blue/green.

**Now you, with some steps given.** Stated prices: 0.20 USD per million requests and 0.0000167 USD per GB-second of configured memory. A function is configured with 512 MB, runs 200 ms and is called 30 million times a month. What does it cost per month, and is that cheaper than 2 instances at 0.05 USD per hour for 730 hours?

1. Requests: 30 x 0.20 = 6.00 USD.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain the trade-offs between in-place rolling, blue/green and canary deployments.

Sit it: `make sit UNIT=CLD-502/sard_wadia/u04`

<a id="u05"></a>

## u05: Continuous improvement of existing solutions

`CLD-502/sard_wadia/u05` · read: Chapters 11 to 16: Improving Operational Excellence, Improving Reliability, Improving Performance, Improving Security, Improving Deployment, and Exploring Opportunities for Cost Optimization · 5 hours

The edition's own exercises: The online practice questions for these chapters, reached as described in the closing chapter Accessing the Online Practice Resources

**Before reading, attempt these two questions.**

1. What does CloudTrail record, and what does CloudWatch record?
2. What is configuration drift, and how is it found?

**Worked example.** A fleet of 30 instances of a type with 8 vCPU costs 0.40 USD per hour each and peaks at 30% CPU. A type with 4 vCPU costs 0.20 USD and one with 2 vCPU costs 0.10 USD. The target is a peak below 70%. Which type should the fleet move to, and what is saved in a 730-hour month?

1. Halving the vCPU doubles the peak load: 60% on 4 vCPU, which is under the target.
2. Halving again gives 120%, which is impossible.
3. Saving on the 4 vCPU type: 30 x 0.20 x 730.

Answer: The 4 vCPU type, saving 4380 USD a month.

**Now you, with some steps given.** A worker fleet scales on queue backlog. The queue holds 12000 messages, one worker processes 10 messages per second, and a message may wait at most 60 seconds. Eight workers run. How many workers are needed, and how many must be added?

1. The acceptable backlog per worker is 10 x 60 = 600 messages.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how you would review a running workload for improvement, one Well-Architected pillar at a time.

Sit it: `make sit UNIT=CLD-502/sard_wadia/u05`

<a id="u06"></a>

## u06: Migration and modernization

`CLD-502/sard_wadia/u06` · read: Chapters 17 to 20: Selecting Existing Workloads and Processes to Migrate, Selecting Migration Tools and Services, Determining a New Architecture for Existing Workloads, and Determining Opportunities for Modernization and Enhancements · 4 hours

The edition's own exercises: The online practice questions for these chapters, reached as described in the closing chapter Accessing the Online Practice Resources

**Before reading, attempt these two questions.**

1. Name the seven migration strategies.
2. Why can sending a very large data set over the network be the wrong choice even with a fast link?

**Worked example.** 80 TB (decimal, 1 TB = $10^{12}$ bytes) must reach AWS within 7 days over a 1 Gbps link of which 80% may be used. Is the link enough?

1. 80 TB is $6.4 \times 10^{14}$ bits.
2. Usable rate is $0.8 \times 10^{9}$ bits per second, so the transfer takes 800000 seconds.
3. 800000 / 86400 = 9.3 days, more than 7.

Answer: No. It takes about 9.3 days, so an offline transfer device or more bandwidth is needed.

**Now you, with some steps given.** A Windows application uses SQL Server on a virtual machine. The owners want less database administration, no change to application code, and completion within 3 months. Choose between rehost on EC2, replatform to RDS for SQL Server, and refactor to Aurora PostgreSQL.

1. Rehost keeps all the database administration, so it misses the first goal.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain the seven migration strategies and what decides between rehost, replatform and refactor.

Sit it: `make sit UNIT=CLD-502/sard_wadia/u06`
