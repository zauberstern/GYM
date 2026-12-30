# Container Security: Fundamental Technology Concepts that Protect Containerized Applications: Answer Key

`SEC-701` · [assignment sheets](rice.md) · [test forms](rice.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: What a container is: capabilities, cgroups and namespaces

**Opening questions**

1. `CAP_CHOWN` for changing ownership and `CAP_SYS_ADMIN` for mounting.
2. A new PID namespace, and a fresh `/proc` mounted inside it (in its own mount namespace), because `ps` reads `/proc`.

**The steps left to you**

1. Name the capability each of (b), (c) and (d) would need.
2. Conclude for each whether it succeeds with an empty capability set.

Answer: (a) succeeds. (b) fails: it needs `CAP_CHOWN`. (c) fails: bypassing file permissions needs `CAP_DAC_OVERRIDE`, and user 0 is neither the owner nor granted access by the mode bits. (d) fails: it needs `CAP_SYS_ADMIN`.

**Form A**

- **a1.** `memory.max` is $512 \times 1048576 = 536870912$. `cpu.max` is `25000 100000`. The thread gets 25 ms in every 100 ms period, so 2.5 seconds of CPU time over 10 seconds, and it is throttled in all 100 periods.
- **a2.** (a) succeeds: `CAP_NET_ADMIN` covers network configuration in the pod's own namespace. (b) fails: no `CAP_CHOWN`. (c) fails: it needs `CAP_SYS_MODULE`. (d) fails: the capability applies to the pod's network namespace, not the host's, unless `hostNetwork` is true. The pod is rejected under baseline, which allows adding only the capabilities on its fixed list of runtime defaults, and `NET_ADMIN` is not on that list.

**Form B**

- **b1.** `memory.max` is $128 \times 1048576 = 134217728$. `cpu.max` is `150000 100000`. The quota is 150 ms of CPU time per 100 ms period, so 3 seconds of CPU time over 2 seconds. Four threads running in parallel use 150 ms of CPU time in 37.5 ms of wall time, after which all four are paused for the remaining 62.5 ms of the period.
- **b2.** (a) succeeds, and the effect does not stay inside: the wall clock is not namespaced, so the whole node and every other container see the changed time. (b) fails without `CAP_CHOWN`. (c) fails without `CAP_SYS_ADMIN`. The pod is rejected under baseline because `SYS_TIME` is not on the list of capabilities that may be added.

**Explanation: one point for each**

- Namespaces restrict what the process can see: process IDs, mounts, network interfaces, host name, IPC objects and user IDs.
- Control groups restrict what it can use: memory, CPU time, number of processes and I/O.
- Capabilities split the powers of user 0 into pieces, so that a container process can be given only the ones it needs.
- All containers on a node share one kernel, so a kernel flaw or an excess privilege reaches across the boundary in a way it would not between virtual machines.
- Without a user namespace, user 0 in the container is user 0 on the host, which is why images should run as another user.

## u02: Strengthening isolation: seccomp, AppArmor, sandboxed runtimes and runtime detection

**Opening questions**

1. The system calls a process makes, by name and optionally by argument. A call that is not allowed can be failed with an error code, logged, or answered by killing the process.
2. gVisor runs a kernel written for user space that receives the container's system calls and makes only a small set of calls to the host. Kata runs each pod in a small virtual machine with its own guest kernel, so the boundary is the hypervisor.

**The steps left to you**

1. Apply the two rules to a write and to a read.
2. Decide whether the kubelet starts a container whose named profile is not loaded.
3. Name the command that lists the loaded profiles on a node.

Answer: With the profile loaded, `touch /tmp/x` fails with permission denied and `cat /etc/hostname` works. On a node without the profile the container is not started and the pod reports the missing profile. `aa-status` on the node lists the loaded profiles.

**Form A**

- **a1.** (a) fires. (b) fires at every container start, a false alarm. (c) does not fire: the process name is `python3`. (d) does not fire: the namespace differs. Adding `and proc.tty != 0` limits the rule to shells attached to a terminal, which removes (b) and keeps (a). Falco only detects and reports; stopping the shell needs a preventive control such as no RBAC permission on `pods/exec`, or an image without a shell.
- **a2.** (a) The pod is scheduled, but the sandbox cannot be created; it stays in `ContainerCreating` with a failed sandbox creation event. (b) The API server rejects the pod at admission because the RuntimeClass does not exist. The `scheduling.nodeSelector` field of the RuntimeClass is merged into the pod so that it only lands on labelled nodes. Inside the sandbox the process's system calls are handled by gVisor's own user-space kernel, not directly by the host kernel.

**Form B**

- **b1.** (a) fires. (b) does not: the file is opened for reading only. (c) does not: the path does not start with `/etc/`. (d) does not: the `container` macro excludes host processes. With a read-only root filesystem the open in (a) fails with a read-only file system error, so the write is blocked. The default `open_write` macro only matches opens that succeeded, so the blocked attempt produces no alert; a second rule must match failed opens for writing, for example with `evt.failed = true`, for the attempt to be both blocked and detected.
- **b2.** The scheduler counts requests plus overhead: 416Mi of memory and 750m of CPU. A ResourceQuota counts the overhead as well. The system call lands in the guest kernel of the pod's virtual machine, not in the host kernel; to reach the host a process would have to break out through the hypervisor.

**Explanation: one point for each**

- seccomp reduces the kernel's attack surface by refusing system calls the workload never needs; it prevents.
- AppArmor restricts what an allowed call may touch, by path, capability and network access, per profile loaded on the node; it prevents.
- A sandboxed runtime puts another kernel between the workload and the host, at a cost in overhead and compatibility, and is chosen per pod with a RuntimeClass.
- Falco watches system calls and reports events that match rules; it detects and does not block.
- A blocked attempt leaves no trace unless a detection rule also matches failed or denied actions, so each attack in the log needs both a control and a record.

## u03: Images, vulnerabilities, signatures, admission and secrets

**Opening questions**

1. A tag is a mutable pointer that can be pushed again with different content. A digest reference, `registry.internal:5000/api@sha256:...`, names the content itself.
2. The packages and libraries in an artefact with their versions. A scanner matches those versions against vulnerability databases, and can do so again later without the image.

**The steps left to you**

1. Say which object the mirror failed to copy.
2. Say what the signature refers to when the tag is repointed to a new digest.

Answer: The mirror copied the image but not the separate signature object, so the offline registry holds nothing to verify. The mirroring step must copy the signature object too (for example with `cosign copy`) and any attestations. If the tag is later repointed, the new digest has no signature, so verification fails; the old signature still refers to the old digest only.

**Form A**

- **a1.** 5 findings count (1 critical and 4 high with fixes), so the exit code is 1 and the pipeline fails. After the rebuild no fixable finding is left, so the exit code is 0. The image still has 1 critical and 1 high finding without a fix; `--ignore-unfixed` hides them, so they must be tracked another way, for example with a second report that does not gate.
- **a2.** No: environment variables are fixed when the container starts, so the pod must be restarted. A Secret mounted as a volume is updated in place by the kubelet after a delay, except for a mount that uses `subPath`, which is never updated. An environment variable is inherited by every child process and is readable in `/proc/<pid>/environ`, and it tends to end up in crash dumps and debug output; a file can be given a narrow mode and read once.

**Form B**

- **b1.** (a) 3 findings count, exit code 1. (b) 1 finding counts, exit code 1. (c) 0 findings count, exit code 0. The MEDIUM findings count in none of the three because of the severity filter.
- **b2.** The first provider is used for writing, so new Secrets are stored encrypted; read directly from etcd their value starts with `k8s:enc:aescbc:v1:key1:`. Secrets written earlier stay in plain form until they are written again, and are still readable because `identity` is in the list. Rewriting them all, for example `kubectl get secrets --all-namespaces -o json | kubectl replace -f -`, encrypts them. With `identity` first, new writes would be stored unencrypted while old encrypted ones could still be read.

**Explanation: one point for each**

- The build produces an image identified by a digest; everything later refers to that digest, never to a tag.
- A bill of materials records what is inside, and a scan of it shows which known vulnerabilities are present at that moment.
- Provenance in the SLSA sense records which builder made the artefact from which source, so that an image built elsewhere can be told apart.
- A signature binds the digest to an identity or key; it proves who vouches for the image, not that the image is safe.
- The admission controller is the enforcement point: it verifies signature and attestations for each pod and refuses the rest, including when the registry is an offline mirror.
