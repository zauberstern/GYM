# LNX-601 project: a tuned host and a low-jitter data plane

A Linux host built from one command, a small network service written against the kernel's fastest interfaces, and a benchmark that shows what each tuning step bought. The repository is public and separate from this one.

## What is built

| Part | Contents | Trains for |
| :--- | :--- | :--- |
| 1. Provisioning | Ansible or Talos on local QEMU and libvirt virtual machines, from a network boot or a base image. It applies sysctl settings, huge pages, CPU isolation, NUMA pinning, interrupt affinity and software RAID over virtual NVMe devices | LFCS: operations deployment, storage, networking |
| 2. Ingestion service | A service in Rust or C++ that receives fixed-size records over the network and appends them to a log, built on `io_uring`. An XDP program in front of it drops traffic that does not match the expected port and length | Systems programming at the kernel boundary |
| 3. Benchmark harness | A load generator with a fixed rate and open-loop arrivals, so that a slow server cannot hide its own delays. It records throughput and p50, p99 and p99.99 latency, with `perf` flame graphs and `ftrace` captures for each configuration | Measurement |

## The experiment

One baseline run on an untuned host, then one change at a time, in this order: CPU isolation and pinning; interrupt affinity; huge pages; NUMA placement; the XDP filter; the I/O queue settings. Each step is run three times. A step is reported only if the three runs agree within 5%.

## What must be published

| File | Contents |
| :--- | :--- |
| `report.md` | The table of every step with throughput and the three latency percentiles, and one paragraph per step on why it helped, did nothing or hurt |
| `runs/` | Raw latency histograms, flame graphs and trace captures for every run |
| `host.md` | The machine, the hypervisor, the kernel version and every setting, so that a stranger can repeat it |
| `faults/` | Six scripts, each of which breaks one thing on a fresh virtual machine. They are the list the recorded defence picks from |
| `Makefile` | `make host`, `make bench`, `make fault N=`, `make clean` |

## Acceptance checks

- [ ] `make host` builds the tuned virtual machine from a clean clone.
- [ ] The harness reproduces its own numbers within 5% on three runs.
- [ ] The load generator is open-loop, and the report says how coordinated omission was avoided.
- [ ] Every step in the report links to its raw data.
- [ ] The report states plainly which steps made no measurable difference on virtual hardware.

## Limits

A virtual machine hides part of what this course is about: cache behaviour, real interrupts and real devices. The report must say so. The stretch goal repeats the experiment on physical hardware with a device passed through to a guest.

## Links to other courses

- `SIL-701` explains why these settings work; this project measures whether they do.
- `SEC-701` builds its cluster on this host image.
- `ACC-801` uses the same harness discipline and the NUMA work.
