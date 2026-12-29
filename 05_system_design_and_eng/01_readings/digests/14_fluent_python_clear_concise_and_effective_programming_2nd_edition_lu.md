# Reading Guide: Fluent Python Clear, Concise, and Effective Programming, 2nd Edition (Luciano Ramalho)

- **Work:** *Fluent Python (2nd Ed.)*: Luciano Ramalho
- **Track / Course:** `SYS-601`
- **Why it is on the list:** Idiomatic Python data model, protocols, metaprogramming & concurrency internals
- **Format & Scope:** `PDF` · `1011 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Writing Java/C++-style Python ignores the Python Data Model, leading to verbose classes, memory-bloated objects, subtle mutable-default bugs, and GIL-bound concurrency bottlenecks.

---

## 2. Main ideas

1. **Python Data Model & Protocols:** Leverage dunder methods, structural subtyping (`typing.Protocol`), generators/iterators for lazy streaming, descriptors, and `__slots__` for memory efficiency.
2. **Concurrency Model Selection:** Match workload to `asyncio` (high-concurrency I/O), `ThreadPoolExecutor` (blocking C/I/O), or `ProcessPoolExecutor` / C/Rust extensions (CPU-bound bypass of the GIL).

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Dynamic Metaprogramming & Descriptors** | Enables ultra-clean libraries/ORMs (Pydantic, SQLAlchemy). | Hurts static analysis, IDE navigation, and onboarding readability when overused in app code. | Prefer `@dataclass(slots=True, frozen=True)` and explicit composition in application layers. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** The Python Data Model, Sequences, Dicts & Hashing Internals
- [ ] **02.** Functions as First-Class Objects, Closures & Decorators
- [ ] **03.** Object References, Mutability, `__slots__` & Memory Layout
- [ ] **04.** Interfaces, Protocols, ABCs & Type-Hint Precision
- [ ] **05.** Iterators, Generators & Lazy Data Pipelines
- [ ] **06.** Concurrency: `asyncio`, Threads, Multiprocessing & GIL Mechanics

---

## 5. Recall questions

<!-- Q: When does Python `asyncio` underperform or stall compared to threads or processes? -->
<!-- A: Any blocking CPU-bound computation or synchronous I/O call inside an `async def` coroutine blocks the entire single-threaded event loop, stalling all concurrent tasks; CPU work must be offloaded to processes or native extensions. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
