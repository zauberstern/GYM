# CS144 Introduction to Computer Networking: lab checkpoint handouts: Test Forms

`SIL-701` · [assignment sheets](cs144_labs.md) · [answer key](cs144_labs.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Reassembly, 32-bit sequence numbers, the receive window and the retransmission timer

`SIL-701/cs144_labs/u01`

**Form A**

- **a1.** The initial sequence number is 3,000,000,000. The receiver sees 32-bit sequence number 2,999,999,000 with checkpoint 4,294,960,000. Give the absolute sequence number and the stream index.
- **a2.** A TCP receiver has initial sequence number 4,294,967,290 and a byte-stream capacity of 20. Events in order: (1) SYN alone; (2) a segment with stream bytes 0 to 7; (3) a segment with stream bytes 12 to 17; (4) the application reads 5 bytes; (5) a segment with stream bytes 8 to 11; (6) a segment with stream bytes 22 to 29. Give the 32-bit acknowledgement number and the window size after events 2, 4, 5 and 6, and say which bytes of the last segment are kept.

**Form B**

- **b1.** The initial sequence number is 4,294,967,246. The receiver sees 32-bit sequence number 100 with checkpoint 6,000,000,000. Give the absolute sequence number and the stream index.
- **b2.** A TCP receiver has initial sequence number 4,294,967,293 and a byte-stream capacity of 16. Events in order: (1) SYN carrying stream bytes 0 to 4; (2) a segment with stream bytes 12 to 19; (3) the application reads 2 bytes; (4) a segment with stream bytes 5 to 11; (5) a segment with stream bytes 16 and 17 and FIN. Give the 32-bit acknowledgement number and the window size after events 1, 3, 4 and 5, and say which bytes of the segment in event 2 are kept.

**Explain (both forms).** Explain how the TCP sender in the lab decides what to send and when to retransmit.
