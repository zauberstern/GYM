# How Linux Works: What Every Superuser Should Know: Test Forms

`LNX-601` · [assignment sheets](ward.md) · [answer key](ward.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Block devices, LVM, filesystems and persistent mounts

`LNX-601/ward/u01`

**Form A**

- **a1.** `vgdisplay vgdata` reports PE Size 8.00 MiB, Total PE 3839, Alloc PE 1280, Free PE 2559. How many extents does a new 12 GiB logical volume `pg` take, how much space is free afterwards, and can a further 8 GiB volume then be created? Give the command for `pg`.
- **a2.** `free -m` shows `Swap: 0 0 0` on a host whose root filesystem is ext4. Add a 2 GiB swap file at `/swapfile` that is active now and after a reboot. Give the commands and the fstab line, and say what `free -m` shows as the swap total and why it is not 2048.

**Form B**

- **b1.** `vgdisplay vgfast` reports PE Size 16.00 MiB, Total PE 3199, Alloc PE 1600, Free PE 1599. How many extents does a new 20 GiB logical volume `cache` take, how much space is free afterwards, and can a further 5 GiB volume then be created? Give the command for `cache`.
- **b2.** A host has 2047 MiB of swap from a swap file and a volume group `vg0` with free space. Add 1 GiB of swap on a new logical volume `swap1`, active now and after a reboot. Give the commands and the fstab line, and say what `free -m` then shows as the swap total.

**Explain (both forms).** Explain the layers between a raw disk and a mounted directory when LVM is used, and what each layer lets you change later without reinstalling.

## u02: Boot, systemd units, the journal and local users

`LNX-601/ward/u02`

**Form A**

- **a1.** Write a unit file for `/usr/local/bin/sampler --interval 5` that runs as user `metrics`, is restarted 3 seconds after any failure, starts only after the network is online, and starts at boot in the normal multi-user state. Give the path, the directives by section, and the commands that activate it.
- **a2.** The script `/usr/local/bin/rotate-captures` must run every day at 02:30 from a systemd timer, and a run missed while the host was off must be made up at the next boot. Give the two unit files by section and the command that activates the schedule, and the command that lists the next run.

**Form B**

- **b1.** Write a unit file for `/opt/relay/relayd -c /etc/relay.conf` that runs as user `relay`, is always restarted 10 seconds after it exits, may use at most 512 MiB of memory, and starts at boot in the normal multi-user state. Give the path, the directives by section, and the commands that activate it.
- **b2.** The script `/usr/local/bin/trim-traces` must run every Monday at 04:15 from a systemd timer, with a random delay of up to 10 minutes. Give the timer's directives by section, the command that checks the calendar expression before it is used, and the command that activates the schedule.

**Explain (both forms).** Explain what systemd does between the kernel starting process 1 and a login prompt, and how you find out why one service did not come up.

## u03: Addresses, routes, listening sockets and reachability

`LNX-601/ward/u03`

**Form A**

- **a1.** A host has the address 172.16.45.130/26. Give the network address, the broadcast address and the number of usable host addresses, and say whether 172.16.45.200 is reached directly or through a gateway.
- **a2.** With `ip` only, give the commands that put 192.168.50.10/24 on `eth1`, bring the interface up and send traffic for 10.99.0.0/16 through 192.168.50.1. Say why these settings are gone after a reboot and name one way to make them permanent.

**Form B**

- **b1.** A host has the address 192.168.9.77/27. Give the network address, the broadcast address and the number of usable host addresses, and say whether 192.168.9.100 is reached directly or through a gateway.
- **b2.** With `ip` only, give the commands that put 10.8.3.20/23 on `ens4`, bring the interface up and set the default route through 10.8.2.1. Say whether that gateway is on the same subnet as the new address, and give the command that verifies which route a packet to 1.1.1.1 takes.

**Explain (both forms).** Explain how you work out, layer by layer, why a client cannot reach a TCP service on a Linux host.
