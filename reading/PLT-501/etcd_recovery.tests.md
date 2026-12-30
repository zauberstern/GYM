# etcd Documentation: Disaster recovery: Test Forms

`PLT-501` · [assignment sheets](etcd_recovery.md) · [answer key](etcd_recovery.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Snapshot, restore and measured data loss

`PLT-501/etcd_recovery/u01`

**Form A**

- **a1.** etcd is snapshotted every hour on the hour. The database archives a WAL segment at least every 60 seconds. The control plane and the database's zone are lost at 09:47:30; the last archived segment ends at 09:47:10. The cold rebuild ends when the verifier passes at 10:32:30. Give the data loss for cluster state and for the database, and the recovery time.
- **a2.** etcd is restored from a snapshot that is 20 minutes old. Node w3 still runs the containers of a pod created 5 minutes before the failure, and a Deployment had been scaled from 3 to 5 replicas 10 minutes before it. What does the cluster do about each once the control plane is back?

**Form B**

- **b1.** etcd is snapshotted every 15 minutes and each upload to S3 takes 40 seconds. The control plane is lost at 16:45:20, while the 16:45 snapshot is still uploading. The database's last archived WAL segment ends at 16:44:50 and its last acknowledged write was at 16:45:18. The verifier passes at 17:09:20. Give the data loss for cluster state and for the database, and the recovery time.
- **b2.** etcd is restored from a snapshot that is 20 minutes old. A PersistentVolumeClaim with its EBS volume had been created 10 minutes before the failure, and a Secret had been deleted 5 minutes before it. What is the state of each after the restore, and what must the runbook do?

**Explain (both forms).** Explain the etcd restore used in the control-plane game day and what makes it safe for Kubernetes clients.
