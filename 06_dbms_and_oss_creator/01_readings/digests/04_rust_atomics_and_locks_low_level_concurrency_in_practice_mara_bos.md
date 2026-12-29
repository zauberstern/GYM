# Reading Guide: Rust Atomics and Locks - Low-Level Concurrency in Practice (Mara Bos)

- **Work:** *Rust Atomics and Locks: Low-Level Concurrency in Practice*: Mara Bos
- **Track / Course:** `DBS-701 / SIL-701`
- **Why it is on the list:** Hardware memory models, lock-free algorithms & building synchronization primitives from scratch in Rust
- **Format & Scope:** `PDF` · `252 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Writing high-throughput database buffer pools, lock-free queues, or OS kernels in Rust with blind `Ordering::SeqCst` or `Arc<Mutex<T>>` everywhere either destroys multi-core scalability through cache-line bouncing or introduces catastrophic undefined behavior (`unsafe` data races) on weakly ordered ARM64/Apple Silicon hardware.

---

## 2. Main ideas

1. **Hardware-Grounded Memory Ordering:** Master `Relaxed`, `Release`/`Acquire` (happens-before edges), `AcqRel`, and `SeqCst`, plus `compare_exchange` vs. `compare_exchange_weak` (LL/SC spurious failures on ARM).
2. **Build Primitives From Scratch:** Implement Spinlocks, Channels, Arc (with weak counts), Futex-backed Mutexes/Condvars/RwLocks, and cache-line padded (`#[repr(align(64))]`) counters to eliminate false sharing.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Lock-Free Atomics vs. Futex-Backed Mutexes** | Lock-free algorithms guarantee system-wide progress and avoid kernel sleep/wake latency on uncontended hot paths. | Extreme verification complexity (ABA problem, memory reclamation/epoch-based GC) and worse throughput than a clean sharded Mutex under heavy contention due to CAS retry storms. | Default to sharded `Mutex`/`RwLock` (parking_lot); deploy custom atomics only on profiled hot paths verified under Loom/Miri. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Rust Concurrency Safety: `Send`, `Sync`, Interior Mutability & `UnsafeCell`
- [ ] **02.** Atomics Operations: Load/Store, Fetch-Modify & CAS Loops
- [ ] **03.** Memory Ordering Physics: Relaxed, Release-Acquire & SeqCst Happens-Before
- [ ] **04.** Building a Spinlock, One-Shot Channel & Reference-Counted `Arc`
- [ ] **05.** CPU Hardware Realities: Cache Coherence (MESI), False Sharing & ARM vs. x86
- [ ] **06.** OS Primitives: Linux `futex`, macOS `ulock`, Mutex, Condvar & RwLock

---

## 5. Recall questions

<!-- Q: Why can a buggy `Ordering::Relaxed` lock-free algorithm pass 100% of tests on x86-64 Intel/AMD yet silently corrupt data on Apple Silicon (ARM64)? -->
<!-- A: x86-64 implements Total Store Ordering (TSO), which hardware-enforces acquire/release semantics on almost all loads/stores; ARM64 is weakly ordered and freely reorders independent loads/stores unless explicit `Acquire`/`Release` memory barriers are emitted. -->

<!-- Q: What is False Sharing and how do you eliminate it in a multi-threaded Rust database engine? -->
<!-- A: False Sharing occurs when two threads mutate logically independent variables that happen to reside on the same 64-byte CPU cache line, forcing continuous MESI cache-line invalidation traffic between cores. Eliminate it by padding/aligning hot per-thread atomics with `#[repr(align(64))]`. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
