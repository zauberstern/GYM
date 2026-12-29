# Reading Guide: SvelteKit Up and Running Leverage the Power of a Next-generation Web Framework to Build High-performance Web Apps with Ease (Dylan Hildenbrand)

- **Work:** *SvelteKit Up and Running*: Dylan Hildenbrand
- **Track / Course:** `SYS-601`
- **Why it is on the list:** Full-stack SSR/edge routing, progressive enhancement & adapter deployment
- **Format & Scope:** `PDF` · `166 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Client-only SPAs suffer slow First Contentful Paint, fragile client-side auth, and broken progressive enhancement when JS fails or loads slowly.

---

## 2. Main ideas

1. **Unified Server/Client Routing:** Co-locate server `load` functions, typed form actions (progressive enhancement), hooks middleware, and zero-config deployment adapters (Node, Cloudflare, Vercel).

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Full-Stack Meta-Framework (SvelteKit)** | Eliminates separate BFF boilerplate with end-to-end type safety. | Couples frontend routing closely to server runtime semantics; edge runtimes restrict native Node APIs. | Decoupled API backend (Rust/Go/Python) + thin SSR frontend for complex multi-client platforms. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** File-Based Routing, Layouts & Server Load Functions
- [ ] **02.** Form Actions, Progressive Enhancement & CSRF Protection
- [ ] **03.** Hooks, Middleware & Session Authentication
- [ ] **04.** SSR, Prerendering & Deployment Adapters

---

## 5. Recall questions

<!-- Q: Why do SvelteKit Form Actions improve resilience over client-only `fetch()` mutations? -->
<!-- A: They work over standard HTML form POSTs even before JavaScript hydrates (progressive enhancement), while seamlessly upgrading to SPA-style optimistic updates once JS is active. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
