# Reading Guide: PHP Notes For Professionals (PHP Notes For Professionals)

- **Work:** *PHP Notes for Professionals*: Community Technical Reading List
- **Track / Course:** `SYS-601`
- **Why it is on the list:** Rapid syntax, standard-library & runtime edge-case desk reference
- **Format & Scope:** `PDF` · `481 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. PHP's historical standard library contains notorious type-juggling, encoding, error-handling, and security footguns (`==` vs `===`, `unserialize()`, SQL/XSS injection).

---

## 2. Main ideas

1. **Defensive Standard-Library Mastery:** Enforce strict comparisons (`===`), `declare(strict_types=1)`, PDO prepared statements, UTF-8 `mb_*` string handling, and CSPRNG (`random_bytes`) cryptography.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Cookbook / Quick-Reference Reading List** | Fast lookup for idioms and edge-case behaviors. | Mixes older PHP 5/7 habits with modern PHP 8 practices; lacks cohesive architectural narrative. | Cross-check against PHP 8.x official docs and PHPStan rules. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Strict Types, Type Juggling Traps & Error Handling
- [ ] **02.** Arrays, Iterators, Generators & SPL Data Structures
- [ ] **03.** PDO Prepared Statements, Streams & HTTP/cURL
- [ ] **04.** Security Hygiene: Password Hashing, CSRF, XSS & Serialization Safety

---

## 5. Recall questions

<!-- Q: Why is PHP's loose equality (`==`) a security vulnerability in authentication or token checks? -->
<!-- A: Loose comparison performs implicit type juggling (e.g., magic hashes starting with `0e` treated as scientific-notation zero); always use `hash_equals()` for secrets and `===` for general comparisons. -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
