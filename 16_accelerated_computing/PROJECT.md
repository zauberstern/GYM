# ACC-801 project: one kernel, one fabric, one serving benchmark

Three pieces of work that together cover parallel hardware and the network that joins it: a GPU kernel measured against the hardware's limit, a data-centre fabric that is broken and diagnosed in simulation, and a model served across two machines with its telemetry published. The repository is public and separate from this one.

## What is built

| Part | Contents | Cost |
| :--- | :--- | :--- |
| 1. Kernel | One custom GPU kernel in Triton or CUDA C++: for example a fused normalisation, a quantised matrix multiply or a custom reduction. A reference implementation in plain Python, a test that compares the two on 1,000 random inputs, a baseline to compare against, a profile, and a roofline chart for the machine it ran on | A few hours of one rented GPU, or a local one |
| 2. Fabric lab | A leaf-spine topology in Containerlab with FRRouting: BGP between leaves and spines, equal-cost paths, and queues configured for congestion marking and priority flow control where the simulator supports them. Six scripted faults | Free: runs on one computer |
| 3. Serving benchmark | An open-weight model served across two rented multi-GPU nodes with vLLM or SGLang. First the baseline network tests between the nodes, then the benchmark, with exporters feeding Prometheus and Grafana: time to first token, inter-token latency, throughput and saturation | One sprint of a few days on two rented nodes, with a spending limit set beforehand |
| 4. Postmortem | One bottleneck induced on purpose in part 3 (for example memory on the wrong NUMA node, congestion marking disabled, or the cache exhausted), with how it was found and the curve of the recovery | Part of the sprint |

## The six fabric faults

Each is one command (`make fault N=`). The drill and the recorded defence are the same task: name the fault with evidence, fix it, and show that the fabric passes its check.

| No. | Fault | Evidence expected |
| :-: | :--- | :--- |
| 1 | A BGP session between a leaf and a spine is down because of a wrong autonomous system number | Session state and the log line |
| 2 | One spine advertises a longer path, so traffic avoids it and the remaining links carry everything | The routing table and per-link counters |
| 3 | A mismatched MTU on one link drops large packets only | A ping sweep by size and the interface counters |
| 4 | Equal-cost paths are disabled on one leaf | The forwarding table shows one next hop where there should be several |
| 5 | A route filter drops one rack's prefix | The prefix is missing on the far leaves and present on the near spine |
| 6 | A link flaps every few seconds | Session resets with timestamps, and the effect on a running transfer |

## What must be published

| File | Contents |
| :--- | :--- |
| `kernel/REPORT.md` | The roofline chart, the measured arithmetic intensity, and the share of peak memory bandwidth or arithmetic throughput reached, with the profiler output |
| `fabric/` | The topology file, the six fault scripts and a check script |
| `serving/REPORT.md` | Every figure with a link to the raw telemetry it was drawn from, the machine type, the model, the settings and the price paid |
| `serving/postmortem.md` | The induced bottleneck: symptom, diagnosis, fix, recovery curve |
| `Makefile` | `make test`, `make profile`, `make fabric`, `make fault N=`, `make check` |

## Acceptance checks

- [ ] The kernel matches the reference on 1,000 random inputs within a stated tolerance.
- [ ] The roofline chart states where its two limits came from: a measurement or a data sheet.
- [ ] Each fabric fault runs from one command on a clean clone and the check script fails until it is fixed.
- [ ] Every figure in the serving report can be rebuilt from the published telemetry.
- [ ] The report states the total spent on rented machines.

## Limits

- The simulated fabric shows routing behaviour faithfully and queueing behaviour only roughly. Congestion marking and flow control are practised there and measured only during the rented sprint, if the rented machines expose them at all. The report must say which.
- Two nodes are not a cluster. The serving numbers describe one small configuration on one day.
- Tools in this field change within months. The repository pins versions and dates every claim.

## Links to other courses

- `LNX-601`: NUMA placement and the measurement harness.
- `SEC-701`: BGP and packet-level debugging.
- `QNT-801`: the model being served is a tool here; how such models are trained and evaluated is that course's subject.
- `SIL-701`: the kernel is the hand-written counterpart of what a compiler's back end does.
