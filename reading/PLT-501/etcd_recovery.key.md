# etcd Documentation: Disaster recovery: Answer Key

`PLT-501` · [assignment sheets](etcd_recovery.md) · [test forms](etcd_recovery.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Snapshot, restore and measured data loss

**Opening questions**

1. No. A restore overwrites the member ID and the cluster ID, so the result is a new logical cluster. Every member must be restored from the same snapshot.
2. Every create, update and delete made between 14:00 and 14:25 is lost: 25 minutes here, up to 30 minutes in the worst case.

**The steps left to you**

1. Subtract the two revisions.
2. Say what a controller that has already seen revision 84010 would observe if the store restarted at 81250.
3. Say what each of the two flags does about it.

Answer: 2760 revisions are lost. Without the flags revisions would go backwards and new writes would reuse revision numbers that clients have already seen with other content, so watch caches could miss changes or stay stale. `--bump-revision` lifts the revision above anything a client can have seen; `--mark-compacted` marks the older revisions compacted, so open watches end and clients list again.

**Form A**

- **a1.** Cluster state goes back to the 09:00 snapshot: 47 minutes 30 seconds of API changes lost. The database loses 20 seconds (09:47:10 to 09:47:30). Recovery time is 45 minutes.
- **a2.** The pod no longer exists in the API, so the kubelet on w3 stops its containers. The Deployment is back at 3 replicas and the two newer pod objects are gone, so their containers are stopped as well and 3 replicas remain. The scale-up has to be applied again, for example from Git.

**Form B**

- **b1.** The 16:45 snapshot is incomplete and unusable, so cluster state goes back to 16:30: 15 minutes 20 seconds lost. The database loses the writes between 16:44:50 and 16:45:18, 28 seconds. Recovery time is 24 minutes.
- **b2.** The claim and its PersistentVolume are gone from the API, but the EBS volume still exists in AWS as an orphan: it must be found by its tags and either deleted or brought back as a statically defined volume. The Secret exists again, so the deletion must be repeated. The runbook needs a reconciliation step that compares the restored state with Git and with the cloud inventory.

**Explanation: one point for each**

- A snapshot is taken from a live member with `etcdctl snapshot save`, checked with `etcdutl snapshot status`, and stored outside the cluster.
- A restore writes new data directories with a new cluster ID and new member IDs, so all members are restored from the same snapshot.
- The API servers are stopped during the restore and all control-plane components are restarted after it.
- The revision bump and the compaction mark keep revisions from going backwards, so watchers list again instead of trusting stale caches.
- Everything written after the snapshot is lost, so the snapshot interval bounds the data loss, and containers and volumes outside etcd must be reconciled afterwards.
