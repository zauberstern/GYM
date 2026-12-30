# Container Security: Fundamental Technology Concepts that Protect Containerized Applications: Assignment Sheets

`SEC-701` · Liz Rice · O'Reilly, 2020, first edition; 14 chapters · [course reading page](README.md) · [test forms](rice.tests.md) · [answer key](rice.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: What a container is: capabilities, cgroups and namespaces

`SEC-701/rice/u01` · read: Chapters 1 to 4: Container Security Threats; Linux System Calls, Permissions, and Capabilities; Control Groups; Container Isolation · 5 hours

The edition's own exercises: Follow chapter 4 and build an isolated process by hand with `unshare` and a new root filesystem.

**Before reading, attempt these two questions.**

1. Which Linux capability does `chown` on a file owned by another user need, and which one does `mount` need?
2. Which namespace must a process be given so that `ps` shows only its own process tree, and what else must be done for `ps` to reflect it?

**Worked example.** A container has the limits `memory: 256Mi` and `cpu: 500m` on a node with cgroup v2. What do `memory.max` and `cpu.max` contain, what happens when the process holds 300 MiB of memory, and what happens when it tries to use a whole core?

1. 256 MiB is $256 \times 1024 \times 1024 = 268435456$ bytes, written to `memory.max`.
2. 500m is half a core: 50000 microseconds of CPU time per 100000 microsecond period, so `cpu.max` holds `50000 100000`.
3. Memory cannot be throttled. When usage would pass `memory.max` and nothing can be reclaimed, the kernel kills a process in the cgroup; the container shows the reason `OOMKilled` and exit code 137.
4. CPU can be throttled. After 50 ms of CPU time in a period the cgroup is paused until the next period; nothing is killed.

Answer: `memory.max` is 268435456 and `cpu.max` is `50000 100000`. At 300 MiB the container is killed and restarted; at full CPU demand it is throttled to half a core.

**Now you, with some steps given.** A container runs as user 0 with `capabilities: drop: [ALL]` and no added capabilities. Which of these succeed: (a) listening on TCP port 8080, (b) `chown` of a file to user 1000, (c) reading a file owned by user 1000 with mode 0600, (d) `mount -t tmpfs`?

1. User 0 without capabilities is treated like any other user by the kernel's permission checks.
2. (a) succeeds: a port above 1023 needs no capability.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why a container is an ordinary process with a restricted view, and what each kernel mechanism restricts.

Sit it: `make sit UNIT=SEC-701/rice/u01`

<a id="u02"></a>

## u02: Strengthening isolation: seccomp, AppArmor, sandboxed runtimes and runtime detection

`SEC-701/rice/u02` · read: Chapter 8, Strengthening Container Isolation; chapter 9, Breaking Container Isolation; chapter 13, Container Runtime Protection; read with the Falco documentation listed as a reference · 6 hours

**Before reading, attempt these two questions.**

1. What does a seccomp profile filter, and what can it do with a call that is not allowed?
2. How does gVisor reduce the host kernel's exposure to a container, and how does Kata Containers do it differently?

**Worked example.** A node has the file `/var/lib/kubelet/seccomp/profiles/api.json` with `"defaultAction": "SCMP_ACT_ERRNO"` and one `syscalls` entry with action `SCMP_ACT_ALLOW` naming the calls the service uses, among them `openat`, `read`, `write` and `futex`, but not `ptrace` or `mount`. Write the pod field that applies it, and say what the process sees when it calls `openat`, when it calls `ptrace`, and what happens on a node where the file is missing.

1. A local profile is named relative to the kubelet's seccomp directory: `securityContext: seccompProfile: type: Localhost`, `localhostProfile: profiles/api.json`.
2. `openat` is on the list with the allow action, so it runs normally.
3. `ptrace` is not listed, so the default action applies: the call is not executed and returns an error, by default `EPERM`. The process keeps running.
4. On a node without the file the runtime cannot load the profile, so the container is not created and the pod reports a container creation error; it does not start unconfined.

Answer: `seccompProfile` with type `Localhost` and `localhostProfile: profiles/api.json`; `openat` works, `ptrace` fails with `EPERM`, and on a node without the file the container does not start.

**Now you, with some steps given.** An AppArmor profile named `k8s-deny-write` contains the rules `file,` and `deny /** w,`. A container sets `securityContext: appArmorProfile: type: Localhost`, `localhostProfile: k8s-deny-write`. What happens when the process runs `touch /tmp/x` and `cat /etc/hostname` on a node where the profile is loaded, and what happens on a node where it is not loaded?

1. `file,` allows file access in general and `deny /** w,` then denies writing to every path; a deny rule wins over an allow rule.
2. AppArmor profiles live in the node's kernel and must be loaded on every node that may run the pod.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how seccomp, AppArmor, a sandboxed runtime and Falco fit together, and which of them prevent and which detect.

Sit it: `make sit UNIT=SEC-701/rice/u02`

<a id="u03"></a>

## u03: Images, vulnerabilities, signatures, admission and secrets

`SEC-701/rice/u03` · read: Chapter 6, Container Images; chapter 7, Software Vulnerabilities in Images; chapter 11, Securely Connecting Components with TLS; chapter 12, Passing Secrets to Containers; read with the Sigstore and Kyverno documentation and the SLSA specification listed as references · 6 hours

**Before reading, attempt these two questions.**

1. Why does deploying `registry.internal:5000/api:1.4` not fix which bytes will run, and what reference does?
2. What does a software bill of materials list, and how does a scanner use it?

**Worked example.** A Kyverno ClusterPolicy with enforcement has one `verifyImages` rule: `imageReferences: [registry.internal:5000/tenant-a/*]` and one attestor with a Cosign public key. Three pods are created with the images (a) `registry.internal:5000/tenant-a/api:1.4`, signed with that key, (b) `registry.internal:5000/tenant-a/api:1.5`, unsigned, and (c) `docker.io/library/nginx:1.27`. What happens to each?

1. The rule only applies to images matching the reference pattern; (a) and (b) match, (c) does not.
2. (a): the signature for the image's digest verifies against the key, so the pod is admitted. Kyverno also rewrites the image reference to its digest, so the tag cannot be repointed afterwards.
3. (b): no signature verifies, and the policy enforces, so the admission request is denied.
4. (c): the rule does not apply, so nothing in this policy stops it.

Answer: (a) admitted and pinned to its digest, (b) denied, (c) admitted. A second policy restricting pods to the internal registry is needed to close (c).

**Now you, with some steps given.** An image is signed with Cosign in CI and then mirrored into an offline registry by copying only the tag `tenant-a/api:1.4`. In the offline cluster `cosign verify --key cosign.pub` reports that no signatures were found, although the digest is identical to the one signed. Why, and what must the mirroring step do? What would verification report if someone later pushed different content under the same tag?

1. A Cosign signature is a statement about an image digest, not about a tag.
2. By default Cosign stores the signature in the same repository as a separate object under a tag derived from the digest, of the form `sha256-<digest>.sig`.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain the chain of evidence from a source commit to an admitted pod, and what each link proves.

Sit it: `make sit UNIT=SEC-701/rice/u03`
