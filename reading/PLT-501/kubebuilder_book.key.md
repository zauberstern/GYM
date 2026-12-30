# The Kubebuilder Book: Answer Key

`PLT-501` · [assignment sheets](kubebuilder_book.md) · [test forms](kubebuilder_book.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Reconcile loops, finalizers, status conditions and leader election

**Opening questions**

1. Reconciliation is level-based: it reads the current state and moves it towards the desired state. Events can be merged, missed or replayed after a restart, so the logic must not depend on them and must be safe to repeat.
2. It sets `metadata.deletionTimestamp` and keeps the object. The object is removed only when its list of finalizers is empty.

**The steps left to you**

1. Add the renew deadline to t = 0 for the old leader.
2. The standby may take the Lease once it has seen no renewal for the lease duration, and it tries every retry period.

Answer: The old leader stops at about t = 10 s. The standby acquires the Lease between t = 15 s and about t = 17 s. The 5 s between the two settings is the margin that keeps two leaders from being active together, as long as the clocks of the two replicas run at nearly the same rate.

**Form A**

- **a1.** Not known: the status describes spec generation 6 and the controller has not yet acted on 7. After the reconcile `observedGeneration` becomes 7 (also on the condition), `Ready` stays True, and `lastTransitionTime` stays as it was because the condition's status did not change. The write goes through the status subresource, so the generation stays 7.
- **a2.** 1. Child objects have deterministic names and are created only if absent, so the second run finds the claim instead of failing or duplicating it. 2. Children carry an owner reference to the `BackupVerification`, so they are found again and garbage-collected with it. 3. Progress is read from observed objects and status conditions, never from memory, and outside effects such as the restore are repeatable.

**Form B**

- **b1.** (a) The main endpoint ignores changes to status when the subresource is enabled, so the field is silently not saved. (b) Each status write produces a watch event, which triggers a reconcile, which writes again: a hot loop. Fix: write status only when it differs, filter events with a generation-changed predicate, and use a timed requeue for periodic work.
- **b2.** It can still send the request it was about to send, because leader election does not fence a process that has not yet noticed the loss; it then fails to renew and exits. Protection comes from the API: updates carry a `resourceVersion` and fail with a conflict if the object changed, and deletes can carry a precondition on UID or `resourceVersion`. Outside systems such as S3 need their own conditional writes, and every step must be safe to repeat.

**Explanation: one point for each**

- Each reconcile compares the desired spec with the observed state, takes the next step and returns or requeues.
- Steps are repeatable: deterministic names and create-if-absent mean that a rerun after a crash repairs instead of duplicating.
- Owner references tie scratch objects to the custom resource for garbage collection, and a finalizer covers cleanup outside the cluster.
- Status conditions with a reason, a message and the observed generation report progress, and are written through the status subresource.
- Leader election through a Lease keeps one replica active, but correctness rests on repeatable steps and optimistic concurrency, not on the Lease.
