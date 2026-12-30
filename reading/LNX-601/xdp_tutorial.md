# XDP Hands-On Tutorial: Assignment Sheets

`LNX-601` · xdp-project contributors · The `xdp-tutorial` repository of the xdp-project on GitHub, lesson directories as on the main branch in December 2026 · [course reading page](README.md) · [test forms](xdp_tutorial.tests.md) · [answer key](xdp_tutorial.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: An XDP packet filter: loading, parsing, maps and verdicts

`LNX-601/xdp_tutorial/u01` · read: Lessons `basic01-xdp-pass` to `basic04-pinning-maps` and `packet01-parsing` · 4 hours

The edition's own exercises: The assignments at the end of each lesson, done in the tutorial's `testenv` before reading the solutions directory

**Before reading, attempt these two questions.**

1. Name the five XDP return codes and say what happens to the packet for each.
2. Why must an XDP program compare a pointer into the packet with `data_end` before it reads through that pointer?

**Worked example.** Describe, in order, the checks an XDP program makes to drop IPv4 UDP datagrams to destination port 9000 and pass everything else, and give the byte offsets from the start of the frame of the IP protocol field and of the UDP destination port when there is no VLAN tag and no IP option.

1. Take `data` and `data_end` from the context. Point an Ethernet header at `data`; if `eth + 1 > data_end`, return `XDP_PASS`.
2. If `eth->h_proto` is not `bpf_htons(ETH_P_IP)`, return `XDP_PASS`.
3. Point an IP header just after the Ethernet header and check `ip + 1 > data_end` in the same way. If `ip->protocol` is not `IPPROTO_UDP`, pass.
4. The IP header length is `ip->ihl * 4`; reject values under 20, point a UDP header that many bytes after the IP header and bounds-check it.
5. If `udp->dest` equals `bpf_htons(9000)`, return `XDP_DROP`; otherwise `XDP_PASS`.
6. Offsets: Ethernet is 14 bytes, the protocol field is byte 9 of the IP header, so offset 23. UDP starts at 14 + 20 = 34 and its destination port is its third and fourth bytes: offsets 36 and 37.

Answer: Bounds check, EtherType, bounds check, protocol, header length, bounds check, port, in that order. Protocol field at offset 23, destination port at offsets 36 and 37.

**Now you, with some steps given.** The filter is to count the packets it drops in a map of type `BPF_MAP_TYPE_PERCPU_ARRAY` with one entry named `drop_cnt`. Say what the program must do with the result of the lookup, why no atomic operation is needed, and how user space gets one total on a host with 16 CPUs.

1. `bpf_map_lookup_elem` returns a pointer to the value or null.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why an XDP filter drops unwanted packets at lower cost than a packet-filter rule in the network stack, and what the verifier demands of the program in exchange.

Sit it: `make sit UNIT=LNX-601/xdp_tutorial/u01`
