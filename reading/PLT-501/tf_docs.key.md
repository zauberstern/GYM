# Terraform Documentation: Terraform Language and Terraform CLI: Answer Key

`PLT-501` · [assignment sheets](tf_docs.md) · [test forms](tf_docs.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: State, the S3 backend and locking

**Opening questions**

1. A lock object named after the state key with the suffix `.tflock`, here `platform/terraform.tfstate.tflock`. Terraform creates it before the operation and deletes it when the operation ends.
2. It fails with `Error acquiring the state lock` and prints the lock ID and who holds it. It changes nothing. With `-lock-timeout=5m` it would retry for up to five minutes first.

**The steps left to you**

1. Confirm that no run is still in progress, since unlocking under a live run can corrupt state.
2. Clear the lock with the ID from the error.
3. Plan again to see whether the killed apply created resources that state does not record.

Answer: Check the CI system and the lock info (who, when) to be sure the job is dead. Run `terraform force-unlock 6f1c2a9e`. Then run `terraform plan`: a resource created just before the kill but not written to state shows up as an object to create, and has to be imported or deleted by hand.

**Form A**

- **a1.** `Plan: 0 to add, 0 to change, 1 to destroy.` The instance at the highest index, `aws_instance.cp[2]`, is destroyed.
- **a2.** The normal plan refreshes, sees the instance is gone and proposes to create it again: 1 to add. The refresh-only plan reports that the object was deleted outside Terraform and proposes only to remove it from state; it never proposes a change to infrastructure.

**Form B**

- **b1.** `Plan: 1 to add, 0 to change, 1 to destroy.` It creates `aws_instance.cp["d"]` and destroys `aws_instance.cp["b"]`. The instances for a and c are untouched because their keys did not change.
- **b2.** The plan proposes an update in place that sets the tag back to `cp-a`: 0 to add, 1 to change, 0 to destroy. `terraform apply -refresh-only` only writes `tmp` into state and changes no infrastructure, so the next normal plan still proposes the change back to `cp-a`.

**Explanation: one point for each**

- State maps each resource address in the configuration to a real object ID and caches its attributes and dependencies.
- State can hold secrets in plain text, so the bucket is encrypted and access is restricted, and versioning is on so an older state can be recovered.
- Terraform takes a lock before any operation that may write state and releases it at the end.
- With `use_lockfile = true` the lock is a `.tflock` object next to the state key, which needs get, put and delete permission; DynamoDB locking is deprecated.
- `terraform force-unlock` is only for a lock left by a dead run, never for one held by a live run.

## u02: Modules, refactoring blocks, checks and ephemeral values

**Opening questions**

1. `~> 5.1` allows 5.1 and later below 6.0, so 5.8.1 is installed. `~> 5.1.0` allows only 5.1.x, so it selects 5.1.2.
2. No. A failed check is reported as a warning and the apply goes on. A failed `validation`, `precondition` or `postcondition` is an error and stops the run.

**The steps left to you**

1. Add the nested `lifecycle` setting that keeps the real bucket.
2. Read the plan summary and say what state holds after the apply.

Answer: Inside the `removed` block set `lifecycle` with `destroy = false`. The plan says the bucket will no longer be managed by Terraform but will not be destroyed, and prints 0 to add, 0 to change, 0 to destroy. After the apply the bucket is gone from state and still exists in AWS.

**Form A**

- **a1.** `Plan: 1 to import, 0 to add, 0 to change, 0 to destroy.` The flag is `terraform plan -generate-config-out=generated.tf`, which writes a resource block for each import target that has no configuration.
- **a2.** The plan fails with an `Invalid value for variable` error that shows the block's `error_message`. Variable validation runs before any resource is planned, so nothing is planned or changed and the exit status is non-zero.

**Form B**

- **b1.** The plan imports the group and then replaces it: 1 to import, 1 to add, 0 to change, 1 to destroy. To keep the real group, the configuration's description must match it. The command form is `terraform import aws_security_group.etcd sg-0123456789abcdef0`, which writes state at once and has no plan step.
- **b2.** As a check, the apply completes with exit status 0 and prints a warning that the check block assertion failed. As a `postcondition`, the failure is an error: the apply stops with a non-zero status, the load balancer stays created and in state, and resources that depend on it are not created.

**Explanation: one point for each**

- An ephemeral resource is opened anew in each operation, and its values are never written to state or plan files.
- Ephemeral values may only flow into places that are not persisted: write-only arguments, provider configuration, other ephemeral blocks and locals derived from them.
- A write-only argument (suffix `_wo`) is sent to the provider and then discarded, so Terraform cannot show a diff or detect drift for it.
- The paired `_wo_version` argument is stored; raising it tells Terraform to send the write-only value again, which is how a secret is rotated.
- `sensitive = true` only hides a value in CLI output, the value is still in state, so state encryption and access control remain necessary.
