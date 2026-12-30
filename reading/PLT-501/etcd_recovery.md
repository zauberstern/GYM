# etcd Documentation: Disaster recovery: Assignment Sheets

`PLT-501` · The etcd Authors · etcd v3.5 documentation, Operations guide, page Disaster recovery · [course reading page](README.md) · [test forms](etcd_recovery.tests.md) · [answer key](etcd_recovery.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Snapshot, restore and measured data loss

`PLT-501/etcd_recovery/u01` · read: Sections Snapshotting the keyspace, Status of a snapshot, Restoring a cluster, Restoring with revision bump, Restoring with updated membership, and End-2-End Example · 4 hours

The edition's own exercises: Run the End-2-End Example on three local members before the first game day

**Before reading, attempt these two questions.**

1. One etcd member is restored with `etcdutl snapshot restore`. Can it rejoin the surviving members of its old cluster?
2. etcd is snapshotted every 30 minutes, last at 14:00. All control-plane disks are lost at 14:25. Which API objects are missing after the restore, and what is the worst case for this schedule?

**Worked example.** All three stacked etcd members of a kubeadm cluster (cp1 10.0.1.10, cp2 10.0.2.10, cp3 10.0.3.10) have lost their data. The snapshot `/backup/snap.db` is intact. Outline the restore.

1. Stop the API servers and etcd on all three nodes by moving `kube-apiserver.yaml` and `etcd.yaml` out of `/etc/kubernetes/manifests`, so that nothing writes during the restore.
2. On each node run `etcdutl snapshot restore /backup/snap.db --name cp1 --initial-cluster cp1=https://10.0.1.10:2380,cp2=https://10.0.2.10:2380,cp3=https://10.0.3.10:2380 --initial-advertise-peer-urls https://10.0.1.10:2380 --data-dir /var/lib/etcd-restored --bump-revision 1000000000 --mark-compacted`, with that node's own name and peer URL.
3. Make the etcd manifest's data volume point at the restored directory (or move the directory to `/var/lib/etcd`), then move the manifests back; the kubelet starts etcd and the API server.
4. Verify with `etcdctl member list` and `etcdctl endpoint status --cluster -w table` (three members, one leader), then restart the controller manager, scheduler and kubelets so that no component keeps stale cached state.

Answer: Stop the API servers and etcd everywhere, restore the same snapshot on all three nodes with the same `--initial-cluster` and each node's own name, start etcd on the new data directories, check membership and leader, and restart the remaining components.

**Now you, with some steps given.** The 14:00 snapshot reports revision 81250 and 1843 keys under `etcdutl snapshot status snap.db -w table`. The cluster was at revision 84010 when it was lost at 14:25. How many revisions are lost, and why is the restore run with `--bump-revision 1000000000 --mark-compacted`?

1. Each write transaction raises the store's revision by one, and Kubernetes exposes revisions to clients as `resourceVersion`.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain the etcd restore used in the control-plane game day and what makes it safe for Kubernetes clients.

Sit it: `make sit UNIT=PLT-501/etcd_recovery/u01`
