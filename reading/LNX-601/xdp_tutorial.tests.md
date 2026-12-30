# XDP Hands-On Tutorial: Test Forms

`LNX-601` · [assignment sheets](xdp_tutorial.md) · [answer key](xdp_tutorial.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: An XDP packet filter: loading, parsing, maps and verdicts

`LNX-601/xdp_tutorial/u01`

**Form A**

- **a1.** A frame carries one 802.1Q VLAN tag that is present in the packet data, then IPv4 with `ihl` equal to 6, then TCP. Give the byte offsets from the start of the frame of the IP protocol field and of the TCP destination port, and the number of bytes the program must have proved readable before it reads that port.
- **a2.** Give the `ip` commands that attach the section `xdp` of the object file `filter.o` to `eth0` in native driver mode, show that a program is attached, and detach it. Say what changes when `xdpgeneric` is used instead.

**Form B**

- **b1.** A frame carries no VLAN tag and holds IPv6 with no extension header, then UDP. Give the EtherType, the byte offsets from the start of the frame of the IPv6 next-header field and of the UDP destination port, and the number of bytes the program must have proved readable before it reads that port.
- **b2.** Give the `bpftool` commands that list the loaded programs, show which programs are attached to network interfaces and print the contents of the map named `drop_cnt`, and say where the output of `bpf_printk` is read. Say what `xdpoffload` asks for in place of `xdpdrv`.

**Explain (both forms).** Explain why an XDP filter drops unwanted packets at lower cost than a packet-filter rule in the network stack, and what the verifier demands of the program in exchange.
