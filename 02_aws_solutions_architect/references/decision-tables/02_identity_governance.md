# Identity & Governance Decision Table

## Policy / control plane layers

| Control | Scope | Who sets | Exam cue |
|---------|-------|----------|----------|
| **SCP** (Organizations) | Account/OU **guardrails** (max permissions ceiling) | Management account / delegated admin | “Prevent any account from disabling CloudTrail / leaving org / using regions” |
| **IAM identity policy** | What a user/role **can** do | Account admins | Least privilege for principals |
| **Permissions boundary** | Max permissions an identity **can be granted** | Delegate admin safely | “Devs can create roles but cannot exceed boundary” |
| **Resource-based policy** | Who can access **this resource** (S3, KMS, SQS…) | Resource owner | Cross-account bucket/key access |
| **Session policy** | Further restrict **this session** | STS AssumeRole caller | Temporary narrowed credentials |
| **RAM** | Share resources across accounts | Owner account | Share subnets, TGW, Route 53 rules, etc. without duplicating |
| **IAM Identity Center (SSO)** | Workforce federation to many accounts | Org identity | Employees access many accounts via permission sets |

## Cross-account access patterns

| Pattern | When |
|---------|------|
| Resource policy only | Simple resource share (S3/KMS) to another account principal |
| AssumeRole + trust policy | Temporary credentials into another account |
| RAM share | Native shareable resource types; simplify multi-account network/DNS |
| Identity Center permission sets | Human operators across OUs |

## RBAC vs ABAC

| Model | Cue |
|-------|-----|
| RBAC | Job function roles (“DBARole”) |
| ABAC | Tags/attributes scale permissions (“project=red”) |

## One-line rules

1. **SCP cannot grant** — only limits; IAM must still allow.  
2. **Boundary** = safe delegation of role creation.  
3. **Org-wide prohibition** → SCP; **app access** → IAM/resource policy.  
4. **Humans × many accounts** → Identity Center; **service-to-service** → roles.
