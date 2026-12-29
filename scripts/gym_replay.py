#!/usr/bin/env python3
"""
Edit replay: a replayable history of how the watched files were written.

`gym_watch.py --replay` reads the watched files every two seconds. Whenever one has
changed, the change is stored as "at this position, remove N characters and insert this
text". Played back in order, the events rebuild every intermediate state of the file, so
a reader can watch the work being built: the false starts, the deletions, the order in
which the parts appeared.

What makes it hard to forge after the fact:

  * every event stores the hash of the event before it, and the last hash goes into the
    session log line, which two timestamp authorities sign;
  * the first event contains a public random value that did not exist before the session;
  * every ten minutes a checkpoint has the running hash signed by a timestamp authority
    and stores a fresh random value. When every checkpoint is signed and none is late,
    each stretch of the history is pinned between two outside clocks, and the audit calls
    the replay "pinned": the edits happened at the pace the file says. A replay recorded
    offline, or with a missed checkpoint, is kept and labelled "not pinned"; it shows the
    order of the edits and says nothing reliable about their pace.

What it does not show: who typed, or where the text came from. Someone can retype text
from another screen, and a script can type a prepared file at human speed. A replay costs
a forger the full length of the session in real time. It is corroboration, not proof.

Scope: only files named with `--watch`, only their text. Nothing outside them is read:
no keystrokes, no clipboard, no other window. Files that git ignores, files that look
like keys or credentials, and files that are not UTF-8 text are never stored.

  python3 scripts/gym_replay.py verify                 # check every replay and its checkpoints
  python3 scripts/gym_replay.py stats  SESSION         # counts and a per-minute activity table
  python3 scripts/gym_replay.py log    SESSION         # one line per event
  python3 scripts/gym_replay.py export SESSION --out DIR [--at SEQ]   # rebuild the files

SESSION is a session id such as 20270104T181500Z_DBS-701, or a path to a .replay.jsonl file.
To watch a replay, open docs/replay.html (published as replay.html on the program's site).
"""

from __future__ import annotations

import argparse
import difflib
import fnmatch
import hashlib
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SESSIONS_DIR = ROOT / "ledger" / "sessions"
SUFFIX = ".replay.jsonl"

VERSION = 1
ZERO = "0" * 64
MAX_TEXT_BYTES = 512 * 1024        # a larger file is recorded by hash only
MAX_FILES = 300                    # more than this under --watch is a mistake, not a study session
LARGE_INSERT_CHARS = 1000          # net growth of one edit that is marked for review
CHECKPOINT_FRESH = timedelta(seconds=180)   # a checkpoint's random value must be this new
CLOCK_SLACK = timedelta(seconds=120)        # allowed disagreement between this machine and outside clocks

IGNORED_PARTS = {".git", "__pycache__", ".venv", "node_modules", ".DS_Store", "target", ".idea", ".vscode"}
SECRET_PATTERNS = (
    ".env", ".env.*", "*.env", ".envrc", "*.pem", "*.key", "*.p12", "*.pfx", "*.kdbx", "*.keystore", "*.jks",
    "id_rsa*", "id_dsa*", "id_ecdsa*", "id_ed25519*", ".netrc", ".npmrc", ".pypirc", ".git-credentials", ".htpasswd",
    "credentials", "credentials.*", "secrets.*", "token.txt", "kubeconfig", "service-account*.json",
    "*.tfvars", "*.tfstate", "*.tfstate.backup",
)
PIN_SLACK = timedelta(minutes=2)   # how late a checkpoint may be before the stretch it closes counts as unpinned
SUMMARY_KEYS = ("head", "events", "edits", "chars_in", "chars_out", "largest_insert", "large_inserts", "checkpoints", "duration_ms")
# Checkpoints rotate through the authorities so no single one carries the history.
CHECKPOINT_ROTATION = (("sigstore", "freetsa", "digicert"), ("freetsa", "digicert", "sigstore"), ("digicert", "sigstore", "freetsa"))


# ----------------------------------------------------------------------------- primitives

def event_hash(ev: dict) -> str:
    """SHA-256 of the event without its own `hash`, as compact JSON with sorted keys and ASCII escapes."""
    body = {k: v for k, v in ev.items() if k != "hash"}
    return hashlib.sha256(json.dumps(body, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()


def text_sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _common_prefix(a: str, b: str) -> int:
    lo, hi = 0, min(len(a), len(b))
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if a[:mid] == b[:mid]:
            lo = mid
        else:
            hi = mid - 1
    return lo


def _common_suffix(a: str, b: str) -> int:
    lo, hi = 0, min(len(a), len(b))
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if a[len(a) - mid:] == b[len(b) - mid:]:
            lo = mid
        else:
            hi = mid - 1
    return lo


def span(old: str, new: str) -> tuple[int, int, str]:
    """The one replaced stretch that turns `old` into `new`: (position, characters removed, text inserted).

    Positions count Unicode code points. Several separate changes between two reads come out
    as one stretch that covers all of them, which is larger but still exact.
    """
    pre = _common_prefix(old, new)
    suf = _common_suffix(old[pre:], new[pre:])
    return pre, len(old) - pre - suf, new[pre:len(new) - suf]


def spans(old: str, new: str) -> list[tuple[int, int, str]]:
    """The replaced stretches that turn `old` into `new`, in order, each positioned in the text as it stands
    once the stretches before it are applied.

    One small change is one stretch. A save that touched several places (a rename, a formatter) is split by
    line so that untouched lines between the changes are not counted as rewritten.
    """
    pre, delete, ins = span(old, new)
    if delete == 0 or not ins or (delete < 200 and len(ins) < 200):
        return [(pre, delete, ins)] if (delete or ins) else []
    a, b = old[pre:pre + delete].splitlines(keepends=True), ins.splitlines(keepends=True)
    if len(a) + len(b) > 20000:
        return [(pre, delete, ins)]
    out: list[tuple[int, int, str]] = []
    at_old, shift = pre, 0          # position in `old`; growth caused by the stretches already emitted
    starts = [0]
    for line in a:
        starts.append(starts[-1] + len(line))
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == "equal":
            continue
        # The same number of lines on both sides is taken line by line (a rename); otherwise as one block.
        pairs = [(i, i + 1, j, j + 1) for i, j in zip(range(i1, i2), range(j1, j2))] if i2 - i1 == j2 - j1 else [(i1, i2, j1, j2)]
        for x1, x2, y1, y2 in pairs:
            p2, d2, ins2 = span("".join(a[x1:x2]), "".join(b[y1:y2]))
            if d2 or ins2:
                out.append((at_old + starts[x1] + p2 + shift, d2, ins2))
                shift += len(ins2) - d2
    return out


def apply_edit(text: str, pos: int, delete: int, ins: str) -> str:
    return text[:pos] + ins + text[pos + delete:]


def utc_iso(ts: float) -> str:
    return datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_utc(ts: str) -> datetime:
    return datetime.fromisoformat(ts.replace("Z", "+00:00"))


def looks_secret(name: str) -> bool:
    low = name.lower()
    return any(fnmatch.fnmatch(low, pat) for pat in SECRET_PATTERNS)


def git_ignored(path: Path) -> bool:
    """True when the file sits in a git work tree that ignores it. Such files are never stored.

    Exit code 1 means "not ignored" and 128 means "not in a git work tree". Anything else, including a
    timeout, is treated as ignored: when in doubt the file is left out.
    """
    try:
        r = subprocess.run(["git", "-C", str(path.parent), "check-ignore", "-q", str(path)], capture_output=True, timeout=5)
    except FileNotFoundError:
        return False   # git is not installed, so nothing is a work tree
    except Exception:
        return True
    return r.returncode not in (1, 128)


def replay_path(session: str) -> Path:
    """Accepts a session id or a path."""
    p = Path(session)
    if p.suffix == ".jsonl" or p.exists():
        return p.resolve()
    return SESSIONS_DIR / f"{session}{SUFFIX}"


# ----------------------------------------------------------------------------- recording

class Recorder:
    """Writes one replay file. Call `poll()` every couple of seconds, `checkpoint()` now and then, `close()` once."""

    def __init__(self, out: Path, watch: list[Path], session: str, course: str, beacon: dict | None,
                 interval_ms: int = 2000, now=time.time, quiet: bool = False, checkpoint_ms: int = 600000) -> None:
        self.out = out
        self.watch = [Path(w).resolve() for w in watch]
        self.session = session
        self.now = now
        self.quiet = quiet
        parents = [str(w.parent) for w in self.watch]
        self.base = Path(os.path.commonpath(parents)) if parents else Path.cwd()
        self.start = now()
        self.last_t = 0
        self.seq = 0
        self.head = ZERO
        self.text: dict[str, str] = {}        # label -> current text
        self.opaque: dict[str, str] = {}      # label -> sha256 of a file stored by hash only
        self.sig: dict[str, tuple[int, int]] = {}
        self.missing: dict[str, int] = {}
        self.pending_empty: set[str] = set()
        self.refused: dict[Path, str] = {}    # path -> reason it is never stored
        self.checkpoints = 0
        self.closed = False
        self.initial: set[str] = set()
        self.over_limit = False
        out.parent.mkdir(parents=True, exist_ok=True)
        if out.exists():
            raise FileExistsError(f"{out} already exists; a replay is never appended to or overwritten")
        self._emit(op="open", v=VERSION, session=session, course=course, started_utc=utc_iso(self.start),
                   beacon=beacon, interval_ms=int(interval_ms), checkpoint_ms=int(checkpoint_ms))
        self.initial = set(self._files(strict=True))
        self.poll(base=True)

    # -- low level

    def _emit(self, **fields) -> dict:
        t = max(self.last_t, int((self.now() - self.start) * 1000))
        if "utc" in fields:
            fields["utc"] = utc_iso(self.start + t / 1000)   # always agrees with `t`, even if the clock was adjusted
        ev = {"seq": self.seq, "t": t, "prev": self.head, **fields}
        ev["hash"] = event_hash(ev)
        # The line is written before any in-memory state changes, so the file is never behind the recorder.
        with self.out.open("a", encoding="utf-8") as f:
            f.write(json.dumps(ev, sort_keys=True) + "\n")
        self.last_t, self.head, self.seq = t, ev["hash"], self.seq + 1
        return ev

    def _say(self, msg: str) -> None:
        if not self.quiet:
            print(msg)

    def _allowed(self, p: Path) -> bool:
        if p in self.refused:
            return False
        if p.resolve() == self.out.resolve():
            reason = "it is the replay file itself"
        elif looks_secret(p.name):
            reason = "its name looks like a key or credentials file"
        elif git_ignored(p):
            reason = "git ignores it"
        else:
            return True
        self.refused[p] = reason
        self._say(f"  not recorded: {p.name} ({reason})")
        return False

    def _label(self, p: Path) -> str:
        return p.relative_to(self.base).as_posix()

    def _files(self, strict: bool = False) -> dict[str, Path]:
        found: dict[str, Path] = {}
        for w in self.watch:
            if w.is_file():
                candidates = [w]
            elif w.is_dir():
                # A link could point anywhere on the disk, so links are never followed or read.
                candidates = [c for c in sorted(w.rglob("*")) if not c.is_symlink() and c.is_file()
                              and not (IGNORED_PARTS & set(c.relative_to(w).parts)) and w in c.resolve().parents]
            else:
                candidates = []
            for c in candidates:
                label = self._label(c)
                known = label in self.text or label in self.opaque
                if not known and not self._allowed(c):
                    continue
                if not known and len(found) >= MAX_FILES:
                    if strict:
                        raise SystemExit(f"--watch covers more than {MAX_FILES} files. Name the files or a narrower folder.")
                    if not self.over_limit:
                        self.over_limit = True
                        self._say(f"  more than {MAX_FILES} files under --watch; the extra ones are not recorded")
                    continue
                found[label] = c
        return found

    @staticmethod
    def _read(p: Path, sig: tuple[int, int]) -> tuple[str, str] | None:
        """('text', content) or ('opaque', sha256), or None when the file changed while it was being read."""
        try:
            raw = p.read_bytes()
            st = p.stat()
        except OSError:
            return None
        if (st.st_mtime_ns, st.st_size) != sig or len(raw) != sig[1]:
            return None
        if len(raw) <= MAX_TEXT_BYTES and b"\x00" not in raw:
            try:
                return "text", raw.decode("utf-8")
            except UnicodeDecodeError:
                pass
        return "opaque", hashlib.sha256(raw).hexdigest()

    # -- public

    def poll(self, base: bool = False) -> int:
        """Compare every watched file with its last recorded state and write what changed. Returns events written."""
        if self.closed:
            return 0
        written = 0
        files = self._files()
        seen: set[str] = set()
        for label, p in files.items():
            try:
                st = p.stat()
            except OSError:
                continue
            seen.add(label)
            sig = (st.st_mtime_ns, st.st_size)
            if self.sig.get(label) == sig:
                continue
            got = self._read(p, sig)
            if got is None:
                continue                      # mid-save; the next poll sees the settled file
            kind, value = got
            if kind == "opaque":
                if self.opaque.get(label) != value:
                    self._emit(op="opaque", path=label, sha=value, bytes=sig[1])
                    written += 1
                self.text.pop(label, None)
                self.opaque[label] = value
            elif label not in self.text:
                # Text that was already there (seen at the start, or known by hash) is not counted as written.
                self._emit(op="file", path=label, text=value, sha=text_sha(value), base=bool(base or label in self.initial or label in self.opaque))
                written += 1
                self.opaque.pop(label, None)
                self.text[label] = value
            elif value != self.text[label]:
                # Some editors empty a file and then write it. One empty read is not believed until it repeats.
                if value == "" and label not in self.pending_empty:
                    self.pending_empty.add(label)
                    continue
                current = self.text[label]
                for pos, delete, ins in spans(current, value):
                    current = apply_edit(current, pos, delete, ins)
                    self._emit(op="edit", path=label, pos=pos, **{"del": delete}, ins=ins, sha=text_sha(current))
                    written += 1
                    self.text[label] = current
                if current != value:
                    raise RuntimeError(f"internal error: the recorded edits do not rebuild {label}")
            self.pending_empty.discard(label)
            self.sig[label] = sig
        for label in [k for k in list(self.text) + list(self.opaque) if k not in seen]:
            self.missing[label] = self.missing.get(label, 0) + 1
            if self.missing[label] >= 2:      # atomic saves make a file vanish for an instant
                self._emit(op="gone", path=label)
                written += 1
                for d in (self.text, self.opaque, self.sig, self.missing):
                    d.pop(label, None)
        for label in seen:
            self.missing.pop(label, None)
        return written

    def checkpoint(self) -> dict:
        """Have the running hash signed by an outside clock and store a fresh public random value."""
        import gym_anchor
        self.poll()
        stamped = self.seq - 1
        stem = f"replay_{self.session}_{stamped:06d}"
        order = CHECKPOINT_ROTATION[self.checkpoints % len(CHECKPOINT_ROTATION)]
        tokens = gym_anchor.stamp(self.head, stem, want=1, order=order)
        ev = self._emit(op="mark", stamped=stamped, tokens=tokens, beacon=gym_anchor.beacon(), utc=utc_iso(self.now()))
        self.checkpoints += 1
        return ev

    def close(self) -> dict:
        """Take a last reading, end the file and return the summary that goes into the session log line."""
        self.poll()
        if self.pending_empty or self.missing:
            time.sleep(0.3)   # a file emptied or removed just before the end is believed only if it stays that way
            self.poll()
        self._emit(op="close", utc=utc_iso(self.now()))
        self.closed = True
        ok, msg, summary = verify_file(self.out)
        if not ok:
            raise RuntimeError(f"the replay just written does not verify: {msg}")
        return summary


# ----------------------------------------------------------------------------- reading and checking

def load(path: Path) -> list[dict]:
    return [json.loads(ln) for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]


def walk(events: list[dict], upto: int | None = None):
    """Yield (event, files) after applying each event, where files maps path -> text (None when stored by hash only).

    Raises ValueError at the first event that does not fit the state before it.
    """
    files: dict[str, str | None] = {}
    for ev in events:
        if upto is not None and ev["seq"] > upto:
            return
        op, path = ev.get("op"), ev.get("path")
        if op == "file":
            if text_sha(ev["text"]) != ev["sha"]:
                raise ValueError(f"event {ev['seq']}: stored text of {path} does not match its hash")
            files[path] = ev["text"]
        elif op == "edit":
            old = files.get(path)
            if old is None:
                raise ValueError(f"event {ev['seq']}: edit to {path}, which has no recorded text")
            pos, delete, ins = ev["pos"], ev["del"], ev["ins"]
            if not (isinstance(pos, int) and isinstance(delete, int) and isinstance(ins, str)) or pos < 0 or delete < 0 or pos + delete > len(old):
                raise ValueError(f"event {ev['seq']}: edit to {path} reaches outside the text")
            new = apply_edit(old, pos, delete, ins)
            if text_sha(new) != ev["sha"]:
                raise ValueError(f"event {ev['seq']}: {path} does not hash to the recorded value after this edit")
            files[path] = new
        elif op == "opaque":
            files[path] = None
        elif op == "gone":
            if path not in files:
                raise ValueError(f"event {ev['seq']}: {path} removed but never recorded")
            del files[path]
        elif op not in ("open", "mark", "close"):
            raise ValueError(f"event {ev['seq']}: unknown operation {op!r}")
        yield ev, files


def summarise(events: list[dict]) -> dict:
    edits = [e for e in events if e["op"] == "edit"]
    added = [e for e in events if e["op"] == "file" and not e.get("base")]
    growth = [len(e["ins"]) - e["del"] for e in edits] + [len(e["text"]) for e in added]
    return {
        "head": events[-1]["hash"],
        "events": len(events),
        "edits": len(edits),
        "chars_in": sum(len(e["ins"]) for e in edits) + sum(len(e["text"]) for e in added),
        "chars_out": sum(e["del"] for e in edits),
        "largest_insert": max(growth, default=0),
        "large_inserts": sum(1 for g in growth if g >= LARGE_INSERT_CHARS),
        "checkpoints": sum(1 for e in events if e["op"] == "mark"),
        "duration_ms": events[-1]["t"],
    }


def verify_events(events: list[dict], finished: bool = True) -> tuple[bool, str, dict | None]:
    """Check the hash chain, the order, and that the edits rebuild every recorded state."""
    try:
        return _verify_events(events, finished)
    except (KeyError, TypeError, ValueError, AttributeError) as ex:
        return False, f"malformed event ({type(ex).__name__}: {ex})", None


def _verify_events(events: list[dict], finished: bool) -> tuple[bool, str, dict | None]:
    if not events:
        return False, "the replay is empty", None
    prev, last_t = ZERO, 0
    for i, ev in enumerate(events):
        if ev.get("seq") != i:
            return False, f"event {i}: numbered {ev.get('seq')}", None
        if ev.get("prev") != prev:
            return False, f"event {i}: does not continue from the event before it", None
        if ev.get("hash") != event_hash(ev):
            return False, f"event {i}: contents do not match its hash", None
        t = ev.get("t")
        if type(t) is not int or t < last_t:
            return False, f"event {i}: time runs backwards", None
        prev, last_t = ev["hash"], t
    first = events[0]
    if first.get("op") != "open" or first.get("v") != VERSION:
        return False, "the first event is not an opening event of a known version", None
    if any(e.get("op") == "open" for e in events[1:]):
        return False, "more than one opening event", None
    closes = [e["seq"] for e in events if e.get("op") == "close"]
    if finished and closes != [len(events) - 1]:
        return False, "the replay was not closed, or continues after its closing event", None
    try:
        for _ in walk(events):
            pass
    except (ValueError, KeyError, TypeError) as ex:
        return False, str(ex), None
    started = parse_utc(first["started_utc"])
    for e in events:
        if e["op"] in ("mark", "close") and abs(parse_utc(e["utc"]) - started - timedelta(milliseconds=e["t"])) > CLOCK_SLACK:
            return False, f"event {e['seq']}: its clock time and its position in the session disagree", None
        b = e.get("beacon") if e["op"] in ("open", "mark") else None
        if b is not None and not (isinstance(b, dict) and type(b.get("round")) is int and isinstance(b.get("randomness"), str)):
            return False, f"event {e['seq']}: malformed random value", None
        if e["op"] == "mark":
            if e.get("stamped") != e["seq"] - 1:
                return False, f"event {e['seq']}: a checkpoint must sign the event directly before it", None
            if not (isinstance(e.get("tokens"), list) and all(isinstance(n, str) and n.isalnum() for n in e["tokens"])):
                return False, f"event {e['seq']}: malformed token list", None
    s = summarise(events)
    return True, f"{s['events']} events, {s['edits']} edits, {s['checkpoints']} checkpoint(s)", s


def verify_file(path: Path) -> tuple[bool, str, dict | None]:
    if not path.exists():
        return False, f"missing replay file: {path.name}", None
    try:
        events = load(path)
    except (ValueError, UnicodeDecodeError) as ex:
        return False, f"{path.name} is not readable: {ex}", None
    ok, msg, summary = verify_events(events)
    return ok, (msg if ok else f"{path.name}: {msg}"), summary


def verify_against_line(line: dict, root: Path = ROOT) -> tuple[bool, str]:
    """A session log line that names a replay must match the file: same last hash, same counts, same start value."""
    ref = line.get("replay")
    if not isinstance(ref, dict) or not isinstance(ref.get("file"), str):
        return False, "malformed replay reference"
    rel = Path(ref["file"])
    if rel.is_absolute() or ".." in rel.parts or not ref["file"].endswith(SUFFIX):
        return False, f"replay reference points outside the ledger: {ref['file']}"
    path = root / rel
    ok, msg, summary = verify_file(path)
    if not ok:
        return False, msg
    claimed = {k: ref.get(k) for k in SUMMARY_KEYS}
    if claimed != summary:
        differ = ", ".join(k for k in SUMMARY_KEYS if claimed[k] != summary[k])
        return False, f"{rel.name} does not match the session log line ({differ})"
    first = load(path)[0]
    if first.get("beacon") != line.get("beacon"):
        return False, f"{rel.name} starts from a different public random value than its session log line"
    if first.get("course") != line.get("course") or rel.name != f"{first.get('session')}{SUFFIX}":
        return False, f"{rel.name} was recorded for a different course or session"
    closed = parse_utc(load(path)[-1]["utc"])
    if abs(parse_utc(line["timestamp_utc"]) - closed) > CLOCK_SLACK:
        return False, f"{rel.name} ended at {closed:%Y-%m-%dT%H:%M:%SZ}, not when its session log line was written"
    return True, msg


def check_checkpoints(path: Path, online: bool = False) -> tuple[list[str], dict]:
    """Check each checkpoint against the outside clocks, and decide whether the replay is pinned.

    Problems (the audit fails): a named token is missing or does not verify for the event it signs, or the
    replay contains a random value that was published after the time the replay claims for it.

    Pinned (reported, never a failure): the opening event and every checkpoint carry a fresh random value,
    every checkpoint carries a verified token dated when the replay says the checkpoint happened, and no
    stretch between the start, the checkpoints and the end is longer than the checkpoint interval. A replay
    recorded offline or on a bad connection is honest and not pinned; one built after the fact cannot be pinned.
    """
    import gym_anchor
    import shutil
    events = load(path)
    name = path.name
    problems: list[str] = []
    gaps: list[str] = []          # reasons the replay is not pinned
    have_openssl = shutil.which("openssl") is not None
    counts = {"checkpoints": 0, "stamped": 0, "tokens_ok": 0, "beacons": 0, "openssl": have_openssl, "pinned": False, "why_not": ""}
    first = events[0]
    started = parse_utc(first["started_utc"])
    interval = timedelta(milliseconds=first.get("checkpoint_ms") or 0)

    def claimed(ev: dict) -> datetime:
        return started + timedelta(milliseconds=ev["t"])

    def check_beacon(ev: dict, at: datetime, what: str) -> None:
        b = ev.get("beacon")
        if not b:
            gaps.append(f"{what} has no random value")
            return
        counts["beacons"] += 1
        born = gym_anchor.round_time(b["round"])
        if born > at + CLOCK_SLACK:
            problems.append(f"{name} {what}: contains a random value first published at {born:%Y-%m-%dT%H:%M:%SZ}, after its claimed time")
        elif born < at - CHECKPOINT_FRESH:
            gaps.append(f"{what} has a random value {(at - born).total_seconds():.0f} s older than its claimed time")
        if online:
            seen = [s for s in (gym_anchor.fetch_round(b["round"], relay) for relay in gym_anchor.DRAND_RELAYS) if s]
            if any(s["randomness"] != b["randomness"] for s in seen):
                problems.append(f"{name} {what}: random value does not match the public one for round {b['round']}")
            elif not seen:
                gaps.append(f"{what}: the public relays could not be reached to confirm its random value")

    check_beacon(first, started, "the opening event")
    if not interval:
        gaps.append("it does not state a checkpoint interval")
    last_at, last_token = started, None
    for ev in events:
        if ev["op"] == "close" and interval and claimed(ev) - last_at > interval + PIN_SLACK:
            gaps.append(f"the last {(claimed(ev) - last_at).total_seconds() / 60:.0f} minutes have no checkpoint")
        if ev["op"] != "mark":
            continue
        counts["checkpoints"] += 1
        what = f"checkpoint at event {ev['seq']}"
        at = claimed(ev)
        if interval and at - last_at > interval + PIN_SLACK:
            gaps.append(f"{(at - last_at).total_seconds() / 60:.0f} minutes pass before the {what}")
        last_at = at
        check_beacon(ev, at, f"the {what}")
        if not ev["tokens"]:
            gaps.append(f"the {what} has no outside timestamp")
            continue
        counts["stamped"] += 1
        signed = events[ev["stamped"]]
        paths = [gym_anchor.ANCHOR_DIR / f"replay_{first['session']}_{ev['stamped']:06d}.{n}.tsr" for n in ev["tokens"]]
        absent = [p.name for p in paths if not p.exists()]
        if absent:
            problems.append(f"{name} {what}: token file missing ({', '.join(absent)})")
            continue
        if not have_openssl:
            continue
        times = [gym_anchor.token_time(p) for p in paths if gym_anchor.token_verifies(p, signed["hash"])]
        times = [t for t in times if t]
        if not times:
            problems.append(f"{name} {what}: no timestamp token verifies for the event it signs")
            continue
        counts["tokens_ok"] += 1
        got = min(times)
        # A token cannot be wrong about when it was made, so a disagreement means this machine's clock was off
        # or the times in the replay were invented. Either way the stretch is not pinned.
        if abs(got - at) > PIN_SLACK or (last_token and got < last_token):
            gaps.append(f"the {what} claims {at:%H:%M:%SZ} but its token is dated {got:%Y-%m-%dT%H:%M:%SZ}")
        last_token = got
    if not have_openssl and counts["stamped"]:
        gaps.append("openssl is not installed, so the tokens were not checked")
    counts["pinned"] = not gaps and not problems
    counts["why_not"] = gaps[0] if gaps else ""
    return problems, counts


def referenced(chain_path: Path | None = None) -> dict[str, dict]:
    """Replay file name -> the session log line that names it."""
    chain_path = chain_path or ROOT / "ledger" / "chain.jsonl"
    out: dict[str, dict] = {}
    if chain_path.exists():
        for ln in chain_path.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                line = json.loads(ln)
                if isinstance(line.get("replay"), dict):
                    out[Path(str(line["replay"].get("file", ""))).name] = line
    return out


def check_all(online: bool = False) -> tuple[list[str], dict]:
    """Every replay named in the session log: file intact (checked by verify_chain) and checkpoints honest."""
    problems: list[str] = []
    total = {"replays": 0, "pinned": 0, "checkpoints": 0, "stamped": 0, "tokens_ok": 0, "beacons": 0, "openssl": True, "unreferenced": 0, "not_pinned": []}
    named = referenced()
    for fname in sorted(named):
        path = SESSIONS_DIR / fname
        ok, msg, _ = verify_file(path)
        if not ok:
            problems.append(msg)
            continue
        p, c = check_checkpoints(path, online)
        problems += p
        total["replays"] += 1
        import gym_anchor
        if c["pinned"] and not gym_anchor.is_anchored("chain", named[fname]):
            c["pinned"], c["why_not"] = False, "its session log line has no outside timestamp, so its end is not pinned"
        total["pinned"] += 1 if c["pinned"] else 0
        if not c["pinned"]:
            total["not_pinned"].append(f"{fname}: {c['why_not']}")
        for k in ("checkpoints", "stamped", "tokens_ok", "beacons"):
            total[k] += c[k]
        total["openssl"] = total["openssl"] and c["openssl"]
    if SESSIONS_DIR.exists():
        total["unreferenced"] = sum(1 for p in SESSIONS_DIR.glob(f"*{SUFFIX}") if p.name not in named)
    return problems, total


def describe(total: dict) -> str:
    if not total["replays"]:
        return "none recorded yet"
    note = "" if total["openssl"] else " (openssl not found, tokens not checked)"
    extra = f"; {total['unreferenced']} file(s) not named by the session log are ignored" if total["unreferenced"] else ""
    return (f"{total['replays']} replay(s) rebuild to their recorded states; {total['pinned']} pinned to outside clocks from start to end; "
            f"{total['tokens_ok']} of {total['checkpoints']} checkpoint(s) carry a verified outside timestamp{note}{extra}")


# ----------------------------------------------------------------------------- command line

def _clock(ms: int) -> str:
    s = ms // 1000
    return f"{s // 3600:d}:{s % 3600 // 60:02d}:{s % 60:02d}"


def _snip(text: str, width: int = 60) -> str:
    one = text.replace("\n", "\\n").replace("\t", "\\t")
    return one if len(one) <= width else one[: width - 3] + "..."


def cmd_verify(args: argparse.Namespace) -> None:
    if args.session:
        bad = False
        for s in args.session:
            path = replay_path(s)
            ok, msg, _ = verify_file(path)
            problems, c = ([], None) if not ok else check_checkpoints(path, args.online)
            pin = "" if not c else ", pinned to outside clocks" if c["pinned"] else f", NOT pinned ({c['why_not']})"
            print(f"[replay] {path.name}: {msg + pin if ok else 'FAILED: ' + msg}")
            for p in problems:
                print(f"  - {p}", file=sys.stderr)
            bad = bad or not ok or bool(problems)
        sys.exit(1 if bad else 0)
    problems, total = check_all(args.online)
    print(f"[replays] {describe(total)}")
    for line in total["not_pinned"]:
        print(f"  not pinned: {line}")
    for p in problems:
        print(f"  - {p}", file=sys.stderr)
    sys.exit(1 if problems else 0)


def cmd_stats(args: argparse.Namespace) -> None:
    path = replay_path(args.session)
    ok, msg, s = verify_file(path)
    if not ok:
        raise SystemExit(f"FAILED: {msg}")
    events = load(path)
    first = events[0]
    print(f"{first['session']}  course {first['course']}  started {first['started_utc']}  length {_clock(s['duration_ms'])}")
    print(f"last hash {s['head']}")
    print(f"{s['edits']} edits: {s['chars_in']} characters written, {s['chars_out']} removed "
          f"({s['chars_out'] / max(s['chars_in'], 1):.0%} revised), largest single growth {s['largest_insert']}, "
          f"{s['large_inserts']} marked for review, {s['checkpoints']} checkpoint(s)")
    final = {}
    for _, files in walk(events):
        final = files
    for label, text in sorted(final.items()):
        print(f"  {label}: " + ("stored by hash only" if text is None else f"{len(text)} characters, {text.count(chr(10))} lines at the end"))
    per_min: dict[int, list[int]] = {}
    for e in events:
        if e["op"] == "edit":
            slot = per_min.setdefault(e["t"] // 60000, [0, 0])
            slot[0] += len(e["ins"])
            slot[1] += e["del"]
    if per_min:
        peak = max(v[0] + v[1] for v in per_min.values()) or 1
        print("\nminute   written removed")
        for m in range(0, max(per_min) + 1):
            w, r = per_min.get(m, [0, 0])
            print(f"{m:>6}   {w:>7} {r:>7}  {'#' * round(30 * (w + r) / peak)}")


def cmd_log(args: argparse.Namespace) -> None:
    path = replay_path(args.session)
    for e in load(path):
        op = e["op"]
        if op == "edit":
            flag = "  REVIEW" if len(e["ins"]) - e["del"] >= LARGE_INSERT_CHARS else ""
            detail = f"{e['path']} @{e['pos']} -{e['del']} +{len(e['ins'])} {_snip(e['ins'])!r}{flag}"
        elif op == "file":
            detail = f"{e['path']} ({len(e['text'])} characters{', present at the start' if e.get('base') else ', new'})"
        elif op == "mark":
            detail = f"signs event {e['stamped']}, token: {', '.join(e['tokens']) or 'none'}, random value: {'round ' + str(e['beacon']['round']) if e.get('beacon') else 'none'}"
        elif op == "open":
            detail = f"{e['session']} {e['course']} {e['started_utc']}"
        else:
            detail = e.get("path", e.get("utc", ""))
        print(f"{e['seq']:>6} {_clock(e['t'])} {op:<6} {detail}")


def cmd_export(args: argparse.Namespace) -> None:
    path = replay_path(args.session)
    ok, msg, _ = verify_file(path)
    if not ok:
        raise SystemExit(f"FAILED: {msg}")
    files: dict[str, str | None] = {}
    for _, files in walk(load(path), upto=args.at):
        pass
    out = Path(args.out).resolve()
    for label, text in files.items():
        dest = (out / label).resolve()
        if out not in dest.parents:
            raise SystemExit(f"refusing to write outside {out}: {label}")
        if text is None:
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(text.encode("utf-8"))
        print(f"{dest}  sha256 {text_sha(text)}")


def main() -> None:
    ap = argparse.ArgumentParser(description="Check, inspect and rebuild edit replays")
    sub = ap.add_subparsers(dest="cmd", required=True)
    v = sub.add_parser("verify", help="Check every replay named in the session log, or the ones given")
    v.add_argument("session", nargs="*")
    v.add_argument("--online", action="store_true", help="Also re-fetch each random value from the public relays")
    for name, text in (("stats", "Counts and a per-minute activity table"), ("log", "One line per event")):
        p = sub.add_parser(name, help=text)
        p.add_argument("session")
    e = sub.add_parser("export", help="Rebuild the watched files as they were at the end, or after event --at")
    e.add_argument("session")
    e.add_argument("--out", required=True)
    e.add_argument("--at", type=int, default=None, help="Stop after this event number")
    args = ap.parse_args()
    {"verify": cmd_verify, "stats": cmd_stats, "log": cmd_log, "export": cmd_export}[args.cmd](args)


if __name__ == "__main__":
    main()
