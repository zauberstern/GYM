# Container Security: Fundamental Technology Concepts that Protect Containerized Applications: Test Forms

`SEC-701` · [assignment sheets](rice.md) · [answer key](rice.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: What a container is: capabilities, cgroups and namespaces

`SEC-701/rice/u01`

**Form A**

- **a1.** A container has the limits `memory: 512Mi` and `cpu: 250m` on a cgroup v2 node. Give the contents of `memory.max` and `cpu.max`. The container runs one thread in a busy loop for 10 seconds of wall time: how much CPU time does it receive and in how many periods is it throttled?
- **a2.** A container runs as user 0 with `capabilities: drop: [ALL]`, `add: [NET_ADMIN]`, in a pod with its own network namespace. Which of these succeed: (a) adding a route inside the pod, (b) `chown` of a file to another user, (c) loading a kernel module, (d) changing the node's routing table? Would a namespace that enforces the baseline Pod Security Standard admit the pod?

**Form B**

- **b1.** A container has the limits `memory: 128Mi` and `cpu: 1500m` on a cgroup v2 node. Give the contents of `memory.max` and `cpu.max`. The container runs four busy threads for 2 seconds of wall time on a node with four idle cores: how much CPU time does it receive in total, and after how much wall time in each period is the quota used up?
- **b2.** A container runs as user 0 with `capabilities: drop: [ALL]`, `add: [SYS_TIME]`. Which of these succeed: (a) setting the system clock, (b) `chown` of a file to another user, (c) `mount -t tmpfs`? For any that succeeds, say whether the effect stays inside the container. Would a namespace that enforces the baseline Pod Security Standard admit the pod?

**Explain (both forms).** Explain why a container is an ordinary process with a restricted view, and what each kernel mechanism restricts.

## u02: Strengthening isolation: seccomp, AppArmor, sandboxed runtimes and runtime detection

`SEC-701/rice/u02`

**Form A**

- **a1.** A Falco rule has the condition `spawned_process and container and proc.name in (bash, sh) and k8s.ns.name = tenant-a` and priority `WARNING`. Say whether it fires for: (a) `kubectl exec -it web -- sh` in `tenant-a`, (b) a container in `tenant-a` whose entrypoint is `sh -c ./start.sh`, (c) `kubectl exec web -- python3 -c pass` in `tenant-a`, (d) `kubectl exec -it api -- bash` in `tenant-b`. Name one extra condition that removes the false alarm, and say whether the rule stops the shell.
- **a2.** A cluster has `kind: RuntimeClass` named `gvisor` with `handler: runsc`. Describe what happens to a pod with `runtimeClassName: gvisor` in each case: (a) it lands on a node whose containerd has no `runsc` handler configured, (b) it names `runtimeClassName: gvisr`, which does not exist. Which RuntimeClass field keeps such pods off nodes without the handler, and which kernel does a process in a correctly sandboxed pod talk to?

**Form B**

- **b1.** A Falco rule has the condition `open_write and container and fd.name startswith /etc/`. Say whether it fires for: (a) a container process appending to `/etc/passwd` on a writable root filesystem, (b) a container process running `cat /etc/passwd`, (c) a container process writing `/tmp/etc/x`, (d) an administrator editing `/etc/hosts` on the node itself. The container is then given `readOnlyRootFilesystem: true`: what happens to (a), and what must the rule match for the blocked attempt still to be recorded?
- **b2.** A cluster has a RuntimeClass `kata` with `handler: kata-qemu` and `overhead: podFixed:` of `memory: 160Mi` and `cpu: 250m`. A pod with `runtimeClassName: kata` has one container requesting `memory: 256Mi` and `cpu: 500m`. What does the scheduler count for the pod, does a namespace ResourceQuota count the overhead, and where does a system call made by the container land?

**Explain (both forms).** Explain how seccomp, AppArmor, a sandboxed runtime and Falco fit together, and which of them prevent and which detect.

## u03: Images, vulnerabilities, signatures, admission and secrets

`SEC-701/rice/u03`

**Form A**

- **a1.** A Trivy scan of an image reports 2 CRITICAL findings, of which 1 has a fixed version, and 5 HIGH findings, of which 4 have a fixed version. The pipeline runs `trivy image --severity CRITICAL,HIGH --ignore-unfixed --exit-code 1` on the image. How many findings count and what is the exit code? After a rebuild that applies every available fix, what is the exit code, and what does the gate no longer show?
- **a2.** A pod reads the Secret `db-pass` through an environment variable set with `secretKeyRef`. The Secret is updated in the API. Does the running process see the new value? How would a volume mount behave, with and without `subPath`? Name one way the environment variable form exposes the value more widely than a file does.

**Form B**

- **b1.** A Trivy scan of an image reports 0 CRITICAL findings, 3 HIGH findings, of which 1 has a fixed version, and 12 MEDIUM findings, of which 9 have a fixed version. Give the number of findings that count and the exit code for each of three gates: (a) `--severity CRITICAL,HIGH --exit-code 1`, (b) the same with `--ignore-unfixed`, (c) `--severity CRITICAL --exit-code 1`.
- **b2.** An API server is started with an EncryptionConfiguration whose entry for `secrets` lists the providers in the order `aescbc` with one key named `key1`, then `identity`. How are new Secrets stored, what about Secrets written before the change, how do you bring those in line, and what would change if `identity` were listed first?

**Explain (both forms).** Explain the chain of evidence from a source commit to an admitted pod, and what each link proves.
