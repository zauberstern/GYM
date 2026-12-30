# How Linux Works: What Every Superuser Should Know: Assignment Sheets

`LNX-601` · Brian Ward · No Starch Press, 2021, third edition (17 chapters) · [course reading page](README.md) · [test forms](ward.tests.md) · [answer key](ward.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Block devices, LVM, filesystems and persistent mounts

`LNX-601/ward/u01` · read: Chapter 3 (Devices) and chapter 4 (Disks and Filesystems), including the sections on LVM, creating and mounting filesystems, `/etc/fstab` and swap · 6 hours

**Before reading, attempt these two questions.**

1. `lsblk` shows an empty 20 GiB disk `vdb`. Name, in order, the three LVM commands that turn it into a 5 GiB logical volume `data` in a new volume group `vg0`, before any filesystem is made.
2. Why is `UUID=...` preferred to `/dev/vdb1` in the first field of `/etc/fstab`, and which command prints the UUID of a filesystem?

**Worked example.** `vgdisplay vg0` reports PE Size 4.00 MiB, Total PE 5119, Alloc PE 2560, Free PE 2559. The logical volume `data` is 10 GiB, holds ext4 and is mounted at `/srv/data`. Grow it by 6 GiB together with its filesystem, without unmounting, and say how many extents stay free.

1. 6 GiB is 6144 MiB, and at 4 MiB per extent that is 1536 extents.
2. 1536 is less than the 2559 free extents, so the request fits in the volume group.
3. `lvextend -r -L +6G /dev/vg0/data` extends the volume and, because of `-r`, runs the filesystem resize as well; ext4 grows while mounted.
4. Free extents afterwards: 2559 minus 1536 is 1023.
5. Check with `lvs vg0` (16 GiB) and `df -h /srv/data`.

Answer: `lvextend -r -L +6G /dev/vg0/data`; 1023 extents (4092 MiB) stay free.

**Now you, with some steps given.** After that change `vg0` has 1023 free extents of 4 MiB. Create a logical volume `logs` from all of the remaining space, put XFS on it and mount it at `/var/log/app` now and at every boot. Give the commands, the `/etc/fstab` line and the size of the volume.

1. `lvcreate -l 100%FREE -n logs vg0` takes every free extent.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain the layers between a raw disk and a mounted directory when LVM is used, and what each layer lets you change later without reinstalling.

Sit it: `make sit UNIT=LNX-601/ward/u01`

<a id="u02"></a>

## u02: Boot, systemd units, the journal and local users

`LNX-601/ward/u02` · read: Chapter 5 (How the Linux Kernel Boots), chapter 6 (How User Space Starts) and chapter 7 (System Configuration: Logging, System Time, Batch Jobs, and Users) · 5 hours

**Before reading, attempt these two questions.**

1. A unit file under `/etc/systemd/system` has just been edited. Which command must run before a restart uses the new file, and what does `systemctl enable` do that `systemctl start` does not?
2. Which two files hold a local user's password hash and the list of members of each group, and which command adds the existing user `ana` to the group `wheel` without removing her from her other groups?

**Worked example.** `systemctl status ingest.service` prints `Loaded: loaded (/etc/systemd/system/ingest.service; disabled; ...)`, `Active: failed (Result: exit-code)` and `Process: 2211 ExecStart=/opt/ingest/bin/ingestd --config /etc/ingest.toml (code=exited, status=203/EXEC)`. `ls -l /opt/ingest/bin/ingestd` prints `-rw-r--r-- 1 root root 4831232 ... ingestd`. Diagnose, repair, and make the service run now and at boot.

1. Status 203/EXEC is set by systemd itself: the `execve` call for the `ExecStart` binary failed, so the program never ran.
2. The usual causes are a wrong path, a missing execute bit or a missing interpreter. The listing shows mode 644: no execute bit.
3. `chmod 755 /opt/ingest/bin/ingestd` repairs it.
4. The unit is also `disabled`, so it would not start at boot. `systemctl enable --now ingest.service` enables and starts it in one step.
5. `systemctl is-active ingest.service` and `systemctl is-enabled ingest.service` confirm both.

Answer: The binary was not executable. `chmod 755 /opt/ingest/bin/ingestd`, then `systemctl enable --now ingest.service`; both checks print `active` and `enabled`.

**Now you, with some steps given.** After the repair the same service fails again with `(code=exited, status=217/USER)`. The unit contains `User=ingest`, and `getent passwd ingest` prints nothing. Diagnose, repair with an account that cannot log in, and name the command that shows this unit's log lines since boot.

1. Status 217/USER means systemd could not resolve or switch to the account named in `User=`.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain what systemd does between the kernel starting process 1 and a login prompt, and how you find out why one service did not come up.

Sit it: `make sit UNIT=LNX-601/ward/u02`

<a id="u03"></a>

## u03: Addresses, routes, listening sockets and reachability

`LNX-601/ward/u03` · read: Chapter 9 (Understanding Your Network and Its Configuration) and chapter 10 (Network Applications and Services) · 5 hours

**Before reading, attempt these two questions.**

1. A host has the address 10.20.6.77/22. Give the network address, the broadcast address and the number of usable host addresses.
2. Which command lists listening TCP sockets with the owning process, and what does a local address of `127.0.0.1:5432` in that list mean for a client on another host?

**Worked example.** From a client, `curl http://10.20.4.9:8080/health` fails at once with `Connection refused`. On the server, `ss -ltnp` prints `LISTEN 0 4096 127.0.0.1:8080 0.0.0.0:* users:(("ingestd",pid=912,fd=7))` and `ping 10.20.4.9` from the client works. Diagnose and say how to repair and verify.

1. An immediate refusal means a TCP reset came back: the host was reached and answered that nothing listens on that address and port. A firewall that drops packets would give a timeout instead.
2. The socket list shows the service bound to 127.0.0.1 only, so 10.20.4.9:8080 has no listener.
3. Change the service's listen address to 10.20.4.9 or 0.0.0.0 in its configuration and restart it.
4. Verify on the server with `ss -ltnp`, which must now show `0.0.0.0:8080` or `10.20.4.9:8080`, then repeat the `curl` from the client.
5. If it now times out instead, the next suspect is the packet filter: `nft list ruleset`.

Answer: The service listens on loopback only. Bind it to 10.20.4.9 or 0.0.0.0, restart, confirm with `ss -ltnp` and the client's `curl`.

**Now you, with some steps given.** `ip route` prints three lines: `default via 10.20.4.1 dev eth0`, `10.20.4.0/22 dev eth0 proto kernel scope link src 10.20.4.9` and `10.30.0.0/16 via 10.20.7.254 dev eth0`. Give the next hop for packets to 10.30.8.5, to 10.20.7.200 and to 8.8.8.8, and the command that makes the kernel answer the same question.

1. The kernel uses the matching route with the longest prefix.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how you work out, layer by layer, why a client cannot reach a TCP service on a Linux host.

Sit it: `make sit UNIT=LNX-601/ward/u03`
