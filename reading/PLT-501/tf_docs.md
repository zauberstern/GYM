# Terraform Documentation: Terraform Language and Terraform CLI: Assignment Sheets

`PLT-501` · HashiCorp · developer.hashicorp.com/terraform, read for Terraform 1.12, the version the 004 exam tests; pointers use page and section titles · [course reading page](README.md) · [test forms](tf_docs.tests.md) · [answer key](tf_docs.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: State, the S3 backend and locking

`PLT-501/tf_docs/u01` · read: Terraform Language: Backend block configuration and the S3 backend page (sections State Storage, State Locking, Permissions Required); the State pages on purpose, locking, sensitive data and workspaces. Terraform CLI: the commands init, plan, apply, state and force-unlock. Objectives 2d, 3 and 6 of the Terraform Associate (004) list · 6 hours

**Before reading, attempt these two questions.**

1. An S3 backend block sets `bucket`, `key = "platform/terraform.tfstate"`, `region` and `use_lockfile = true`. Which extra object exists in the bucket while `terraform apply` runs, and when does it go away?
2. Two engineers start `terraform apply` against the same S3 state at the same moment, with locking enabled and no `-lock-timeout`. What happens to the second run?

**Worked example.** A team's S3 backend sets `dynamodb_table = "tf-locks"` and no `use_lockfile`. They want S3 native locking and at no moment a run that holds no lock, although engineers upgrade their checkouts at different times. Give the order of changes.

1. DynamoDB locking is deprecated, but both mechanisms may be configured together, and Terraform then acquires both locks.
2. Step 1: add `use_lockfile = true` and keep `dynamodb_table`. Grant `s3:GetObject`, `s3:PutObject` and `s3:DeleteObject` on the `.tflock` key. Each engineer runs `terraform init -reconfigure`, because the backend configuration changed.
3. During this phase an old checkout still takes the DynamoDB lock and a new one takes both, so they exclude each other.
4. Step 2: when every checkout and the CI job use step 1, remove `dynamodb_table`, run `terraform init -reconfigure` again, and delete the table.

Answer: First run with both locks, then drop the DynamoDB argument and the table. Switching in one step would let an old checkout (DynamoDB only) and a new one (S3 only) apply at the same time.

**Now you, with some steps given.** A CI job was killed in the middle of `terraform apply`. The next `terraform plan` fails with `Error acquiring the state lock` and shows lock ID `6f1c2a9e`. The backend uses `use_lockfile = true`. What do you check, which command clears the lock, and what do you run next?

1. The lock is the `.tflock` object next to the state key; a killed process never deleted it.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain what Terraform state is for and how the S3 backend keeps two runs from corrupting it.

Sit it: `make sit UNIT=PLT-501/tf_docs/u01`

<a id="u02"></a>

## u02: Modules, refactoring blocks, checks and ephemeral values

`PLT-501/tf_docs/u02` · read: Terraform Language: Modules (sources, version constraints, input variables and outputs); the moved, removed and import blocks; custom conditions (validation, precondition, postcondition) and check blocks; Manage sensitive data, sections Ephemeral resources and Write-only arguments. Objectives 4g, 4h, 5 and 7a of the Terraform Associate (004) list · 6 hours

**Before reading, attempt these two questions.**

1. A module call sets `source = "terraform-aws-modules/vpc/aws"` and `version = "~> 5.1"`. The registry offers 5.0.0, 5.1.2, 5.8.1 and 6.0.0. Which version does `terraform init` install, and which would `~> 5.1.0` select?
2. The assertion in a `check` block fails during `terraform apply`. Does the apply stop?

**Worked example.** The root module holds `aws_subnet.private_a`, `aws_subnet.private_b` and `aws_subnet.private_c`. They are to live in a child module called as `module.network`, as one resource `aws_subnet.private` with `for_each` over the keys a, b and c. What do you add so that `terraform plan` destroys nothing, and what does the plan print?

1. Without help Terraform sees three addresses vanish and three new ones appear: 3 to add, 3 to destroy.
2. Add three `moved` blocks in the root module, for example one with `from = aws_subnet.private_a` and `to = module.network.aws_subnet.private["a"]`, and the same for b and c.
3. The plan now lists each subnet as moved to its new address and prints `Plan: 0 to add, 0 to change, 0 to destroy.`
4. `terraform apply` records the new addresses in state. The blocks can stay as history or be deleted once every state that used the old addresses has been applied.

Answer: Three `moved` blocks from the old addresses to `module.network.aws_subnet.private["a"]`, `["b"]` and `["c"]`. The plan shows three moves and no add, change or destroy.

**Now you, with some steps given.** The bucket `aws_s3_bucket.old_logs` should leave Terraform's control but stay in AWS, and the change must go through code review instead of `terraform state rm`. What do you write, and what does `terraform plan` report?

1. Delete the `resource` block and add a `removed` block with `from = aws_s3_bucket.old_logs`.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how ephemeral resources and write-only arguments keep a secret out of Terraform state, and what still has to be protected.

Sit it: `make sit UNIT=PLT-501/tf_docs/u02`
