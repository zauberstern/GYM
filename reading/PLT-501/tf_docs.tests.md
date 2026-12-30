# Terraform Documentation: Terraform Language and Terraform CLI: Test Forms

`PLT-501` · [assignment sheets](tf_docs.md) · [answer key](tf_docs.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: State, the S3 backend and locking

`PLT-501/tf_docs/u01`

**Form A**

- **a1.** State holds `aws_instance.cp[0]`, `aws_instance.cp[1]` and `aws_instance.cp[2]`, created with `count = 3`. The configuration is changed to `count = 2` and nothing else. Which summary line does `terraform plan` print, and which address is destroyed?
- **a2.** An operator terminates one EC2 instance by hand in the console. The instance is still in the configuration and in state. What does the next `terraform plan` propose, and what does `terraform plan -refresh-only` propose instead?

**Form B**

- **b1.** State holds `aws_instance.cp["a"]`, `aws_instance.cp["b"]` and `aws_instance.cp["c"]`, created with `for_each = toset(["a", "b", "c"])`. The set is changed to `["a", "c", "d"]`. Which summary line does `terraform plan` print, and which addresses are touched?
- **b2.** An operator changes the `Name` tag of a managed instance by hand from `cp-a` to `tmp`. The configuration still says `cp-a`. What does `terraform plan` propose, and what does `terraform apply -refresh-only` do?

**Explain (both forms).** Explain what Terraform state is for and how the S3 backend keeps two runs from corrupting it.

## u02: Modules, refactoring blocks, checks and ephemeral values

`PLT-501/tf_docs/u02`

**Form A**

- **a1.** An EBS volume `vol-0abc12345678def90` was created by hand. The configuration now has a matching `aws_ebs_volume.etcd_backup` resource and an `import` block with `to = aws_ebs_volume.etcd_backup` and `id = "vol-0abc12345678def90"`. Which summary line does `terraform plan` print if the configuration matches the volume exactly, and which flag makes Terraform write the resource block when none exists yet?
- **a2.** The variable `control_plane_count` has a `validation` block with `condition = var.control_plane_count % 2 == 1 && var.control_plane_count >= 3`. Someone runs `terraform plan -var control_plane_count=4`. What happens, at which stage, and is any resource planned?

**Form B**

- **b1.** A security group `sg-0123456789abcdef0` was created by hand. An `import` block targets `aws_security_group.etcd`, but the `description` in the configuration differs from the real one, and for this resource a changed description forces replacement. What does `terraform plan` show, and which CLI command would do the same import without a block?
- **b2.** A `check` block named `api_health` reads the API server's `/readyz` through a scoped `http` data source and asserts `status_code == 200`. During an apply the load balancer is not ready yet and the assertion fails. What is the outcome of the apply, and how would it differ if the same condition were a `postcondition` on the load balancer resource?

**Explain (both forms).** Explain how ephemeral resources and write-only arguments keep a secret out of Terraform state, and what still has to be protected.
