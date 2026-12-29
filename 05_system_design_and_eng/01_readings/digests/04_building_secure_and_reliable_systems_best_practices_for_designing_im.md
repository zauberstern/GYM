# Reading Guide: Building Secure and Reliable Systems Best Practices for Designing, Implementing, and Maintaining Systems (Heather Adkins, Betsy Beyer, Paul Blankinship etc.)

- **Work:** *Building Secure and Reliable Systems*: Heather Adkins, Betsy Beyer, Paul Blankinship, Piotr Lewandowski, Ana Oprea & Adam Stubblefield
- **Track / Course:** `SYS-601`
- **Why it is on the list:** Google SRE + Security Engineering synthesis for resilient production design
- **Format & Scope:** `PDF` · `557 pages` (raw file locally gitignored; never tracked)
- **What this file is:** A pre-reading outline written before the book was read. It contains no text from the book and is not evidence that the book has been read. My own notes go in section 6.

---

## 1. The problem the book addresses

1. Security and reliability are frequently treated as opposing silos: security teams add brittle gates that hurt availability, while reliability teams bypass controls during outages, creating permanent backdoors.

---

## 2. Main ideas

1. **Design for Least Privilege & Zero Trust:** Authenticate every workload-to-workload RPC (mTLS/SPIFFE), eliminate ambient network trust, and minimize human access to production data via audited break-glass workflows.
2. **Understandability & Invariant Simplicity:** Complex security policies fail open or cause self-inflicted outages; prefer simple, centrally enforced defaults and memory-safe/type-safe abstractions.
3. **Resilience Under Adversarial Attack:** Engineer graceful degradation, multi-party authorization (MPA) for destructive actions, and rehearsed incident response (Crisis Management / ICS) for both outages and breaches.

---

## 3. Trade-offs

| Choice | Works well when | Breaks down when | Alternatives |
| :--- | :--- | :--- | :--- |
| **Zero-Trust Per-RPC Auth (mTLS/BeyondCorp)** | Eliminates lateral movement after perimeter compromise. | Adds PKI/certificate rotation complexity and handshake latency if not pooled. | Service mesh sidecars or kernel-level mTLS with short-lived certs. |
| **Multi-Party Authorization (MPA)** | Prevents single-insider sabotage and fat-finger production wipes. | Slows emergency mitigation during P0 outages if approver on-call isn't staffed. | Pre-approved automated remediation runbooks + 24/7 shadow approver rotation. |

---

## 4. Topics to cover

*Before each topic, write two questions it should answer. Tick it off only after explaining it from memory with the book closed.*

- [ ] **01.** Intersection of Security & Reliability: CIA Triad vs. Availability
- [ ] **02.** Adversarial Threat Modeling & Attack-Tree Analysis
- [ ] **03.** Design for Least Privilege, Zero Trust & Understandability
- [ ] **04.** Resilient Implementation: Safe Libraries, Fuzzing & Memory Safety
- [ ] **05.** Testing, Continuous Verification & Chaos Security Drills
- [ ] **06.** Incident Response, Crisis Recovery & Blameless Postmortems

---

## 5. Recall questions

<!-- Q: Why can an overly complex access-control architecture degrade both security AND reliability simultaneously? -->
<!-- A: Opaque rules cause engineers to misconfigure permissions during incidents, either locking out legitimate recovery services (outage) or granting wildcard `*` permissions to unblock work (security breach). -->

---

## 6. My notes
*Write notes from memory here after reading. Add `<!-- Q: ... --><!-- A: ... -->` cards and run `make sync` to schedule them.*
