# How Linux Works: What Every Superuser Should Know: Answer Key

`LNX-601` · [assignment sheets](ward.md) · [test forms](ward.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Block devices, LVM, filesystems and persistent mounts

**Opening questions**

1. `pvcreate /dev/vdb`, then `vgcreate vg0 /dev/vdb`, then `lvcreate -L 5G -n data vg0`. The volume appears as `/dev/vg0/data` and `/dev/mapper/vg0-data`.
2. Kernel device names depend on discovery order and can change when a disk is added or removed; the UUID is stored in the filesystem and does not. `blkid /dev/vdb1` or `lsblk -f` prints it.

**The steps left to you**

1. Compute the size from the extent count.
2. Make the filesystem and the mount point.
3. Write the fstab line and mount from it, so that the line itself is tested.

Answer: Size 1023 times 4 MiB, 4092 MiB. `mkfs.xfs /dev/vg0/logs`, `mkdir -p /var/log/app`, add the line `/dev/vg0/logs /var/log/app xfs defaults 0 0` to `/etc/fstab`, then `mount -a` and check with `findmnt /var/log/app`.

**Form A**

- **a1.** 12 GiB is 12288 MiB, so 1536 extents. `lvcreate -L 12G -n pg vgdata`. Free afterwards: 1023 extents, 8184 MiB. An 8 GiB volume needs 1024 extents, so it fails by one extent (8 MiB).
- **a2.** `dd if=/dev/zero of=/swapfile bs=1M count=2048`, `chmod 600 /swapfile`, `mkswap /swapfile`, `swapon /swapfile`, and the fstab line `/swapfile none swap sw 0 0`. `free -m` shows 2047: the first page holds the swap header, so the usable size is 4 KiB under 2048 MiB and `free` rounds down. Check with `swapon --show`.

**Form B**

- **b1.** 20 GiB is 20480 MiB, so 1280 extents. `lvcreate -L 20G -n cache vgfast`. Free afterwards: 319 extents, 5104 MiB. A 5 GiB volume needs 320 extents, so it fails by one extent (16 MiB).
- **b2.** `lvcreate -L 1G -n swap1 vg0`, `mkswap /dev/vg0/swap1`, `swapon /dev/vg0/swap1`, and the fstab line `/dev/vg0/swap1 none swap sw 0 0`. The two areas hold 2,097,148 KiB and 1,048,572 KiB, 3,145,720 KiB together, which `free -m` rounds down to 3071; `swapon --show` lists both areas.

**Explanation: one point for each**

- A physical volume is a disk or partition with an LVM label, divided into fixed-size extents.
- A volume group pools the extents of one or more physical volumes, so a disk can be added later with `vgextend`.
- A logical volume is a set of extents presented as a block device by the device mapper; it can grow while in use as long as the group has free extents.
- The filesystem is a separate layer and must be resized as well: ext4 and XFS grow while mounted, and XFS cannot be shrunk.
- A line in `/etc/fstab`, by UUID or by the stable `/dev/vg/lv` name, makes the mount persistent; systemd turns each line into a mount unit at boot.

## u02: Boot, systemd units, the journal and local users

**Opening questions**

1. `systemctl daemon-reload` makes systemd read the unit files again. `enable` creates the symlinks named by the `[Install]` section, so the unit is pulled in at boot; `start` only runs it now.
2. `/etc/shadow` holds the hash and `/etc/group` the members. `usermod -aG wheel ana`; without `-a` the supplementary groups are replaced.

**The steps left to you**

1. Create a system account without a home directory and with a no-login shell.
2. Restart the unit and check its state.
3. Read the unit's journal for the current boot.

Answer: The account does not exist. `useradd --system --no-create-home --shell /usr/sbin/nologin ingest`, then `systemctl restart ingest.service` and `systemctl is-active ingest.service`. `journalctl -u ingest.service -b` shows the log. Files the service writes to must also be owned by `ingest`.

**Form A**

- **a1.** File `/etc/systemd/system/sampler.service`. `[Unit]`: `After=network-online.target` and `Wants=network-online.target`. `[Service]`: `User=metrics`, `ExecStart=/usr/local/bin/sampler --interval 5`, `Restart=on-failure`, `RestartSec=3`. `[Install]`: `WantedBy=multi-user.target`. Then `systemctl daemon-reload` and `systemctl enable --now sampler.service`.
- **a2.** `rotate-captures.service`: `[Service]` with `Type=oneshot` and `ExecStart=/usr/local/bin/rotate-captures`. `rotate-captures.timer`: `[Timer]` with `OnCalendar=*-*-* 02:30:00` and `Persistent=true`; `[Install]` with `WantedBy=timers.target`. `systemctl daemon-reload`, then `systemctl enable --now rotate-captures.timer` (the timer, not the service). `systemctl list-timers` shows the next run.

**Form B**

- **b1.** File `/etc/systemd/system/relayd.service`. `[Service]`: `User=relay`, `ExecStart=/opt/relay/relayd -c /etc/relay.conf`, `Restart=always`, `RestartSec=10`, `MemoryMax=512M`. `[Install]`: `WantedBy=multi-user.target`. Then `systemctl daemon-reload` and `systemctl enable --now relayd.service`. `systemctl show relayd.service -p MemoryMax` confirms the limit (536870912).
- **b2.** `trim-traces.timer`: `[Timer]` with `OnCalendar=Mon *-*-* 04:15:00` and `RandomizedDelaySec=10min`; `[Install]` with `WantedBy=timers.target`. A matching `trim-traces.service` with `Type=oneshot` and the `ExecStart` line must exist. `systemd-analyze calendar "Mon *-*-* 04:15:00"` prints the next elapse time. `systemctl daemon-reload`, then `systemctl enable --now trim-traces.timer`.

**Explanation: one point for each**

- The kernel mounts the root filesystem and starts systemd as process 1, which reads unit files from `/usr/lib/systemd/system`, `/run/systemd/system` and `/etc/systemd/system`, the last taking precedence.
- It activates the default target; `Wants=` and `Requires=` pull units in and `After=` and `Before=` order them, and units with no ordering between them start in parallel.
- Each service runs in its own control group, so systemd knows every process of the unit and can limit or stop them together.
- `systemctl --failed` lists failed units and `systemctl status UNIT` shows the state, the exit code or signal and the last log lines.
- `journalctl -u UNIT -b` gives the full log of the current boot; exit codes from 200 upwards, such as 203/EXEC and 217/USER, come from systemd's own setup steps, not from the program.

## u03: Addresses, routes, listening sockets and reachability

**Opening questions**

1. A /22 spans four values of the third octet, here 4 to 7. Network 10.20.4.0, broadcast 10.20.7.255, $2^{10} - 2 = 1022$ usable addresses.
2. `ss -ltnp` (run as root to see every process). A socket bound to 127.0.0.1 accepts connections only over the loopback interface, so a remote client gets connection refused.

**The steps left to you**

1. Test each destination against the /22, the /16 and the default route.
2. A `scope link` route has no gateway: the destination is asked for directly with ARP.
3. Name the `ip` subcommand that resolves one destination.

Answer: 10.30.8.5 goes via 10.20.7.254 (the /16). 10.20.7.200 lies inside 10.20.4.0/22 and is delivered directly on `eth0`. 8.8.8.8 goes via 10.20.4.1 (default). `ip route get 10.30.8.5` prints the chosen route.

**Form A**

- **a1.** A /26 has blocks of 64: network 172.16.45.128, broadcast 172.16.45.191, 62 usable addresses. 172.16.45.200 lies in 172.16.45.192/26, a different subnet, so it is reached through a gateway.
- **a2.** `ip addr add 192.168.50.10/24 dev eth1`, `ip link set eth1 up`, `ip route add 10.99.0.0/16 via 192.168.50.1`. They change kernel state only; nothing is written to disk. Persist them in the host's network configuration: a NetworkManager profile with `nmcli connection modify`, a netplan file, or a systemd-networkd `.network` file.

**Form B**

- **b1.** A /27 has blocks of 32: network 192.168.9.64, broadcast 192.168.9.95, 30 usable addresses. 192.168.9.100 lies in 192.168.9.96/27, a different subnet, so it is reached through a gateway.
- **b2.** `ip addr add 10.8.3.20/23 dev ens4`, `ip link set ens4 up`, `ip route add default via 10.8.2.1`. The /23 covers 10.8.2.0 to 10.8.3.255, so 10.8.2.1 is on-link and the route is accepted. `ip route get 1.1.1.1` must print `via 10.8.2.1 dev ens4 src 10.8.3.20`.

**Explanation: one point for each**

- Link and address: `ip -br addr` must show the interface up with the expected address and prefix.
- Route: `ip route get DESTINATION` shows the interface and gateway chosen, and the gateway must answer.
- Names: test by IP address first; if that works and the name does not, the fault is resolution (`getent hosts NAME`).
- Listener: `ss -ltnp` on the server must show the process bound to the right address and port, not only to loopback.
- Filter: a refusal means no listener, a timeout suggests a drop; check `nft list ruleset` and watch with `tcpdump` whether the SYN arrives and whether a reply leaves.
