# Deployment Strategies Decision Table

## Application deployment

| Strategy | Downtime | Risk | Cue |
|----------|----------|------|-----|
| **All-at-once** | Possible | Higher | Simple/dev; fastest |
| **Rolling** | Low | Medium | Incremental replace |
| **Rolling with additional batch** | Lower | Medium | Keep capacity during deploy |
| **Immutable / replace** | Low | Lower | New instances; easier rollback |
| **Blue/green** | Near-zero | Lower | Two environments; swap traffic |
| **Canary** | Near-zero | Lowest blast | Small % traffic first |

## Platform cues

| Need | Prefer |
|------|--------|
| EC2 fleet deploy | CodeDeploy |
| Container services | ECS/EKS rolling or blue/green patterns |
| Serverless versions/aliases | Lambda versions + weighted alias |
| Infra changes | CloudFormation / CDK / Terraform (exam: CFN concepts) |
| Patch OS/agents at scale | Systems Manager Patch Manager |
| Standard products for accounts | Service Catalog |

## Rollback

- Prefer strategies with **fast traffic shift back** (blue/green, canary, immutable) when question stresses zero downtime + quick rollback.

## One-line rules

1. **Zero downtime + easy rollback → blue/green or canary**.  
2. **IaC + drift awareness → CloudFormation/Config**.  
3. **Fleet patching → SSM**, not SSH snowflakes.
