# XDP Hands-On Tutorial: Answer Key

`LNX-601` · [assignment sheets](xdp_tutorial.md) · [test forms](xdp_tutorial.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: An XDP packet filter: loading, parsing, maps and verdicts

**Opening questions**

1. `XDP_PASS` hands it to the normal network stack. `XDP_DROP` discards it. `XDP_TX` sends it back out of the interface it arrived on. `XDP_REDIRECT` sends it to another interface, another CPU or an AF_XDP socket. `XDP_ABORTED` discards it and raises the `xdp_exception` tracepoint; it marks a program error.
2. The verifier checks at load time that every packet access is provably inside the packet. Without the comparison on the path to the read, the program is rejected and never runs; there is no run-time fault to fall back on.

**The steps left to you**

1. State the check the verifier demands before the pointer is used.
2. Say who else can write the slot this CPU sees.
3. Say what one lookup from user space returns for a per-CPU map and what must be done with it.

Answer: The pointer must be tested for null before the increment or the verifier rejects the program. Each CPU has its own copy of the value and the program cannot be interrupted by itself on that CPU, so a plain increment is safe. A lookup from user space returns one value per possible CPU, 16 here, and the reader sums them; `bpftool map dump name drop_cnt` shows them all.

**Form A**

- **a1.** Ethernet 14 plus the tag 4 puts the IP header at 18, so the protocol field is at 27. The IP header is 24 bytes, so TCP starts at 42 and its destination port is at offsets 44 and 45. The program must have proved 46 bytes readable.
- **a2.** `ip link set dev eth0 xdpdrv obj filter.o sec xdp`; `ip link show dev eth0` then prints a `prog/xdp id` line; `ip link set dev eth0 xdpdrv off` detaches. With `xdpgeneric` the program runs later, in the core stack after the socket buffer has been allocated: it works with any driver but loses most of the speed gain.

**Form B**

- **b1.** EtherType 0x86DD. The IPv6 header starts at 14 and its next-header field is its seventh byte: offset 20. The header is a fixed 40 bytes, so UDP starts at 54 and its destination port is at offsets 56 and 57. The program must have proved 58 bytes readable.
- **b2.** `bpftool prog show`, `bpftool net show`, `bpftool map dump name drop_cnt`. `bpf_printk` writes to the trace buffer, read with `cat /sys/kernel/tracing/trace_pipe` or `bpftool prog tracelog`. `xdpoffload` asks the network card itself to run the program, which only a few cards support; `xdpdrv` runs it on the host CPU inside the driver.

**Explanation: one point for each**

- In native mode the program runs inside the driver's receive routine, before a socket buffer is allocated, so a drop costs little more than reading the headers.
- A netfilter rule runs after allocation and after the packet has entered the stack, so the per-packet work has already been spent.
- The bytecode is compiled to machine code and runs on the CPU that received the packet, with no context switch and no copy.
- The verifier accepts a program only if every memory access is proved in bounds, every map lookup is null-checked, loops are bounded and the stack stays within 512 bytes.
- State lives in maps shared with user space; per-CPU maps let every receive queue count without contending for one cache line.
