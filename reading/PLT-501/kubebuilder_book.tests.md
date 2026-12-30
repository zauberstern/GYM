# The Kubebuilder Book: Test Forms

`PLT-501` · [assignment sheets](kubebuilder_book.md) · [answer key](kubebuilder_book.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Reconcile loops, finalizers, status conditions and leader election

`PLT-501/kubebuilder_book/u01`

**Form A**

- **a1.** A `PgCluster` shows `metadata.generation: 7`, `status.observedGeneration: 6` and a condition `Ready` with status True set an hour ago. Is the cluster ready for the current spec? After the controller reconciles generation 7 and finds nothing to change, which status fields change and which do not?
- **a2.** A reconcile for a `BackupVerification` restores the latest backup into a scratch volume and compares a checksum. The operator pod is killed for lack of memory just after the scratch PersistentVolumeClaim was created, and the reconcile starts again from the top. Name three properties of the code that make the rerun safe.

**Form B**

- **b1.** A CRD has the status subresource enabled. (a) The controller sets `status.lastBackupTime` and saves it with a plain update of the whole object. (b) After that is corrected, it writes the current time into status on every reconcile and watches its own resource with no predicate. What happens in each case, and what is the fix for (b)?
- **b2.** The operator's leader is frozen for 40 s by a stalled virtual machine in the middle of a reconcile that is about to delete a PersistentVolumeClaim; the lease duration is 15 s and the standby became leader at 17 s. What can the old leader still do when it wakes, and which mechanisms limit the damage?

**Explain (both forms).** Explain how the project's operator restores and verifies a backup with a reconcile loop, and why every step can be repeated after a crash.
