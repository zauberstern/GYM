# Credibility Design for the Study Record

> **Owner decision, 2026-12-29.** Mechanism M5 (live examination by outside people) was rejected: the program must be runnable by one person with AI tools. It is replaced by the solo recorded defence in `00_VERIFICATION.md`. The telc certificate goal for `GER-402` was dropped, so the open telc questions in section 9 no longer matter. The rest of this file is kept as written.

> **Added 2026-12-29, after the owner asked about keystroke logging.** System-wide keystroke logging stays rejected (section 4). A narrower mechanism was adopted and built: M11, a replayable edit history of the watched files only. An independent review of the first implementation also tightened four rules; they are listed at the end of M11.

Status: research and proposal, written 2026-12-29. Nothing in this file is implemented yet. It starts from the design already in `00_VERIFICATION.md`, `00_REQUIREMENTS.md`, `program.json`, `ledger/`, `scripts/` and `.github/workflows/verify-gym.yml`.

Facts marked **live-tested** were run on 2026-12-29 against the real service with throwaway data. Facts marked **unverified** could not be confirmed from a primary source and need a check before anyone relies on them.

## 1. Summary

**The goal as stated, a record nobody could accuse of being faked, is not achievable.** No system run by the person being assessed can prove that a study session happened, that attention was paid during it, or that unsupervised work was done without a model or a helper. Universities cannot prove this either. What a solo program can do is make three narrower claims that hold up against a hostile reader:

1. **Results are decided by someone else and bound to a passport.** Proctored, in-person exams with an identity check, verified on the issuer's own domain.
2. **The record is complete and was fixed in time by parties the owner does not control.** Targets, bookings, every attempt and every failure are published before outcomes are known, and timestamped by outside services so nothing can be backdated, quietly removed or reordered later.
3. **The skill can be demonstrated live on demand.** A stranger picks the question, the owner answers in real time, and the stranger publishes the verdict from their own account.

Everything else (hours, traces, notes, recordings, repositories) is context. It should be published, and it should be labelled as carrying no weight on its own.

**The strongest claim this program can honestly make after the changes below:**

> Each result on this page was decided by a named outside party and can be checked on that party's own website. The list of attempts is complete: every target and exam booking was published and timestamped by independent services before the outcome was known, and failures are listed next to passes. The log of study sessions could not have been written after the fact, but it only shows that a timer ran, not that learning took place. Work done without supervision may have had AI help; where that matters, a live examination by an outside person is linked.

**What changes, in order of credibility gained per hour of effort:**

| Rank | Mechanism | One-off effort | Ongoing effort |
| :-: | :--- | :--- | :--- |
| 1 | Split tier A by identity binding, sit exams in person, restate what each tier shows against the AI objection | 1 h | none |
| 2 | Precommitment register: targets, handles and exam bookings published before outcomes; all attempts listed | 2 h | 2 min per booking |
| 3 | Outside timestamps on every ledger line: RFC 3161 tokens from two authorities, randomness beacon at session start | 4 h | none (automatic) |
| 4 | Results fetched from the issuer by the audit, not typed by the owner | 3 h | none |
| 5 | Live examination by outsiders with questions the owner cannot predict | 3 h setup | 2 h per viva |
| 6 | Third-party archives: Software Heritage, Wayback Machine, artifact attestations, public no-force-push rule | 2 h | none |
| 7 | One command a sceptic can run in five minutes | 3 h | none |
| 8 | Upgrade the weak tier B courses to proctored assessments or beacon-seeded recordings | 2 h | per course |
| 9 | OpenTimestamps as a second, Bitcoin-backed anchor | 1 h | none |
| 10 | Signed commits | 15 min | none |

Two findings from the research change the current design and should be acted on first:

- **The current answer to backdating has an expiry date.** `00_VERIFICATION.md` relies on GitHub push times and nightly CI runs. Since 2026-10-01 GitHub deletes workflow runs, checks and statuses on the same schedule as logs, at most 90 days for a public repository. The Events API only goes back 30 days. A year from now none of the nightly runs that are supposed to bound the log will exist. Mechanisms 3 and 6 replace them with records that do not expire.
- **An online Codeforces rating of 1400 no longer shows unaided skill.** Published model results sit far above it (a claimed rating of 2727 in December 2024; 12 of 12 problems at the ICPC World Finals 2025), and Codeforces says its 2024 rule against AI in rated rounds rests on trust. `ALG-601` is listed as tier A. It is account-bound, not person-bound, and needs a live component to stay credible (mechanisms 1 and 5).

## 2. Threat model

The only adversary that matters is the owner, who holds every key, controls the repository and chooses what to publish. "Current defence" is what the repository does today.

| # | Attack | Current defence | Residual gap | Proposed defence | Cost |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | Fabricate sessions that never happened | Self-reported hours earn no units | A trace or timer can be left running, or driven by a script, with nobody studying | None possible. State it. Sessions stay tier C and are never presented as evidence | 0 |
| 2 | Backdate: write weeks of log lines in one sitting with old timestamps | Hash chain; push time; nightly CI | Line timestamps are typed by the owner's clock. CI runs and push events expire after 90 and 30 days | RFC 3161 token for each chain head at write time (M3); audit fails if a line's claimed time is more than 10 minutes before its token | 4 h once |
| 3 | Forward-date: prepare lines in advance and release them on schedule | None | A script could pre-compute a month of plausible lines | drand beacon value embedded at session start (M3). A line cannot exist before its beacon round was published | included in M3 |
| 4 | Inflate hours of a real session | Evidence labels `traced`, `timed`, `self_reported` | `timed` only proves a process ran | With beacon at start and token at end the duration is real elapsed time. It still does not show attention. State it | 0 |
| 5 | AI-written code, essays, proofs, design documents | Honor code line 3: label AI help | Unenforceable. Detectors do not work. Paste detection is beaten by retyping | Stop treating unsupervised artifacts as evidence of unaided skill. Add a live examination on a sampled artifact (M5). Record `ai_use` per artifact | 2 h per viva |
| 6 | Copied code from other people | None | Same as 5 | Same as 5. For course lab suites, say that public solutions exist | 0 |
| 7 | Someone else sits the exam | Tier A relies on the exam board | Proxy sitters exist, including for German language exams. Online proctoring is weaker than a test centre | Choose in-person sittings with passport check; record the mode of sitting (M1). Offer live follow-up (M5) | 0 to travel cost |
| 8 | Someone else, or a model, plays rated contests on the account | None | Total. The platform cannot tell | Mark as account-bound (M1); require a live component for `ALG-601` (M5, M8) | 2 h |
| 9 | Cherry-pick: several accounts, show the best | None | A second Codeforces handle is free | Handle and all outside accounts registered in the precommitment register before the first contest (M2); audit pulls the full history, bad contests included (M4) | 2 h once |
| 10 | Hide failed exam attempts | Honor code line 4 | Nobody can see a sitting that was never mentioned | Booking registered and timestamped before the exam date; a booking with no outcome 30 days after its date fails the audit (M2) | 2 min per booking |
| 11 | Lower a pass bar after seeing a result | Rule 3: changes go in the review log | The review log is a Markdown file | `program.json` is part of the timestamped manifest (M3); bar changes are register entries (M2) | included |
| 12 | Edit or delete an old log line | Hash chain | The owner can rebuild the whole chain from line 0 and force-push | Outside tokens pin every past head (M3); Software Heritage keeps old history; public rule blocks force pushes and the activity API shows them (M6) | 2 h once |
| 13 | Rewrite git history | None | Force push to `main` is allowed today (the ruleset list is empty, live-tested) | M6 | 10 min |
| 14 | Type a result into `external_proofs.json` with a dead or misleading link | Audit checks the link is https | The audit never opens the link | Audit fetches the issuer's API and checks the bar itself (M4) | 3 h once |
| 15 | Proof links rot: badge expires, repository deleted | None | AWS badges go inactive after 3 years | Wayback snapshot of each proof page at the time it is added (M6) | included |
| 16 | Selective disclosure of artifacts: publish the good lab, hide the bad | None | Inherent to portfolios | Deliverables listed in the register before work starts (M2). The viva samples from the list by beacon (M5) | included |
| 17 | Fake a recording: edit, splice, rehearse, off-camera help | "Unedited single take" by assertion | A screen recording carries no proof of anything. Rehearsal defeats a fixed programme | Beacon-seeded task announced at the start of the take, hands and face in frame (M8); better, a graded exam in person | 30 min per recording |
| 18 | Fake reviewers: sock-puppet accounts write the mock-interview feedback | None | `SYS-601` accepts "written feedback" with no rule on who writes it | Examiner posts from an account with public history older than the program and no tie to the owner; rule in M5 | 0 |
| 19 | Trivial pull requests to satisfy `DBS-701` | Bar says "merged" | A typo fix is a merged PR | Bar requires a code change with tests and a maintainer review thread; audit reads changed files and review count (M4) | included |
| 20 | Fake card reviews and mock scores | Labelled self-reported | Total | None possible. Keep at tier C | 0 |

## 3. Mechanisms to adopt, ranked

Each entry gives what it proves, the exact implementation, and what a sceptic can still say.

### M1. Split tier A by identity binding and restate every tier against the AI objection

**Proves.** Nothing new by itself. It stops the record from claiming more than it shows, which is the cheapest credibility there is. Personnel research finds that observed demonstrations of skill predict job performance far better than credentials or time served (Sackett et al. 2022: structured interviews .42, job knowledge tests .40, work samples .33, years of experience .07), and recruiters reading GitHub profiles give weight to contributions accepted by other people's projects, not to volume (Marlow and Dabbish 2013). A reader who sees an account-bound rating presented as if it were a proctored exam discounts the whole page.

**Implementation.**

1. In `program.json`, replace `evidence_tiers` with four tiers and add two fields to every course.

```json
"evidence_tiers": {
  "A1": "Proctored in person with a government ID check. Decided by an outside body. Bound to a person.",
  "A2": "Decided by an outside party, bound to an account: a contest rating, a merged pull request, a peer review. Does not show who did the work.",
  "B": "Public artifact anyone can run, watch or read. Shows the artifact exists and works. Does not show who made it or with what help.",
  "C": "Self-reported log. Workload only."
}
```

Per course: `"binding": "person" | "account" | "none"` and `"sitting": "test_centre" | "online_proctored" | "unproctored" | "not_applicable"`.

2. New tier per course:

| Course | Today | Proposed | Reason |
| :--- | :-: | :-: | :--- |
| `CLD-502` | A | A1 if sat at a Pearson VUE test centre; A2 if sat on OnVUE | Test centre checks an unexpired government photo ID in person. Online proctoring has been bypassed in controlled tests (Bergmans et al. 2021: none of 6 deliberate cheaters flagged) |
| `GER-402` | A | A1 | In person with oral part. Verification goes through telc's portal; whether the B2+ Beruf certificate carries the QR code is unverified and must be checked with telc before the exam |
| `FIN-502` | A | A1 | Passport is the only accepted ID. Badge hosted at `credentials.cfainstitute.org` |
| `ALG-601` | A | A2 | Unproctored online rating |
| `DBS-701` | A | A2 | Maintainers judged the patch, not the author's independence |
| `RES-901` | A | A2 | Reviewers judge the paper |
| all tier B | B | B | Unchanged, with the wording above |

3. In `00_REQUIREMENTS.md`, add the rule: "Book the test centre, not the online sitting, wherever the body offers both." `scripts/gym_audit.py` `check_results` rejects `status: passed` on an A1 course unless the result's `sitting` is `test_centre`.

4. In `00_VERIFICATION.md`, add one column to the record table: "Does it survive the AI objection?" with the answers from section 6 of this file.

**A sceptic can still say.** "A1 exams can be passed by a proxy with forged papers." True, and prosecuted cases exist. It costs thousands of euros per sitting and is a crime, which is the practical meaning of hard to fake. M5 gives a second, independent check.

### M2. Precommitment register

**Proves.** That targets, accounts, deliverables and exam bookings were fixed before outcomes were known, so the list of attempts is complete and the best result was not picked from several. This is the same logic as trial registration: when US heart trials had to register outcomes in advance, the share reporting a positive result fell from 57% to 8% (Kaplan and Irvin 2015), and registered reports in psychology show 44% positive results against 96% in ordinary papers (Scheel et al. 2021). Preregistration works on selective reporting. It does nothing for authorship.

**Implementation.**

1. New file `ledger/commitments.jsonl`, append-only, hash-chained with the same `prev_hash` and `block_hash` scheme as `chain.jsonl` (reuse `canonical_hash` from `scripts/gym_tracker.py`). One line per commitment:

```json
{"index": 3, "timestamp_utc": "2027-01-04T09:12:00Z", "prev_hash": "...", "kind": "booking",
 "course": "CLD-502", "what": "AWS SAA-C03, Pearson VUE test centre", "due": "2027-03-14",
 "attempt": 1, "outcome": null, "block_hash": "..."}
```

`kind` is one of:

- `account`: an outside identity that will be used, for example `{"platform": "codeforces", "handle": "..."}`, `{"platform": "github", "login": "..."}`. Registered once, before first use.
- `target`: a pass bar or a change to one, with the old and new value and the reason.
- `deliverable`: a named artifact that will be produced (lab, problem set, recording), registered before work starts.
- `booking`: an exam or contest that has been paid for or entered, with its date.
- `outcome`: refers to a booking by `index` and records `passed`, `failed`, `withdrawn` or `no_show`, with the score if the body gives one.

2. New script `scripts/gym_commit.py` (stdlib) with subcommands `account`, `target`, `deliverable`, `booking`, `outcome`. Each appends a line and calls the stamp step from M3. Add `make commit-booking COURSE=... WHAT=... DUE=...` and `make commit-outcome INDEX=... RESULT=...` to the `Makefile`.

3. `ledger/external_proofs.json` gains an `attempts` array per course. Each attempt carries `commitment_index`, `date`, `result`, `proof_urls`.

4. `scripts/gym_audit.py` gains `check_commitments` and fails when:
   - a course is `passed` and has no `booking` whose outside timestamp (M3) is earlier than the exam date;
   - a `booking` is more than 30 days past `due` with no `outcome`;
   - an outside account appears in a proof URL but was never registered as an `account`;
   - `program.json` pass bars differ from the latest `target` lines.

5. The dashboard shows attempts as "passed 1 of 3 sittings", never only the pass.

**A sceptic can still say.** "You could sit an exam under a booking you never registered, and only register the retake." Yes. Exam bodies do not publish candidate attempt histories, so an unregistered failure is invisible. What the register proves is narrower: every result claimed here was announced in advance. Say exactly that.

### M3. Outside timestamps on every ledger line

**Proves.** For each line of `chain.jsonl` and `commitments.jsonl`: it did not exist before time T1 (it contains a public random value that nobody knew before T1) and it did exist by time T2 (an outside timestamp authority signed its hash at T2). For a session, T1 is the start and T2 is the end, so the stated duration is real elapsed time. Rebuilding the chain later is impossible without tokens the owner cannot produce.

**It does not prove** that anyone was studying between T1 and T2.

**Building blocks, all live-tested with the Python standard library on 2026-12-29:**

- An RFC 3161 request for a SHA-256 digest is 59 fixed bytes. No ASN.1 library is needed:

```python
req = bytes.fromhex("30390201013031300d060960864801650304020105000420") + digest + bytes.fromhex("0101ff")
```

POST it with `Content-Type: application/timestamp-query` using `urllib.request`. These three authorities returned valid tokens for that exact request, with no account or key: `https://freetsa.org/tsr`, `http://timestamp.digicert.com`, `https://timestamp.sigstore.dev/api/v1/timestamp`. Only the hash leaves the machine.

- Each token verified with stock OpenSSL:

```bash
openssl ts -verify -digest <hex> -in token.tsr -CAfile cacert.pem -untrusted tsa.crt   # FreeTSA
openssl ts -verify -digest <hex> -in token.tsr -CAfile /etc/ssl/cert.pem               # DigiCert
openssl ts -verify -digest <hex> -in token.tsr -CAfile sigstore_chain.pem              # Sigstore
openssl ts -reply -in token.tsr -text                                                  # prints "Time stamp: ..."
```

Certificates: `https://freetsa.org/files/cacert.pem`, `https://freetsa.org/files/tsa.crt`, `https://timestamp.sigstore.dev/api/v1/timestamp/certchain`.

- The drand quicknet beacon publishes a new random value every 3 seconds, produced by threshold signature across the League of Entropy. `GET https://api.drand.sh/52db9ba70e0cc0f6eaf7803dd07447a1f5477735fd3f661792ba94600c84e971/public/latest` returns `{"round", "randomness", "signature"}`. The same path works on `drand.cloudflare.com`. Round `r` was published at `1692803367 + (r - 1) * 3` seconds Unix time, and `randomness == sha256(signature)`. Both relations held on live data.

**Implementation.**

1. New script `scripts/gym_anchor.py` (stdlib; shells out to `openssl` for verification only).

   - `beacon()` returns `{"net": "quicknet", "round": r, "randomness": "<hex>"}`, trying `api.drand.sh` then `drand.cloudflare.com`. On failure returns `None`.
   - `stamp(digest_hex, stem)` posts the request to FreeTSA and DigiCert (Sigstore as fallback if either fails) and writes `ledger/anchors/<stem>.freetsa.tsr` and `ledger/anchors/<stem>.digicert.tsr`.
   - `verify()` walks both chains. For every line with tokens it runs `openssl ts -verify -digest <block_hash>`, parses the token time from `openssl ts -reply -text`, and checks the rules in step 4.
   - Pinned certificates live in `ledger/anchors/tsa/`.

2. Changes to `scripts/gym_tracker.py`:

   - `append_block` accepts `beacon_start` and stores it as the field `beacon`. It is inside the hashed body.
   - After the line is written, `append_block` calls `gym_anchor.stamp(entry["block_hash"], f"chain_{entry['index']:06d}")`. The tokens sign the line's own hash, which already commits to every earlier line.
   - `cmd_live` fetches the beacon before the timer starts.
   - `cmd_log` (typed-in sessions) fetches the beacon at the moment of logging. Its evidence label stays `self_reported`.
   - If the network is down, the line is written with `"beacon": null` and no tokens, and its evidence label is forced to `self_reported`. The next successful stamp covers it through the chain, and the gap in time is visible.

3. Changes to `scripts/gym_watch.py`:

   - Tick 0 stores the beacon.
   - Every 20th tick (10 minutes at the default interval) the tracer fetches a fresh beacon into that tick and stamps the running Merkle root as `ledger/anchors/trace_<session_id>_<tick>.freetsa.tsr`. A trace therefore has to be produced in real time, segment by segment.

4. Rules added to `scripts/verify_chain.py`, each a hard failure:

   - `beacon.round` maps to a time no later than `timestamp_utc` and, for `timed` and `traced` sessions, within 60 seconds of `timestamp_utc - duration_min`.
   - At least one token verifies for the line, and its time is within 10 minutes after `timestamp_utc`. A line without a token is accepted only if the next line has one, and it is reported as "unanchored for N hours".
   - Token times never decrease along the chain.
   - `--online` additionally re-fetches each beacon round from two relays and compares `randomness`.

5. Add one case each to `scripts/test_gym.py`: a line whose claimed time is before its beacon; a line whose token is for a different hash; a rebuilt chain with the old tokens.

6. **Before turning this on, finalise the genesis line.** `ledger/chain.jsonl` line 0 still carries fields from the earlier design (`xp`, `zone`, `keystrokes`, an old program name) and no `kind`. Once the first token exists the line is frozen for good. Recreate the chain with `gym_tracker.py init` first.

**Cost.** About 4 hours to write and test. Then zero: it runs inside the existing `make log`, `make live` and tracer commands. Each line adds roughly 10 KB of tokens to the repository.

**Failure modes.** A timestamp authority can go offline (two are used), have its key compromised (RFC 3161 says tokens from a compromised key lose their value, which is the reason for two independent authorities and for M9), or let its certificate expire (FreeTSA 2040, DigiCert 2037, Sigstore 2035; re-stamp the anchor directory before then). FreeTSA is a volunteer service with a private root; DigiCert is a commercial authority in the public trust stores. The standard library cannot check drand's BLS signature, so a stdlib verifier trusts that two independent relays agree; a sceptic who wants more can verify rounds with the official drand client.

**A sceptic can still say.** "You started a timer and went to lunch", or "a script typed for two hours". Correct. The claim is only that the log was written when it says it was.

### M4. Results fetched from the issuer by the audit

**Proves.** That the pass bar is met according to the issuer's own server at the time of the check, without relying on anything the owner typed except an identifier.

**Implementation.** New script `scripts/gym_proofs.py` (stdlib, `urllib.request`), run by `make verify-external` and by the nightly workflow. Each proof in `ledger/external_proofs.json` becomes a typed object instead of a bare URL:

```json
{"type": "codeforces_rating", "handle": "..."}
{"type": "github_pr", "repo": "apache/datafusion", "number": 12345}
{"type": "issuer_page", "issuer": "credly.com", "url": "https://www.credly.com/badges/<id>", "holder_name_sha256": "...", "check": "manual"}
{"type": "issuer_code", "issuer": "aws.amazon.com/verification", "code": "<16 characters>", "check": "manual"}
```

Checks per type:

- `codeforces_rating`: `GET https://codeforces.com/api/user.rating?handle=H` (no key needed, live-tested). Count entries, read the last `newRating`, compare with the bar in `program.json`. Print the whole history including the worst contest. Confirm the handle matches the registered `account` in M2.
- `github_pr`: `GET https://api.github.com/repos/{owner}/{repo}/pulls/{n}` (60 unauthenticated requests per hour). Require `user.login` equal to the registered account and `merged == true`. Some projects land patches outside the merge button, so when `merged` is false accept a `merge_commit_sha` or a named commit that is reachable from the default branch (`GET /repos/{owner}/{repo}/compare/{sha}...{default_branch}` with status `ahead` or `identical`). Also fetch `/pulls/{n}/reviews` and `/pulls/{n}/files` and fail if there are no reviews from other accounts or if every changed file is documentation.
- `issuer_page` and `issuer_code`: the script checks only that the URL's host equals the declared issuer and responds. The pass itself is marked "manual check" and the output prints the exact steps for a human. For verification that starts from a QR code (telc) the instructions say to type the issuer's domain by hand, because forged certificates with QR codes pointing at cloned sites have been reported. Goethe's checker needs the holder's date of birth, so it is offered on request, not published.

The Credly public URL pattern and any machine-readable badge endpoint are unverified; start with `check: manual` and automate only after reading Credly's Open Badges endpoint documentation.

`scripts/gym_audit.py` calls `gym_proofs.check_all()` when run with `--online` and fails if an automated proof no longer meets its bar. Offline runs print "outside results not re-checked".

**Cost.** 3 hours once.

**A sceptic can still say.** "The account is yours, the skill may not be." That is the A2 limit and M5 is the answer.

### M5. Live examination by outsiders

**Proves.** That on a stated day the owner, visibly and audibly, solved or explained something chosen by another person without notice of the content. This is the only mechanism that addresses the AI objection for unsupervised work. Assessment researchers and regulators have reached the same position: unsupervised tasks cannot be secured against generative AI, so assurance has to come from supervised, interactive assessment (Liu and Bridgeman 2023; TEQSA 2023; Dawson et al. 2024). Students themselves rate vivas as the task they are least able to outsource (Bretag et al. 2019). No controlled study measures how often a viva catches cheating; the support is from theory and practice, and this file should not claim otherwise.

**Implementation.**

1. New file `ledger/vivas.jsonl`, hash-chained and stamped like the others. One line per examination:

```json
{"index": 0, "timestamp_utc": "...", "course": "DBS-701", "examiner": {"github": "...", "account_created": "2016-05-02"},
 "announced_round": 36100000, "pool_sha256": "...", "selected": ["lab-2-wal", "pr-12345"],
 "question_commitment_sha256": "...", "recording_url": "https://...", "recording_sha256": "...",
 "verdict_url": "https://github.com/zauberstern/GYM/issues/17#issuecomment-...", "verdict": "pass"}
```

2. Protocol, written into `00_VERIFICATION.md`:

   - **Examiner rule.** The examiner has a public account (GitHub, or a professional profile) older than this program, with history unrelated to the owner, and states any relationship to the owner in the verdict. Friends and colleagues are allowed and must be labelled as such. An anonymous or new account does not count.
   - **Announce.** At least 24 hours ahead, the owner opens a GitHub issue titled "Viva: COURSE" that names the examiner, a future drand round number, and the SHA-256 of the pool file (the list of that course's registered deliverables from M2, one per line).
   - **Examiner commits.** Before the session the examiner posts, from their own account on that issue, the SHA-256 of a text file holding their questions and a random salt. The owner cannot see the questions; the examiner cannot change them afterwards.
   - **Select.** At the start of the call both sides fetch the announced round. The artifact to defend is `pool[int(randomness, 16) % len(pool)]`. For a problem-solving course the examiner brings an unseen problem instead and the beacon picks which of their problems is used.
   - **Examine.** 45 to 60 minutes on a video call. Camera on the owner's face and hands, screen shared, no second screen, editor with completion and assistants off. The examiner may ask the owner to change the code live or to explain a line picked on the spot.
   - **Publish.** The examiner reveals the question file on the issue (anyone can hash it), and posts a verdict of pass or fail with two or three sentences, from their own account. The owner uploads the unedited recording, records its SHA-256 in `vivas.jsonl` and stamps it.

3. `scripts/gym_viva.py` (stdlib): `announce` prints the issue text with round number and pool hash; `select --round N` fetches the round and prints the selection; `record` appends the line. `scripts/gym_proofs.py` gains type `viva`, which fetches the issue comment through the GitHub API and checks that its author is the named examiner and that the account creation date is earlier than the program start.

4. Changes to pass bars in `program.json` (recorded as `target` lines in M2):

   - `ALG-601`: keep the rating and add "two live sessions of 60 minutes on unseen problems chosen by an outside examiner, both published, pass or fail". A proctored alternative is the CodeSignal General Coding Assessment, whose proctored results are reviewed by the vendor and shared by link.
   - `SYS-601`: the three mock interviews follow this protocol. Feedback pasted in by the owner no longer counts.
   - `DBS-701`, `SIL-701`, `THY-801`, `QNT-801`: one viva each on a beacon-selected deliverable.

5. **Open challenge.** An issue template `.github/ISSUE_TEMPLATE/challenge.md`: anyone meeting the examiner rule may request a 30-minute live session on any passed course. The owner commits to accepting at most one per month, and every request and its outcome stays public, including declined ones.

**Cost.** 3 hours to set up. About 2 hours per viva plus finding examiners, which is the real cost. Paid interviewers are acceptable if they will post under their own name.

**A sceptic can still say.** "The examiner is your friend", "one hour is a small sample", "someone fed answers off camera or through an earpiece". All fair. Real-time video deepfakes also exist, though a named examiner who knows what the owner looks like makes that a remote risk. The defence is volume and variety: several examiners, with their relationship to the owner stated, and a standing invitation to strangers.

### M6. Third-party archives and a public no-rewrite rule

**Proves.** That the public history at a given date was what it is today, according to archives the owner cannot edit, and that any rewrite of `main` would be visible.

**Implementation.**

1. **Ruleset.** In the repository settings create a ruleset for `main` with "Block force pushes" and "Restrict deletions", no bypass actors. Rulesets on public repositories are readable by anyone: `GET https://api.github.com/repos/zauberstern/GYM/rulesets` (returns an empty list today, live-tested). The owner can delete the ruleset, so `scripts/gym_proofs.py` also reads `GET /repos/zauberstern/GYM/activity?activity_type=force_push` and prints every force push it finds; that endpoint works without a login. Its retention period is not documented, which is why the next two items exist.

2. **Software Heritage.** Add a weekly job to `.github/workflows/verify-gym.yml`:

```yaml
  archive:
    if: github.event_name == 'schedule'
    runs-on: ubuntu-latest
    steps:
      - name: Ask Software Heritage to archive the repository
        run: curl -fsS -X POST "https://archive.softwareheritage.org/api/1/origin/save/git/url/https://github.com/zauberstern/GYM/"
      - name: Ask the Wayback Machine to capture the public pages
        run: |
          for u in https://zauberstern.github.io/GYM/ https://github.com/zauberstern/GYM/blob/main/ledger/chain.jsonl https://github.com/zauberstern/GYM/blob/main/ledger/commitments.jsonl; do
            curl -fsS -o /dev/null "https://web.archive.org/save/$u" || echo "capture failed: $u"
            sleep 20
          done
```

A `GET` on the same Software Heritage URL returns the request status and a `snapshot_swhid`; the verify script prints the latest one. The anonymous Wayback capture URL and current rate limits are unverified (documented limits from 2023: 4 captures a minute without a login); if it stops working, use the authenticated endpoint `POST https://web.archive.org/save` with an access key stored as a repository secret. `https://archive.org/wayback/available?url=...` confirms a snapshot exists.

3. **Proof pages.** `scripts/gym_proofs.py add` requests a Wayback capture of each new proof URL and stores the snapshot URL next to it, so an expired badge or deleted pull request still has a dated copy.

4. **Artifact attestations.** Add to the existing `verify` job:

```yaml
    permissions:
      id-token: write
      contents: read
      attestations: write
    steps:
      # ...existing steps...
      - uses: actions/attest@v4
        with:
          subject-path: |
            ledger/chain.jsonl
            ledger/commitments.jsonl
            ledger/external_proofs.json
            program.json
```

Free on public repositories. Each run writes a signed statement to the public Sigstore transparency log binding the file digests to this repository, workflow and commit. Unlike the workflow run itself it does not expire after 90 days. Anyone checks it with `gh attestation verify ledger/chain.jsonl -R zauberstern/GYM`, which works for the current file contents; older states are checked by checking out the older commit.

5. **GH Archive** needs no action: `https://data.gharchive.org/` already records every public push event for this repository by the hour, kept by a third party.

**Cost.** 2 hours once.

**A sceptic can still say.** "Archives only hold what you chose to push." Yes. They guard against rewriting, not against omission; M2 handles omission as far as it can be handled.

### M7. One command a sceptic can run in five minutes

**Proves.** Nothing new. It lowers the cost of checking from an afternoon to five minutes, and a claim that is cheap to check is worth more than one that is merely checkable. Recruiters form impressions quickly from coarse cues (Marlow, Dabbish and Herbsleb 2013), so the first screen has to carry the verdict.

**Implementation.** `make verify-external` runs `python3 scripts/gym_verify_all.py`, which needs Python 3.11, `openssl`, `git`, and optionally `gh`. It prints one line per check with PASS, FAIL or SKIPPED and the reason:

1. Chains intact (`verify_chain.py` on `chain.jsonl`, `commitments.jsonl`, `vivas.jsonl`).
2. Every token verifies and token times are in order (`gym_anchor.py verify`).
3. Beacon rounds match two relays (`--online`).
4. No force pushes in the activity log; ruleset present.
5. Latest Software Heritage snapshot ID and date.
6. Attestation for the current `chain.jsonl` verifies (skipped without `gh`).
7. Each automated outside result re-fetched and compared with its bar.
8. Manual checks listed with the exact URL to type and what to look for.
9. Summary in the words of section 5: what was verified, what cannot be.

`00_VERIFICATION.md` replaces its "Check it yourself" block with this command and an expected output sample.

**Cost.** 3 hours once, mostly glue.

**A sceptic can still say.** "I am running your script." It is short, uses no third-party packages, and each step names the plain command that does the same thing by hand.

### M8. Upgrade the weak tier B courses

**Proves.** For recordings: that the take was made after a given moment and included an element the performer could not have rehearsed. For proctored alternatives: the same as A1.

**Implementation.**

- **`MUS-101` piano.** Preferred: make the ABRSM Grade 1 Practical exam (face to face with an examiner) the pass bar instead of a stretch goal. ABRSM Performance Grades are assessed from a submitted video and are no stronger than a self-made recording. ABRSM has no public third-party verification page that this research could find; Trinity College London has one (`trinitycollege.com/verification`), so a Trinity graded exam is the better-evidenced choice if both are available locally. If the recording stays as the bar: one continuous take, hands and face in frame, opening with the performer reading aloud the current drand round number and the first 8 hex characters of its randomness from a phone held to the camera, then playing a scale chosen as `SCALES[int(randomness, 16) % len(SCALES)]` from the syllabus list committed in M2, then the programme. Record `round`, the file's SHA-256 and a token in `chain.jsonl`.
- **`FIN-501` Excel.** Preferred: a proctored exam with public verification. Options found: Microsoft Office Specialist Excel Expert (Certiport, Credly badge; exam ID rules not researched), the Financial Modeling Institute's AFM (proctored, holder directory; directory URL unverified). If recordings stay: a camera view of hands and screen in the same frame, and case inputs (revenue, growth rate, debt terms) generated by `scripts/gym_viva.py select` from a beacon round read aloud at the start, so the model cannot be rehearsed or prepared.
- **`SIL-701`.** State in the course page that solutions to rCore and CS144 labs are public, so a passing CI shows the code runs and nothing more. Evidence for this course is the viva in M5.

A camera that signs its captures (C2PA) would add a little: it shows a given device recorded these pixels at about this time. Few phones sign video, iPhones do not sign captures to that standard, and a signed recording of a screen is still a signed recording. Use it if the device supports it; do not build on it.

**Cost.** 30 minutes extra per recording, or exam fees.

**A sceptic can still say.** "A teacher stood behind the camera", or "the recording was spliced". A single continuous take with the beacon value spoken at the start makes splicing hard for an amateur and does not make it impossible.

### M9. OpenTimestamps as a second anchor

**Proves.** The same as the RFC 3161 tokens, but backed by the Bitcoin block chain instead of a certificate authority's signing key. It survives the compromise or disappearance of every timestamp authority.

**Implementation.** The client is not stdlib (`pip install opentimestamps-client`, version 0.8.0 released 2026-10-27), so it runs only in CI and never becomes a dependency of the repository's own tools. Weekly job:

```yaml
  ots:
    if: github.event_name == 'schedule'
    runs-on: ubuntu-latest
    permissions:
      contents: write
    steps:
      - uses: actions/checkout@v4
        with: { ref: anchors, fetch-depth: 0 }
      - run: pip install opentimestamps-client==0.8.0
      - run: |
          git fetch origin main
          for f in chain commitments vivas; do
            git show origin/main:ledger/$f.jsonl > "$f-$(date -u +%G-W%V).jsonl" 2>/dev/null || true
          done
          ots stamp *-$(date -u +%G-W%V).jsonl
          ots upgrade *.ots || true
          git add -A && git -c user.name=anchor-bot -c user.email=anchor-bot@users.noreply.github.com commit -m "Weekly OpenTimestamps anchor" && git push
```

The `anchors` branch is created once by hand as an orphan branch. A new proof is "pending" and depends on the calendar servers until `ots upgrade` attaches the path to a Bitcoin block, which takes a few hours; the job upgrades last week's proofs on its next run. A pending proof that is never upgraded becomes worthless if the calendar disappears. Full verification (`ots verify`) needs access to a Bitcoin node; a pruned node is enough.

**Cost.** 1 hour once.

**A sceptic can still say.** Nothing new about time. This closes the "your timestamp authority could be bribed or hacked" argument and no other.

### M10. Signed commits

**Proves.** That each commit was made by someone holding a key registered to the GitHub account. GitHub stores when it verified the signature. It proves nothing about when the work was done or by whom.

**Implementation.**

```bash
git config gpg.format ssh
git config user.signingkey ~/.ssh/id_ed25519.pub
git config commit.gpgsign true
```

Add the same public key to the GitHub account as a signing key. Optionally add "Require signed commits" to the ruleset from M6.

**Cost.** 15 minutes.

**A sceptic can still say.** "So it was your laptop." Yes. This only removes the suggestion that someone else pushed to the repository.

### M11. Replayable edit history of the watched files

**What it proves.** That the text of a watched file was built up through a specific sequence of edits, at a pace fixed by outside clocks. A reader can replay the session and see the order in which parts appeared, what was deleted and rewritten, and whether anything arrived in one large step. It does not prove who typed or where the text came from.

**Why this and not a keystroke logger.** A system-wide logger captures passwords and private messages, and its output is no harder to fake than a file history: synthetic key events with human timing are a solved problem. Reading only the named files gets the same evidence (the evolution of the text) with none of the exposure. Cryptography adds integrity and time, which is all it can add; it cannot certify the origin of an idea.

**Implementation in this repository (built).**

1. `scripts/gym_replay.py`: a `Recorder` that reads the watched files every 2 s and writes `ledger/sessions/<session>.replay.jsonl`. Events: `open`, `file` (full text when first seen), `edit` (position, characters removed, text inserted, SHA-256 of the file after it), `opaque` (hash only, for binary or large files), `gone`, `mark` (checkpoint) and `close`. Each event stores the hash of the previous one. Positions count Unicode code points.
2. Time binding. The `open` event holds the drand value fetched at the start. Every 10 minutes a `mark` has the running hash signed by one RFC 3161 authority (rotating Sigstore, FreeTSA, DigiCert; tokens in `ledger/anchors/replay_<session>_<seq>.<name>.tsr`) and stores a fresh drand value. The summary (last hash and counts) goes into the session's line in `ledger/chain.jsonl`, which is stamped by two authorities as before.
3. Checks. `verify_chain.py` rebuilds every state from the edits and compares the result with the log line. `gym_audit.py` verifies each checkpoint token against the event directly before the checkpoint, and labels a replay "pinned" only when every stretch from start to end is closed by a verified token and a fresh beacon value at the times the replay claims. A replay with a gap is kept and listed as not pinned; one built after the fact can verify but can never be pinned. `make verify-external` re-fetches the beacon rounds.
4. Reading. `docs/replay.html` is a static page that fetches a replay from the repository, recomputes every hash in the browser and plays it back. `gym_replay.py stats`, `log` and `export` do the same from a clone. A test runs the page's verifier under node against the Python one so the two cannot drift.
5. Privacy guards. Opt-in per session (`make trace`). Files that git ignores, files named like keys or credentials, symbolic links, non-text files and files over 512 KB are never stored as text.

**Cost.** Built in about a day. No ongoing effort beyond typing `make trace`. About 1 to 6 KB of tokens per 10 minutes of session.

**A sceptic can still say.** "You retyped a model's answer, or ran a script that typed it for you." Yes. A replay makes a fake cost the full session length in real time plus the invention of plausible mistakes; it does not make it impossible. It ranks below every mechanism that involves an outside party and is labelled as context in `00_VERIFICATION.md`.

**Rules tightened after review of the first implementation.** A booking counts as announced only if an outside timestamp token on it is dated on or before the result. A defence must be opened with a beacon value at most three minutes old, and the question bank version it used is kept on file so its pick stays checkable. Open bookings and defences go overdue by the real date, not by the date of the last ledger line. A line stamped late is never created by the tools: `make anchor` works for ten minutes after a line.

## 4. Mechanisms rejected

| Mechanism | Why not |
| :--- | :--- |
| **AI-text or AI-code detector scores** | They do not work as proof. Fourteen tools tested, none above 80% accuracy and all worse after paraphrasing (Weber-Wulff et al. 2023). Simple edits cut accuracy from about 39% to 17% (Perkins et al. 2024). They flag non-native English writers at high rates (Liang et al. 2023). OpenAI withdrew its own classifier in 2023 for low accuracy. A "passed the detector" badge would be evidence of nothing and a reader who knows the literature would count it against the program |
| **System-wide keystroke logging or full screen recording of every session** | Typing-process data does separate composing from transcribing in small studies with naive subjects, but a person who retypes model output while paraphrasing, or a replay script with human-like timing, defeats it, and browser extensions that do this are sold openly. A logger that sees every key also captures passwords and private messages in a public repository. The file-scoped edit history in M11 keeps the useful part (how the text was built) without that exposure |
| **Self-run webcam proctoring** | The owner controls the camera, the room and the file. Commercial online proctoring already fails against deliberate cheaters; a home-made version adds nothing a single-take recording does not |
| **Self-issued Open Badges 3.0 or W3C Verifiable Credentials** | These formats prove who signed a claim. A badge the owner issues to the owner proves the owner said so. Useful only when the issuer is someone else |
| **Storing records on a public blockchain, tokens, NFTs** | Adds cost and vocabulary. Timestamping is the only property needed and M3 and M9 give it for free |
| **gitsign (Sigstore keyless commit signing)** | GitHub does not show these commits as verified, it adds a toolchain, and the artifact attestation in M6 already puts the ledger digests into the same transparency log. Rekor is also mid-migration to a new version with rotating log addresses, which is a poor base for a personal script |
| **Direct use of Rekor or `cosign sign-blob`** | Same log as M6 with more moving parts. `actions/attest` is the maintained path |
| **NIST Randomness Beacon** | Single operator, still labelled a beta prototype, signing certificate expires 2027-03-20, and a 2026 note reports a range of pulses with a wrong certificate reference. drand is run by many independent parties and is as easy to fetch |
| **GitHub Actions run history as the long-term clock** | Runs, checks and logs are deleted after at most 90 days on public repositories since 2026-10-01. Keep the nightly job; stop citing it as the defence against backdating |
| **GitHub contribution graph, stars, streaks** | Commit dates are set by the author, so the graph can be painted. Stars are bought in bulk. No reader who knows this gives them weight |
| **LeetCode contest rating, HackerRank skill certificates** | Unproctored, with widely reported answer leaks and periodic mass bans. Weaker than Codeforces, which is already only A2 |
| **Online-proctored sittings where a test centre exists** | Weaker identity check for the same fee. Listed here so the choice is explicit |
| **Paying for more certificates to pad the list** | Each added exam costs weeks. Credibility comes from the completeness of the record and the live checks, not from the count |

## 5. Limits

This section is written to be published as it stands.

**What this record cannot show, and no self-run record can.**

1. **That a logged session was spent studying.** The timestamps on each session come from outside services and cannot be invented afterwards. They show that a timer started and stopped when the log says. They do not show who was at the desk or what they were doing.
2. **That work done without supervision was done without help.** Code, essays, proofs, design documents and models in the linked repositories may have been written with an AI model, copied, or done with another person. There is no reliable test for this. Detector tools are not accurate enough to count as evidence in either direction, and none is used here.
3. **That an online rating belongs to the person.** A contest rating shows that an account performed at that level. It is listed as account-bound for that reason.
4. **That a proctored exam was sat by the named person.** Exam bodies check identity documents, and impersonation with forged documents has happened at language and certification exams. A pass here means the body's own check was passed; it is as strong as that body's process and no stronger.
5. **That there were no attempts other than the ones listed.** Every exam listed here was announced and timestamped before it was sat, and failures are shown. An exam that was never announced would not appear. Exam bodies do not publish attempt histories.
6. **That a recording was unassisted.** A single continuous take that begins with a public random number proves when it was made and that part of the task was not known in advance. It does not show what was outside the frame.
7. **That a live examiner was impartial or thorough.** Each examiner is named, posts from their own long-standing account and states their relationship to the student. One hour of questions samples a course; it does not cover it.
8. **That the skill persists.** Every result is dated. A pass from two years ago says what was true two years ago.

**What it does show.**

- Each result was decided by a named outside party and can be confirmed on that party's own site.
- Targets, accounts and exam bookings were published before outcomes, with timestamps from independent authorities, so the record was not arranged after the fact.
- The log and its history have not been rewritten, according to archives the student does not control.
- For courses without a proctored exam, an outside person examined the student live on material the student could not predict, and published the verdict.
- Anyone can request a further live session.

**How to read it.** Treat hours and notes as a diary. Treat repositories as things that exist and run. Treat proctored, in-person results as the evidence, and live examinations as the check on everything else. If a claim on this site goes beyond that, it is an error; please open an issue.

## 6. The AI question, evidence by evidence

By late 2026 published results show frontier models passing mock versions of all three CFA levels (Patel et al. 2025: 97.6% on Level I), passing a large share of IT certification question sets as early as 2023 (Noever and Ciolino 2023), and solving every problem at the ICPC World Finals 2025. Human markers do not notice: in a blind test at a UK university 94% of AI-written exam answers went undetected and scored above real students (Scarfe et al. 2024). The working assumption has to be that any unsupervised written, coded or multiple-choice task in these subjects can be done by a model. In signalling terms (Spence 1973) such work has stopped being costly to fake, so it has stopped being a signal.

| Evidence | Survives the objection "a model did it"? | Why |
| :--- | :--- | :--- |
| In-person proctored exam, ID checked (CFA, telc, AWS at a test centre) | Yes, to the limit of the body's security | No device access; identity checked by staff |
| Language oral exam with a human examiner | Yes | Real-time speech with a person |
| Live viva or pairing session with an outside examiner, questions unknown in advance | Mostly | Real-time, interactive, examiner can probe. Off-camera help is possible but hard to sustain under follow-up questions |
| Online-proctored exam | Partly | Proctoring tools miss deliberate cheating in tests; a second device is hard to rule out |
| Single-take recording with beacon-chosen content, hands and face in frame | Partly, for physical skills | A model cannot play the piano for you. For screen work the help can be out of frame |
| Merged pull request to a third-party project | No, as to authorship. Yes, as to quality and collaboration | Maintainers judged the patch. Many projects now require AI use to be disclosed and the author to be able to explain the change (Ghostty, curl, DataFusion); the review thread shows the author answering questions, which is weak supporting evidence |
| Online contest rating | No | Models outperform the bar; enforcement is by trust |
| Repositories, labs passing an autograder, replications | No | Shows the artifact works |
| Essays, design documents, typeset proofs, postmortems | No | |
| Byte-growth traces, timers, typing-process data | No | Shows elapsed time and gradual growth; retyping defeats it |
| Detector score | No, and it should not be shown | Unreliable in both directions |
| Mock-exam scores, card reviews, hours | No | Self-reported |

The consequence for this program: the honor-code line about labelling AI help stays, and gains a field `ai_use` (`none`, `assisted`, `generated`) on session lines and deliverables so the declaration is explicit and timestamped. It is a statement by the owner, tier C like every other statement by the owner. Courses whose only evidence sits in the "No" rows (`SYS-601`, `SIL-701`, `THY-801`, `QNT-801`, and `ALG-601` as it stands) need a live examination before they are shown as passed.

## 7. How comparable efforts earn trust

- **Open-source contribution.** What employers in the interview studies valued was work accepted by maintainers of someone else's project, because the acceptance decision was not the candidate's (Marlow and Dabbish 2013). Activity volume and popularity counts were weak cues then and are purchasable now.
- **Recurse Center.** Admission is by written application, a conversation and a live pairing session on the applicant's own code. It issues no certificates and describes degrees and credentials as poor proxies. Trust comes from an interactive check by a person.
- **Competitive programming.** Ratings were trusted because contests were hard to fake in real time. Since 2024 platforms have restricted AI use by rule and concede they enforce it by trust. Onsite finals remain credible; no proctored individual format open to adults was found in this research.
- **Open badges and verifiable credentials.** They solved forgery of the document. They never addressed whether the issuer's assessment was sound. Useful when the issuer is an exam body; empty when self-issued.
- **Proctored certification.** A 2025 Linux Foundation survey of more than 500 hiring and training leaders reports 71% consider certifications important in hiring. Certification bodies themselves publish warnings about proxy test takers, so even this tier is a matter of cost to fake, not impossibility.
- **Hiring practice since 2024.** Practitioner reporting describes a move back to onsite or live interviews and to take-home work followed by a live defence. This is opinion and trade reporting, not measurement, and it points the same way as the assessment-security literature: supervised and interactive, or not relied upon.

## 8. Build order

1. Recreate the genesis line; add the ruleset and signed commits (M6 step 1, M10). 30 minutes.
2. M1 edits to `program.json`, `00_REQUIREMENTS.md`, `00_VERIFICATION.md`. 1 hour.
3. M3: `scripts/gym_anchor.py`, changes to tracker, tracer and verifier, tests. 4 hours.
4. M2: `scripts/gym_commit.py`, register the outside accounts and current pass bars as the first lines. 2 hours.
5. M4 and M7 together. 6 hours.
6. M6 workflow jobs. 1.5 hours.
7. M5 protocol text and issue templates; schedule the first viva once a course has deliverables. 3 hours.
8. M8 per course when its assessment comes up. M9 whenever convenient.

Total one-off effort is about 20 hours. Do steps 1 to 4 before the first study session is logged, because the record is empty today and every line written before anchoring exists is a line that cannot be anchored retroactively.

## 9. Open items to verify before relying on them

- Whether the telc Deutsch B2+ Beruf certificate carries the QR code used by telc's verification portal.
- Credly's public badge URL pattern and machine-readable endpoint; whether AWS still issues the 16-character validation number on new certificates.
- Identity rules for ABRSM Practical Grades and for Certiport exams.
- Whether the anonymous Wayback capture URL still accepts requests from GitHub's runners, and the current rate limits.
- Retention of the GitHub repository activity endpoint.
- Software Heritage rate limits for save requests.
- The Codeforces rule text itself (the site blocked automated reading; the summary here comes from press coverage of the September 2024 post).
- Several effect sizes from papers before 2024 are quoted from abstracts as recalled by the research pass; re-read the paper before quoting a number publicly.

## 10. Sources

### Timestamping, logs and archives

- RFC 3161, Time-Stamp Protocol: https://www.rfc-editor.org/rfc/rfc3161
- FreeTSA: https://freetsa.org/
- Sigstore timestamp authority certificate chain: https://timestamp.sigstore.dev/api/v1/timestamp/certchain
- OpenTimestamps: https://opentimestamps.org/ and https://github.com/opentimestamps/opentimestamps-client and https://pypi.org/project/opentimestamps-client/
- Rekor v2 general availability: https://blog.sigstore.dev/rekor-v2-ga/ and https://blog.sigstore.dev/rekor-evolution/
- gitsign: https://github.com/sigstore/gitsign
- cosign blob signing: https://docs.sigstore.dev/cosign/signing/signing_with_blobs/
- GitHub artifact attestations: https://docs.github.com/en/actions/concepts/security/artifact-attestations and https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/use-artifact-attestations and https://github.com/actions/attest-build-provenance
- GitHub Actions retention now covers runs, checks and statuses: https://github.blog/changelog/2026-10-01-actions-retention-now-covers-checks-runs-and-statuses
- GitHub Events API and payload changes: https://docs.github.com/en/rest/activity/events and https://github.blog/changelog/2025-08-08-upcoming-changes-to-github-events-api-payloads/
- GitHub activity view: https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/using-the-activity-view-to-see-changes-to-a-repository
- GitHub rulesets and protected branches: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets and https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches
- GitHub commit signature verification: https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification
- Git commit dates are user-set: https://git-scm.com/docs/git-commit
- GH Archive: https://www.gharchive.org/
- Wayback Machine Save Page Now API notes (2023): https://archive.org/details/spn-2-public-api-page-docs-2023-01-22
- Software Heritage save API: https://archive.softwareheritage.org/api/1/origin/save/doc/
- drand HTTP API and specification: https://docs.drand.love/developer/http-api and https://docs.drand.love/docs/specification/
- NIST Randomness Beacon 2.0: https://csrc.nist.gov/projects/interoperable-randomness-beacons/beacon-20

### Exam bodies, platforms and verification

- AWS digital badges and verification: https://aws.amazon.com/certification/certification-digital-badges/ and https://aws.amazon.com/verification and https://aws.amazon.com/certification/policies/during-testing
- Pearson VUE OnVUE for AWS: https://www.pearsonvue.com/us/en/aws/onvue.html
- Credly Open Badges endpoints: https://credly.com/docs/obi_specified_endpoints
- telc digital certificates FAQ: https://www.telc.net/en/language-examinations/telc-zertifikate-digital/faq-telc-zertifikate/
- Goethe-Institut certificate verification: https://www.goethe.de/verify
- CFA Institute badges and identification policy: https://www.cfainstitute.org/membership/social-media and https://www.cfainstitute.org/about/governance/policies/cfa-program-identification-policy
- Codeforces API: https://codeforces.com/apiHelp ; AI rule (September 2024): https://codeforces.com/blog/entry/133941 ; press summary: https://the-decoder.com/code-competition-codeforces-bans-ai-code-as-as-it-reaches-new-heights-that-cannot-be-overlooked/
- AtCoder rules on generative AI: https://info.atcoder.jp/entry/llm-rules-en
- GitHub pull request API: https://docs.github.com/en/rest/pulls/pulls
- Project AI policies: https://github.com/ghostty-org/ghostty/blob/main/AI_POLICY.md ; https://curl.se/dev/contribute.html ; https://datafusion.apache.org/contributor-guide ; https://wiki.gentoo.org/wiki/Project:Council/AI_policy ; https://www.qemu.org/docs/master/devel/code-provenance.html
- Trinity College London verification: https://trinitycollege.com/verification
- CodeSignal proctored results: https://support.codesignal.com/hc/en-us/articles/360039879314-What-does-an-Assessment-Result-look-like-and-how-do-I-get-it
- LeetCode contest rules: https://leetcode.com/discuss/post/951105/
- Microsoft badges issued by Certiport: https://support.credly.com/hc/en-us/articles/16793887320091-Microsoft-Badges-issued-by-Certiport
- W3C Verifiable Credentials Data Model 2.0: https://www.w3.org/TR/vc-data-model-2.0/
- Open Badges 3.0: https://www.imsglobal.org/spec/ob/v3p0/
- Recurse Center, what we look for: https://www.recurse.com/what-we-look-for
- Proxy testing warning (CompTIA): https://www.comptia.org/blog/why-proxy-testing-sets-you-up-for-failure
- German language-exam proxy cases (press): https://www.berliner-zeitung.de/news/nuernberg-polizei-deckt-organisierten-betrug-bei-deutsch-und-einbuergerungstests-auf-li.10018188 ; https://www.stuttgarter-zeitung.de/lokales/stuttgart/razzia-auch-im-grossraum-stuttgart-sprachschulen-wegen-gefaelschter-zertifikate-durchsucht-15-festnahmen-78880535.html ; https://www.bundestag.de/presse/hib/kurzmeldungen-1116940

### AI capability

- Gemini at the ICPC World Finals 2025: https://deepmind.google/discover/blog/gemini-achieves-gold-level-performance-at-the-international-collegiate-programming-contest-world-finals/
- OpenAI o3 Codeforces claim, December 2024: https://simonwillison.net/2024/Dec/20/live-blog-the-12th-day-of-openai/
- AtCoder World Tour Finals 2025 Heuristic: https://atcoder.jp/contests/awtf2025heuristic
- Patel et al. (2025). Reasoning Models Ace the CFA Exams. arXiv:2512.08270 (preprint)
- Callanan et al. (2023). Can GPT models be Financial Analysts? arXiv:2310.08678
- Mahfouz et al. (2024). EMNLP Industry Track. doi:10.18653/v1/2024.emnlp-industry.80
- Noever and Ciolino (2023). Professional Certification Benchmark Dataset. arXiv:2305.05377
- Scarfe, Watcham, Clarke and Roesch (2024). A real-world test of artificial intelligence infiltration of a university examinations system. PLOS ONE. doi:10.1371/journal.pone.0305354

### Detection and process evidence

- Weber-Wulff et al. (2023). Testing of detection tools for AI-generated text. International Journal for Educational Integrity. doi:10.1007/s40979-023-00146-z
- Liang, Yuksekgonul, Mao, Wu and Zou (2023). GPT detectors are biased against non-native English writers. Patterns. doi:10.1016/j.patter.2023.100779
- Perkins et al. (2024). International Journal of Educational Technology in Higher Education. doi:10.1186/s41239-024-00487-w
- Dugan et al. (2024). RAID. ACL 2024. doi:10.18653/v1/2024.acl-long.674
- Sadasivan et al. (2023). Can AI-Generated Text be Reliably Detected? arXiv:2303.11156
- OpenAI classifier withdrawal note: https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text
- Crossley, Tian, Choi, Holmes and Morris (2024). Educational Data Mining 2024. doi:10.5281/zenodo.10655878
- Kundu et al. (2024). IEEE IJCB. doi:10.1109/IJCB62174.2024.10744461
- Roh, Kumar and Ngo (2025). arXiv:2507.22956
- Condrey (2026). arXiv:2601.17280 (single-author preprint)

### Assessment security, cheating and proctoring

- Dawson (2021). Defending Assessment Security in a Digital World. Routledge. doi:10.4324/9780429324178
- Dawson, Bearman, Dollinger and Boud (2024). Validity matters more than cheating. Assessment and Evaluation in Higher Education. doi:10.1080/02602938.2024.2386662
- Sotiriadou, Logan, Daly and Guest (2020). Studies in Higher Education. doi:10.1080/03075079.2019.1582015
- Bretag et al. (2019). Contract cheating and assessment design. Assessment and Evaluation in Higher Education. doi:10.1080/02602938.2018.1527892
- Bretag et al. (2019). Contract cheating: a survey of Australian university students. Studies in Higher Education. doi:10.1080/03075079.2018.1462788
- Newton (2018). How common is commercial contract cheating in higher education? Frontiers in Education. doi:10.3389/feduc.2018.00067
- Dawson and Sutherland-Smith (2018). doi:10.1080/02602938.2017.1336746 ; (2019). doi:10.1080/02602938.2018.1531109
- Bergmans, Bouali, Luttikhuis and Rensink (2021). On the Efficacy of Online Proctoring using Proctorio. CSEDU. doi:10.5220/0010399602790290
- Burgess et al. (2022). Watching the watchers: bias and vulnerability in remote proctoring software. USENIX Security. arXiv:2205.03009
- Lodge, Howard, Bearman, Dawson et al. (2023). Assessment reform for the age of artificial intelligence. TEQSA: https://www.teqsa.gov.au/
- Liu and Bridgeman (2023). What to do about assessments if we can't out-design or out-run AI? Teaching@Sydney, University of Sydney

### Hiring, signalling and preregistration

- Schmidt and Hunter (1998). Psychological Bulletin. doi:10.1037/0033-2909.124.2.262
- Sackett, Zhang, Berry and Lievens (2022). Journal of Applied Psychology. doi:10.1037/apl0000994
- Marlow and Dabbish (2013). Activity traces and signals in software developer recruitment and hiring. CSCW. doi:10.1145/2441776.2441794
- Marlow, Dabbish and Herbsleb (2013). Impression formation in online peer production. CSCW. doi:10.1145/2441776.2441792
- Sarma et al. (2016). ICGSE. doi:10.1109/ICGSE.2016.35
- Linux Foundation (2025). State of Tech Talent Report
- Spence (1973). Job market signaling. Quarterly Journal of Economics. doi:10.2307/1882010
- Nosek, Ebersole, DeHaven and Mellor (2018). The preregistration revolution. PNAS. doi:10.1073/pnas.1708274114
- Scheel, Schijen and Lakens (2021). Advances in Methods and Practices in Psychological Science. doi:10.1177/25152459211007467
- Kaplan and Irvin (2015). PLOS ONE. doi:10.1371/journal.pone.0132382

### Recordings

- Google Security Blog on Pixel 10 and C2PA (September 2025): https://security.googleblog.com/
- C2PA specification: https://c2pa.org/
