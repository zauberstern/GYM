# AWS Certified Solutions Architect - Professional Exam Guide (SAP-C02): Test Forms

`CLD-502` · [assignment sheets](sard_wadia.md) · [answer key](sard_wadia.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Access control and multi-account structure

`CLD-502/sard_wadia/u01`

**Form A**

- **a1.** The root has `FullAWSAccess`. OU Prod has had `FullAWSAccess` detached and carries one SCP that allows only `ec2:*`, `s3:*` and `rds:*`. Account P in Prod has `FullAWSAccess` attached directly. A role with `AdministratorAccess` in P calls `lambda:CreateFunction` and `s3:CreateBucket`. Which call succeeds, and why does the account's own `FullAWSAccess` not rescue the other?
- **a2.** A company has 40 accounts and a corporate identity provider that speaks SAML. Staff must sign in once, access must be assigned per account from one place, and there must be no IAM users. Which design, and why is a same-named IAM user in each account the wrong answer?

**Form B**

- **b1.** The root has `FullAWSAccess`. OU Dev has `FullAWSAccess` and an SCP denying `s3:DeleteBucket`. Account D in Dev has had `FullAWSAccess` detached and carries one SCP that allows only `s3:*` and `ec2:*`. A role with `AdministratorAccess` in D calls (a) `s3:DeleteBucket`, (b) `ec2:RunInstances`, (c) `dynamodb:CreateTable`. Which succeed, and why?
- **b2.** A monitoring vendor runs its service from its own AWS account and needs read access to metrics in the accounts of many customers. Which access design should a customer require, and why is a role that trusts the vendor's account without further conditions not enough?

**Explain (both forms).** Explain what a service control policy can and cannot do.

## u02: Networks and cost visibility across accounts

`CLD-502/sard_wadia/u02`

**Form A**

- **a1.** A VPC `10.0.0.0/16` has this route table: `10.0.0.0/16` local; `10.0.0.0/8` to a transit gateway; `10.20.0.0/16` to a peering connection; `10.20.30.0/24` to a virtual private gateway. Where does traffic go for the destinations `10.20.30.7`, `10.20.99.1`, `10.99.0.1` and `10.0.5.5`?
- **a2.** Ten spoke VPCs each run 2 NAT gateways and each send 300 GB a month to the internet. Proposal: one egress VPC with 2 NAT gateways, reached over existing transit gateway attachments. Stated prices: NAT gateway 0.045 USD per hour and 0.045 USD per GB; transit gateway processing 0.02 USD per GB; 730 hours a month. What is the monthly cost before and after, and above what total monthly volume does the proposal stop saving money?

**Form B**

- **b1.** A VPC `172.16.0.0/16` has this route table: `172.16.0.0/16` local; `0.0.0.0/0` to a NAT gateway; `10.0.0.0/8` to a transit gateway; `10.8.0.0/14` to a virtual private gateway; `10.10.4.0/22` to a peering connection. Where does traffic go for the destinations `10.10.5.200`, `10.11.0.9`, `10.12.0.1` and `8.8.8.8`?
- **b2.** Six spoke VPCs each run 3 NAT gateways and each send 2000 GB a month to the internet. Proposal: one egress VPC with 3 NAT gateways, reached over existing transit gateway attachments. Stated prices: NAT gateway 0.045 USD per hour and 0.045 USD per GB; transit gateway processing 0.02 USD per GB; 730 hours a month. What is the monthly cost before and after, and above what total monthly volume does the proposal stop saving money?

**Explain (both forms).** Explain when to connect VPCs in different accounts with VPC peering, with a transit gateway, and with PrivateLink.

## u03: New solutions: security controls, reliability and business continuity

`CLD-502/sard_wadia/u03`

**Form A**

- **a1.** A workload needs RPO 1 hour and RTO 12 hours at the lowest cost. Measured options with monthly cost: (1) nightly snapshots copied to a second Region, restore 5 hours, 400 USD; (2) snapshots every 30 minutes copied to a second Region, restore 5 hours, 650 USD; (3) pilot light, 5300 USD; (4) warm standby, 10000 USD. Which option, and how much does it save in a year against pilot light?
- **a2.** A request passes a load balancer (99.99% available), an application tier (99.9%) and a database (99.95%) in series. What is the availability of the chain and the expected downtime in a 30-day month? What does it become with two such chains in independent Regions, assuming perfect failover?

**Form B**

- **b1.** A workload needs RPO 5 minutes and RTO 1 hour at the lowest cost. Measured options with monthly cost: (1) snapshots every 30 minutes, restore 5 hours, 650 USD; (2) pilot light with continuous replication, start measured at 40 minutes, 5300 USD; (3) warm standby, 10 minutes, 10000 USD; (4) active-active, 25000 USD. Which option, and how much does it save in a year against warm standby?
- **b2.** A request passes a load balancer (99.95% available), an application tier (99.5%) and a database (99.99%) in series. What is the availability of the chain and the expected downtime in a 30-day month? What do they become if the application tier is replaced by two independent copies in parallel?

**Explain (both forms).** Explain how to turn a stated RTO and RPO into a disaster recovery design.

## u04: New solutions: performance, deployment strategy and cost efficiency

`CLD-502/sard_wadia/u04`

**Form A**

- **a1.** A release shifts 10% more traffic to the new version every 5 minutes, starting with 10% at minute 0. The old version fails 0.5% of requests and the new one 4%. An alarm rolls back when the overall error rate exceeds 1.5%. At which share and minute does the alarm fire?
- **a2.** Stated prices: 0.20 USD per million requests and 0.0000167 USD per GB-second of configured memory. A function is configured with 1 GB, runs 500 ms and is called 100 million times a month. The alternative is 6 instances at 0.10 USD per hour for 730 hours. Which is cheaper, and by how much?

**Form B**

- **b1.** A release shifts 5% more traffic to the new version every 2 minutes, starting with 5% at minute 0. The old version fails 1% of requests and the new one 6%. An alarm rolls back when the overall error rate exceeds 1.8%. At which share and minute does the alarm fire?
- **b2.** Stated prices: 0.20 USD per million requests and 0.0000167 USD per GB-second of configured memory. A function is configured with 256 MB, runs 120 ms and is called 20 million times a month. The alternative is 2 instances at 0.04 USD per hour for 730 hours. Which is cheaper, and by how much?

**Explain (both forms).** Explain the trade-offs between in-place rolling, blue/green and canary deployments.

## u05: Continuous improvement of existing solutions

`CLD-502/sard_wadia/u05`

**Form A**

- **a1.** An application runs on one EC2 instance. It keeps user sessions in local memory and writes uploads to a directory on local disk. It must survive the loss of an instance and scale out with as little code change as possible. List the changes, and say why sticky sessions on a load balancer alone do not meet the requirement.
- **a2.** A queue receives 500 messages per second at peak and one worker processes 25 per second. The backlog is 90000 messages. How many workers keep up with arrivals, and how many are needed to also clear the backlog within 10 minutes?

**Form B**

- **b1.** An application runs on two instances behind a load balancer with sticky sessions. Shopping carts live in instance memory, and a scheduled job writes invoices to local disk where the other instance cannot find them. Customers lose carts whenever an instance is replaced. List the changes that fix both problems with little code change, and say why a longer stickiness period does not.
- **b2.** A queue receives 320 messages per second at peak and one worker processes 40 per second. The backlog is 48000 messages. How many workers keep up with arrivals, and how many are needed to also clear the backlog within 5 minutes?

**Explain (both forms).** Explain how you would review a running workload for improvement, one Well-Architected pillar at a time.

## u06: Migration and modernization

`CLD-502/sard_wadia/u06`

**Form A**

- **a1.** 200 TB (decimal) must reach AWS within 14 days over a 500 Mbps link of which 70% may be used. How long would the transfer take, and what bandwidth at 70% use would meet the deadline?
- **a2.** A 2 TB Oracle database on premises moves to Aurora PostgreSQL. The application may be offline for at most 15 minutes. Name the tools and the order of steps, and say why an export and import alone fails.

**Form B**

- **b1.** 30 TB (decimal) must reach AWS within 10 days over a 200 Mbps link of which 50% may be used. How long would the transfer take, and what bandwidth at 50% use would meet the deadline?
- **b2.** An 800 GB MySQL database on premises moves to RDS for MySQL, same major version. The application may be offline for at most 10 minutes. Name the tool and the order of steps, say whether a schema conversion tool is needed, and say why a dump and restore alone fails.

**Explain (both forms).** Explain the seven migration strategies and what decides between rehost, replatform and refactor.
