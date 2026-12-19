# Transformative Digest: Rust Atomics and Locks - Low-Level Concurrency in Practice (Mara Bos)

- **Canonical Work:** *Rust Atomics and Locks: Low-Level Concurrency in Practice*: Mara Bos
- **Track / Course:** `DBS-701 / SIL-701`
- **Curricular Role:** Hardware memory models, lock-free algorithms & building synchronization primitives from scratch in Rust
- **Format & Scope:** `PDF` · `252 pages` (raw file locally gitignored; never tracked)
- **Public Distribution Notice:** 100% original transformative synthesis & trade-off analysis: zero verbatim excerpts, exercises, or publisher copy.

---

## I. Problem Space (What Breaks Without This)

1. Writing high-throughput database buffer pools, lock-free queues, or OS kernels in Rust with blind `Ordering::SeqCst` or `Arc<Mutex<T>>` everywhere either destroys multi-core scalability through cache-line bouncing or introduces catastrophic undefined behavior (`unsafe` data races) on weakly ordered ARM64/Apple Silicon hardware.

---

## II. Solution Space (Core Mental Models, Mechanisms & Invariants)

1. **Hardware-Grounded Memory Ordering:** Master `Relaxed`, `Release`/`Acquire` (happens-before edges), `AcqRel`, and `SeqCst`, plus `compare_exchange` vs. `compare_exchange_weak` (LL/SC spurious failures on ARM).
2. **Build Primitives From Scratch:** Implement Spinlocks, Channels, Arc (with weak counts), Futex-backed Mutexes/Condvars/RwLocks, and cache-line padded (`#[repr(align(64))]`) counters to eliminate false sharing.

---

## III. End-to-End Trade-Off Matrix (Pros, Cons, Failure Modes & Alternatives)

| Dimension / Mechanism | Pros (Where It Shines) | Cons & Blind Spots (Where It Fails) | Alternatives / Complements |
| :--- | :--- | :--- | :--- |
| **Lock-Free Atomics vs. Futex-Backed Mutexes** | Lock-free algorithms guarantee system-wide progress and avoid kernel sleep/wake latency on uncontended hot paths. | Extreme verification complexity (ABA problem, memory reclamation/epoch-based GC) and worse throughput than a clean sharded Mutex under heavy contention due to CAS retry storms. | Default to sharded `Mutex`/`RwLock` (parking_lot); deploy custom atomics only on profiled hot paths verified under Loom/Miri. |

---

## IV. Non-Verbatim Thematic Mastery Map

*(Pretest-First: Before starting each unit, write 2 falsifiable questions it must answer. Check off only after closed-book Feynman recall.)*

- [ ] **Unit 01 , ** Rust Concurrency Safety: `Send`, `Sync`, Interior Mutability & `UnsafeCell`
- [ ] **Unit 02 , ** Atomics Operations: Load/Store, Fetch-Modify & CAS Loops
- [ ] **Unit 03 , ** Memory Ordering Physics: Relaxed, Release-Acquire & SeqCst Happens-Before
- [ ] **Unit 04 , ** Building a Spinlock, One-Shot Channel & Reference-Counted `Arc`
- [ ] **Unit 05 , ** CPU Hardware Realities: Cache Coherence (MESI), False Sharing & ARM vs. x86
- [ ] **Unit 06 , ** OS Primitives: Linux `futex`, macOS `ulock`, Mutex, Condvar & RwLock

---

## V. Adversarial Oral Defense & FSRS Active-Recall Cards

<!-- Q: Why can a buggy `Ordering::Relaxed` lock-free algorithm pass 100% of tests on x86-64 Intel/AMD yet silently corrupt data on Apple Silicon (ARM64)? -->
<!-- A: x86-64 implements Total Store Ordering (TSO), which hardware-enforces acquire/release semantics on almost all loads/stores; ARM64 is weakly ordered and freely reorders independent loads/stores unless explicit `Acquire`/`Release` memory barriers are emitted. -->

<!-- Q: What is False Sharing and how do you eliminate it in a multi-threaded Rust database engine? -->
<!-- A: False Sharing occurs when two threads mutate logically independent variables that happen to reside on the same 64-byte CPU cache line, forcing continuous MESI cache-line invalidation traffic between cores. Eliminate it by padding/aligning hot per-thread atomics with `#[repr(align(64))]`. -->

---

## VI. Personal Feynman Synthesis & Field Notes
*(Add your own closed-book invariants, production benchmarks, or extra `<!-- Q: ... --><!-- A: ... -->` cards below, then run `make sync`.)*
