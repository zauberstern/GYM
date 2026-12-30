# WiscKey: Separating Keys from Values in SSD-Conscious Storage: Test Forms

`DBS-701` · [assignment sheets](wisckey.md) · [answer key](wisckey.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Key-value separation, the value log and its garbage collection

`DBS-701/wisckey/u01`

**Form A**

- **a1.** Model: the LSM-tree stores only the key and a pointer into the value log; the value log stores key and value once. Effective write amplification is the bytes written to the device per byte of key and value the user wrote. Keys are 32 bytes, pointers 12 bytes, values 2,048 bytes, and the LSM-tree has write amplification 15. Compute the effective write amplification without garbage collection, and the sizes of the LSM-tree and of the live data in the value log for $2 \cdot 10^9$ pairs.
- **a2.** The value log's garbage collector reads a chunk from the tail, appends the live pairs to the head and frees the chunk. In steady state 60% of each collected chunk is live. How many bytes does the log write per user byte? With the sizes of the previous problem (32-byte keys, 12-byte pointers, 2,048-byte values, tree write amplification 15), what is the effective write amplification including garbage collection?

**Form B**

- **b1.** Model: the LSM-tree stores only the key and a pointer into the value log; the value log stores key and value once. Effective write amplification is the bytes written to the device per byte of key and value the user wrote. Keys are 16 bytes, pointers 12 bytes and the LSM-tree has write amplification 10. Compute the effective write amplification without garbage collection for 512-byte values and for 64-byte values, and say what the comparison shows.
- **b2.** The value log's garbage collector reads a chunk from the tail, appends the live pairs to the head and frees the chunk. In steady state 75% of each collected chunk is live. How many bytes does the log write per user byte? With 16-byte keys, 12-byte pointers, 512-byte values and tree write amplification 10, what is the effective write amplification including garbage collection?

**Explain (both forms).** Explain the design of WiscKey and the three problems that separating keys from values creates.
