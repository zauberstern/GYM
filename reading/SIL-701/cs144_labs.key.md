# CS144 Introduction to Computer Networking: lab checkpoint handouts: Answer Key

`SIL-701` · [assignment sheets](cs144_labs.md) · [test forms](cs144_labs.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Reassembly, 32-bit sequence numbers, the receive window and the retransmission timer

**Opening questions**

1. So that each can be acknowledged and retransmitted unambiguously, like a byte of data: an acknowledgement number one past the SYN or the FIN shows that it arrived.
2. At 1000 ms, 3000 ms and 7000 ms (waits of 1000, 2000 and 4000 ms).

**The steps left to you**

1. List the candidates $2000 + j \cdot 2^{32}$ on either side of the checkpoint.
2. Choose the one nearest to 12,884,901,388.
3. Subtract one for the SYN.

Answer: Absolute sequence number $3 \cdot 2^{32} + 2000 = 12{,}884{,}903{,}888$ (distance 2500); stream index 12,884,903,887.

**Form A**

- **a1.** Offset $(2999999000 - 3000000000) \bmod 2^{32} = 4{,}294{,}966{,}296$. That candidate is 6296 from the checkpoint; the next one up is $2^{32}$ further. Absolute sequence number 4,294,966,296; stream index 4,294,966,295.
- **a2.** After 2: ackno 3, window 12. After 4: ackno 3, window 17. After 5: bytes up to 17 are assembled, so ackno is $(4294967290 + 19) \bmod 2^{32} = 13$ and 13 bytes are buffered, window 7. Event 6: the first unacceptable index is $18 + 7 = 25$, so bytes 22 to 24 are kept and 25 to 29 dropped; ackno 13, window 7.

**Form B**

- **b1.** Offset $(100 - 4294967246) \bmod 2^{32} = 150$. Candidates 150, 4,294,967,446 and 8,589,934,742 lie about $6.0 \cdot 10^9$, $1.71 \cdot 10^9$ and $2.59 \cdot 10^9$ from the checkpoint. Absolute sequence number 4,294,967,446; stream index 4,294,967,445.
- **b2.** After 1: ackno 3, window 11. Event 2: the first unacceptable index is $5 + 11 = 16$, so bytes 12 to 15 are kept and 16 to 19 dropped. After 3: ackno 3, window 13. After 4: bytes up to 15 are assembled, ackno $(4294967293 + 17) \bmod 2^{32} = 14$, 14 bytes buffered, window 2. After 5: the stream is complete at 18 bytes and the FIN counts as one, so ackno 17; 16 bytes buffered, window 0.

**Explanation: one point for each**

- It fills the receiver's advertised window: it may send bytes up to the last acknowledgement number plus the window size, and keeps every unacknowledged segment in order.
- A window of zero is treated as one, so that a probe segment eventually provokes an acknowledgement that reveals a reopened window.
- One timer covers the oldest outstanding segment; when it expires that segment alone is sent again.
- On a timeout with a non-zero window the timeout value doubles and a count of consecutive retransmissions rises; too many means the connection is given up.
- An acknowledgement of new data resets the timeout to its initial value, clears the count, and restarts the timer if anything is still outstanding.
