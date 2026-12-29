# Reading Guide: C++ Concurrency in Action (Anthony Williams)

- **Work:** *C++ Concurrency in Action (2nd Ed.)*: Anthony Williams
- **Track / Course:** `SIL-701 / ALG-601`
- **Why it is on the list:** Quant-Dev & HFT gold standard for C++17/20 threads, memory model & lock-free data structures
- **Format & Scope:** `PDF` · `592 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Ultra-low-latency trading engines, game engines, and C++ databases demand sub-microsecond multi-threaded coordination where a single data race, ABA bug, or cache-coherency stall silently destroys correctness or p99 latency.

---

## 2. Main ideas

1. **C++ Memory Model Mastery:** Master `std::atomic`, memory ordering (`memory_order_relaxed`, `acquire`/`release`, `seq_cst`), RAII locking (`std::scoped_lock` deadlock avoidance), lock-free stacks/queues, hazard pointers / RCU reclamation, and thread-pool work stealing.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **C++ Lock-Free Queues vs. SPSC Ring Buffers** | General MPMC lock-free queues handle arbitrary producer/consumer topologies. | Severe ABA hazard, complex safe memory reclamation, and CAS contention overhead. | In HFT / Quant Dev, architect pipelines around cache-aligned **SPSC (Single-Producer Single-Consumer) Ring Buffers** whenever possible, zero locks, zero CAS, pure Acquire/Release. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Thread Lifecycle, RAII Guards & Exception-Safe Concurrency
- [ ] **02.** Deadlock Avoidance (`std::scoped_lock`), Condition Variables & Futures
- [ ] **03.** The C++ Memory Model, Happens-Before & Atomic Memory Orders
- [ ] **04.** Designing Lock-Based vs. Lock-Free Concurrent Data Structures
- [ ] **05.** Safe Memory Reclamation (Hazard Pointers / Epoch / Split Ref Counts)
- [ ] **06.** Work-Stealing Thread Pools, Parallel Algorithms & Concurrency Testing (TSan)

---

## 5. Recall questions

<!-- Q: What is the ABA problem in lock-free CAS data structures, and how is it prevented? -->
<!-- A: Thread 1 reads pointer `A` and gets preempted; Thread 2 pops `A`, frees it, allocates a new node at the *same* memory address `A`, and pushes it back. Thread 1's CAS sees `A` and succeeds erroneously, corrupting the structure. Prevent via tagged/versioned pointers (double-width CAS) or Hazard Pointers / Epoch-based reclamation. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
