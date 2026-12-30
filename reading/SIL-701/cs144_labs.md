# CS144 Introduction to Computer Networking: lab checkpoint handouts: Assignment Sheets

`SIL-701` · Keith Winstein and the Stanford CS144 staff · Checkpoints 0 to 7 as published for the Minnow code base (2023 onward) · [course reading page](README.md) · [test forms](cs144_labs.tests.md) · [answer key](cs144_labs.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Reassembly, 32-bit sequence numbers, the receive window and the retransmission timer

`SIL-701/cs144_labs/u01` · read: Checkpoints 0 to 3 of the lab handouts (byte stream; reassembler; wrapping integers and the TCP receiver; the TCP sender) · 4 hours

The edition's own exercises: The handouts' own test suites are the exercises

**Before reading, attempt these two questions.**

1. Why do SYN and FIN each occupy one sequence number although they carry no data?
2. A sender's initial retransmission timeout is 1000 ms and it doubles after each timeout while the window is non-zero. A segment sent at time 0 is never acknowledged. When are the first three retransmissions sent?

**Worked example.** A connection's initial sequence number is 4,294,967,000. What 32-bit sequence number does absolute sequence number 500 have? The receiver later sees 32-bit sequence number 204 while its checkpoint (the last absolute number it reassembled) is $2^{32} + 100$. Which absolute sequence number is meant, and which stream index?

1. Wrapping adds the initial number modulo $2^{32}$: $(4294967000 + 500) \bmod 2^{32} = 204$.
2. Unwrapping first finds the offset: $(204 - 4294967000) \bmod 2^{32} = 500$.
3. Candidates are $500 + j \cdot 2^{32}$ for $j = 0, 1, 2, \ldots$: 500, 4,294,967,796, 8,589,935,092.
4. The checkpoint is 4,294,967,396. The distances are about $4.29 \cdot 10^9$, 400 and about $4.29 \cdot 10^9$, so the middle candidate is nearest.
5. Absolute number 0 is the SYN, so the stream index is one less.

Answer: Wrapped value 204. Absolute sequence number 4,294,967,796; stream index 4,294,967,795.

**Now you, with some steps given.** The initial sequence number is 4,294,966,296. The receiver sees 32-bit sequence number 1000 with checkpoint $3 \cdot 2^{32} - 500$. Which absolute sequence number and which stream index are meant?

1. The offset is $(1000 - 4294966296) \bmod 2^{32} = 2000$.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how the TCP sender in the lab decides what to send and when to retransmit.

Sit it: `make sit UNIT=SIL-701/cs144_labs/u01`
