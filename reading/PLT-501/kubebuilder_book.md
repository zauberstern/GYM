# The Kubebuilder Book: Assignment Sheets

`PLT-501` · The Kubebuilder Authors (Kubernetes SIG API Machinery) · Online book at book.kubebuilder.io, current online release; pointers use section titles · [course reading page](README.md) · [test forms](kubebuilder_book.tests.md) · [answer key](kubebuilder_book.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Reconcile loops, finalizers, status conditions and leader election

`PLT-501/kubebuilder_book/u01` · read: Architecture Concept Diagram; Tutorial: Building CronJob, the sections on implementing a controller and on the main function with its manager options; Reference: Using Finalizers, Good Practices, Watching Resources · 4 hours

The edition's own exercises: Build the CronJob tutorial once end to end before starting the project's operator

**Before reading, attempt these two questions.**

1. A controller's reconcile function receives only a namespace and a name. Why is it not told whether the object was created, updated or deleted?
2. An object that carries a finalizer is deleted with `kubectl delete`. What does the API server do with it?

**Worked example.** The custom resource `PgCluster` named `demo` owns a StatefulSet through an owner reference and keeps backups under an S3 prefix. It carries the finalizer `platform.example/backup-cleanup`. A user runs `kubectl delete pgcluster demo`. Trace what happens until the object is gone, and say what is left behind.

1. Because a finalizer is present, the API server only sets the deletion timestamp; the object shows as Terminating and a reconcile is triggered.
2. The reconcile sees a deletion timestamp and its finalizer: it runs the cleanup for the S3 prefix (delete or mark for retention), written so that a second run does no harm.
3. It removes the finalizer with an update. The list is now empty, so the API server deletes the object.
4. The garbage collector deletes the StatefulSet and its pods because of the owner reference. Claims made from `volumeClaimTemplates` are kept by default.

Answer: Deletion timestamp set, cleanup run by the operator, finalizer removed, object deleted, StatefulSet garbage-collected. The PersistentVolumeClaims remain. If the operator is not running, the object stays Terminating.

**Now you, with some steps given.** The operator runs 2 replicas with Lease-based leader election at the controller-runtime defaults: lease duration 15 s, renew deadline 10 s, retry period 2 s. The leader's node is cut off from the API server at t = 0, right after a renewal. When does the old leader stop working, and when does the standby take over?

1. A leader that cannot renew within the renew deadline gives up leadership, and the manager exits.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how the project's operator restores and verifies a backup with a reconcile loop, and why every step can be repeated after a crash.

Sit it: `make sit UNIT=PLT-501/kubebuilder_book/u01`
