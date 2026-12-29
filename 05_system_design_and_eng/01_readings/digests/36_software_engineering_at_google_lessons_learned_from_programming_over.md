# Reading Guide: Software Engineering at Google Lessons Learned from Programming Over Time (Titus Winters, Tom Manshreck, Hyrum Wright)

- **Work:** *Software Engineering at Google*: Titus Winters, Tom Manshreck & Hyrum Wright
- **Track / Course:** `SYS-601`
- **Why it is on the list:** Programming integrated over time: scaling teams, testing, code review & deprecation
- **Format & Scope:** `PDF` · `602 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Programming is producing code that works today; Software Engineering is keeping code changeable across years, thousands of engineers, and shifting dependencies: where Hyrum's Law turns every observable quirk into an implicit contract.

---

## 2. Main ideas

1. **Time, Scale & Trade-Offs:** Optimize for code readability over writability, enforce fast deterministic testing (Shift Left), standardize style via formatters, automate large-scale refactoring, and manage deprecation explicitly.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Monorepo + Trunk-Based Development** | Atomic cross-repo refactors, single version of truth, unified tooling. | Requires massive custom build/VCS investment (Bazel, Piper, Critique) to scale beyond hundreds of engineers. | Polyrepo with strict semantic versioning and automated dependency bots for smaller orgs. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Software Engineering = Programming Integrated Over Time
- [ ] **02.** Hyrum's Law, API Stability & Beyonce Rule
- [ ] **03.** Engineering Culture: Code Review, Knowledge Sharing & Style Guides
- [ ] **04.** Testing Engineering: Unit/Integration Hermeticity & Flake Elimination
- [ ] **05.** Build Systems, Dependency Management & Large-Scale Changes

---

## 5. Recall questions

<!-- Q: State Hyrum's Law and its implication for API and system design. -->
<!-- A: With a sufficient number of users of an API, it does not matter what you promise in the contract: all observable behaviors of your system will be depended on by somebody, making backward-compatible evolution and deprecation discipline mandatory. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
