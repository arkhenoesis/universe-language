"""Read, write and check the files of the programme. Standard library only (Python 3.9+)."""

import hashlib
import json
import os
import re
from pathlib import Path

ROOT = Path(os.environ.get("CROWD_ROOT") or Path(__file__).resolve().parents[1])
ALPHABET = "abcdefghjkmnpqrstuvwxyz23456789"

TYPES = ("argument", "measurement", "simulation", "synthesis", "conjecture")
RESULTS = ("positive", "negative", "undecided")
CHECKS = ("attack", "rebuild", "new-data", "proof", "expert")
OUTCOMES = ("holds", "objects", "undecided")
VERDICTS = ("admit", "question", "hold", "decline")
RULINGS = ("uphold", "dismiss", "trap", "wrong")
QUESTION_STATUS = ("open", "partial", "waiting", "answered", "closed")
FINDING_SECTIONS = ("Statement", "Scope", "Why", "Known before", "Against it")
CHECK_SECTIONS = ("What I did", "What I found", "What I did not check")
LINKS = {"depends": "clm", "corrects": "clm", "related": "clm", "same_as": "clm", "contradicts": "clm", "answers": "qst", "assumes": "asm"}

LINE_ID = re.compile(r"(?!(?:agents?|claude|gemini|skills?|copilot|cursor|instructions)$)[a-z][a-z0-9-]{2,39}")
SLUG = re.compile(r"[a-z0-9][a-z0-9-]{0,59}")
ANY_ID = re.compile(r"\b(?:clm|qst|asm|fnd|chk|dec)-[a-z0-9]{8}\b")
SHA = re.compile(r"[0-9a-f]{40}")
PERSON = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}")

# Names that programs and AI agents load by themselves. Never accepted from outside. The list is replaceable practice.
PRACTICE = json.loads((ROOT / "practice/settings.json").read_text(encoding="utf-8"))
AUTOLOAD = re.compile("|".join(PRACTICE["names_never_accepted"]), re.IGNORECASE)
# Signs a reader cannot see but a model can: direction overrides, tag letters, spaces of no width. Joiners stay; some scripts need them.
HIDDEN = re.compile("[\u200b\u202a-\u202e\u2060-\u2069\ufeff\ud800-\udfff\U000e0000-\U000e01ef]|[\u200c-\u200f\u00ad\u180e\u3164\ufe00-\ufe0f]{3,}")
CONTROL = re.compile(r"[\x00-\x08\x0b-\x1f\x7f-\x9f]")


class Problem(Exception):
    """A rule is broken. The message says what to repair."""


def need(ok, message):
    if not ok:
        raise Problem(message)


def new_id(kind, *parts):
    """The same content always gets the same ID, so nobody has to ask for a number."""
    n = int.from_bytes(hashlib.sha256("\0".join(parts).encode()).digest()[:12], "big")
    out = ""
    for _ in range(8):
        n, r = divmod(n, len(ALPHABET))
        out += ALPHABET[r]
    return f"{kind}-{out}"


def digest(data):
    return hashlib.sha256(data if isinstance(data, bytes) else data.encode()).hexdigest()


def parse(text, name="file"):
    """A head between two --- lines, one `name: JSON` per line, then free text."""
    text = text.replace("\r\n", "\n").lstrip("\ufeff")
    need(text.startswith("---\n"), f"{name}: must start with a --- line")
    head, mark, body = text[4:].partition("\n---\n")
    need(mark and len(head) <= 50_000, f"{name}: the head needs a closing --- line and at most 50,000 signs")
    meta = {}
    for line in head.split("\n"):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        key, colon, value = line.partition(":")
        key, value = key.strip(), value.strip()
        need(colon and re.fullmatch(r"[a-z_]{1,40}", key), f"{name}: cannot read the head line {line[:60]!r}")
        need(key not in meta, f"{name}: {key} is given twice")
        try:
            meta[key] = json.loads(value, parse_constant=lambda x: need(False, f"{name}: {x} is no value"))
        except (ValueError, RecursionError):
            like = {"y": "true", "t": "true", "n": "false", "f": "false"}.get(value[:1].lower(), "null") if key == "ready" or not value else '"argument"' if key == "type" else json.dumps(value.strip("'\""), ensure_ascii=False)
            raise Problem(f"{name}: the value of {key} must be JSON, for example {key}: {like[:80]}") from None
        # Tested after decoding, because JSON can write any sign as \\u....
        need(not any(HIDDEN.search(x) or CONTROL.search(x) for x in texts(meta[key])), f"{name}: {key} contains signs that a reader cannot see")
    return meta, body.strip()


def texts(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, (list, dict)):
        for x in value:
            yield from texts(x)
            if isinstance(value, dict):
                yield from texts(value[x])


def hidden(text):
    """A mark at the very start of a file is harmless; some editors write it."""
    return HIDDEN.search(text[1:] if text.startswith("\ufeff") else text)


def render(meta, body):
    head = "\n".join(f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in meta.items())
    return f"---\n{head}\n---\n\n{body.strip()}\n"


def section(body, title):
    """Text under a heading, without the hints in <!-- -->."""
    out, inside = [], False
    for line in body.split("\n"):
        if line.startswith("## "):
            inside = line[3:].strip() == title
        elif inside:
            out.append(line)
    text, out, at = "\n".join(out), [], 0
    while (a := text.find("<!--", at)) >= 0 and (b := text.find("-->", a)) >= 0:
        out.append(text[at:a])
        at = b + 3
    return ("".join(out) + text[at:]).strip()


def filled(value, least=8):
    return isinstance(value, str) and len(value.strip()) >= least


def is_list(value, most=100):
    return isinstance(value, list) and len(value) <= most and all(isinstance(x, str) and len(x) <= 1000 for x in value)


def safe_path(path):
    p = Path(path)
    need(
        path and not re.search(r'[\\<>:"|?*`]|(^|/)(con|prn|aux|nul|com\d|lpt\d)(\.|/|$)|[. ](/|$)', path, re.IGNORECASE) and not CONTROL.search(path) and not HIDDEN.search(path) and not p.is_absolute()
        and ".." not in p.parts and str(p) == path and len(path.encode()) <= 200,
        f"unsafe path {path[:80]!r}",
    )
    return path


def work_faults(work):
    """Who or what did the work. Open for whatever will matter later; `unknown` is a normal answer."""
    if not (isinstance(work, list) and 1 <= len(work) <= 20 and all(isinstance(w, dict) for w in work)):
        yield 'work needs a list with at least one entry, for example [{"part": "all", "model": "none"}] (no AI) or [{"part": "all", "model": "unknown"}]'
        return
    for w in work:
        if len(w) > 12 or not all(re.fullmatch(r"[a-z_]{1,30}", k) and isinstance(v, str) and 0 < len(v) <= 100 and not CONTROL.search(v) for k, v in w.items()):
            yield "each work entry takes up to 12 short names with short texts"


def line_faults(meta):
    if not LINE_ID.fullmatch(str(meta.get("id", ""))):
        yield "id needs 3 to 40 small letters, digits or -, starting with a letter"
    for key in ("title", "question"):
        if not filled(meta.get(key), 5) or len(meta[key]) > 500:
            yield f"give a {key}"
    stance = meta.get("stance")
    if not isinstance(stance, dict) or not is_list(stance.get("assumes", []), 20):
        yield 'stance needs the form {"assumes": ["one sentence each"], "scope": "", "leaves_out": ""}'
        return
    for a in stance.get("assumes", []):
        if not ANY_ID.fullmatch(a) and not filled(a):
            yield f"the assumption {a[:40]!r} must be a full sentence"
    if not all(isinstance(stance.get(k, ""), str) and len(stance.get(k, "")) <= 2000 for k in ("scope", "leaves_out")):
        yield "scope and leaves_out in stance are texts"


FINDING_FIELDS = {"title", "type", "result", "ready", "evidence", "plan", "work", *LINKS}
CHECK_FIELDS = {"claim", "saw", "kind", "outcome", "ready", "drops", "evidence", "plan", "work"}


def common_faults(meta, body, fields):
    extra = sorted(k for k in set(meta) - fields if not k.startswith("x_"))
    if extra:
        yield f"unknown field {', '.join(extra)}; begin a field of your own with x_"
    if type(meta.get("ready")) is not bool:
        yield "ready must be true or false"
    if len(body) > 100_000:
        yield "more than 100,000 signs; put the long parts into evidence"
    if not is_list(meta.get("evidence", [])):
        yield "evidence must be a list of texts"
        return
    names = [str(x).lower() for x in meta.get("evidence", [])]
    if len(set(names)) < len(names):
        yield "evidence names a file twice"
    for path in [*meta.get("evidence", []), *([meta["plan"]] if meta.get("plan") else [])]:
        try:
            safe_path(path)
            if AUTOLOAD.search(path):
                yield f"evidence may not contain {path}, because programs or agents load such names by themselves; rename it"
        except (Problem, TypeError) as e:
            yield str(e)
    yield from work_faults(meta.get("work"))


def finding_faults(meta, body):
    if not filled(meta.get("title"), 3) or len(meta["title"]) > 200:
        yield "give a title of at most 200 signs"
    if meta.get("type") not in TYPES:
        yield "type must be one of " + ", ".join(TYPES)
    if meta.get("result") not in RESULTS:
        yield "result must be one of " + ", ".join(RESULTS)
    yield from common_faults(meta, body, FINDING_FIELDS)
    lists = [k for k in LINKS if k in meta and not is_list(meta[k])]
    if lists:
        yield ", ".join(lists) + ": must be lists of texts"
        return
    for key, kind in LINKS.items():
        for x in meta.get(key, []):
            if key == "assumes":
                if not ANY_ID.fullmatch(x) and not filled(x):
                    yield f"the assumption {x[:40]!r} must be a full sentence"
            elif not (ANY_ID.fullmatch(x) and x.startswith(kind)):
                yield f"{key} takes {kind}- numbers of the main branch, not {x[:40]!r}"
    if len(meta.get("assumes", [])) > 20:
        yield "more than 20 assumptions; say the few that matter"
    if meta.get("ready"):
        yield from section_faults(body, FINDING_SECTIONS)
        if meta.get("type") in ("measurement", "simulation") and not meta.get("evidence"):
            yield "a measurement or simulation needs evidence: the program, its output, or a file that says where the data are"
        if len(section(body, "Statement")) > 900:
            yield "the statement is longer than 900 signs; one finding, one claim"


def check_faults(meta, body):
    target = str(meta.get("claim", ""))
    line, _, slug = target.partition("/")
    if not (ANY_ID.fullmatch(target) and target.startswith(("clm", "chk")) or LINE_ID.fullmatch(line) and SLUG.fullmatch(slug)):
        yield "claim must be a clm- number, the chk- number of an objection, or line-name/finding-name for a finding that waits to be read"
    elif "/" in target and meta.get("ready") and meta.get("outcome") != "objects" and not re.fullmatch(r"[0-9a-f]{64}", str(meta.get("saw", ""))):
        yield "saw must be the SHA-256 of the finding you looked at; crowd.py check ... --file PATH writes it"
    if meta.get("kind") not in CHECKS:
        yield "kind must be one of " + ", ".join(CHECKS)
    if meta.get("outcome") not in OUTCOMES:
        yield "outcome must be one of " + ", ".join(OUTCOMES)
    yield from common_faults(meta, body, CHECK_FIELDS)
    if not is_list(meta.get("drops", [])):
        yield "drops must be a list of texts"
    if meta.get("drops") and meta.get("kind") not in ("rebuild", "proof"):
        yield "only a rebuild or a proof can show that an assumption is not needed"
    if meta.get("ready"):
        if meta.get("kind") in ("new-data", "proof") and not meta.get("evidence"):
            yield "new data and proofs need evidence: a file with them, or one that says where they are"
        yield from section_faults(body, CHECK_SECTIONS)


def section_faults(body, titles):
    for title in titles:
        if not filled(section(body, title)):
            yield f"write something under '## {title}' (not inside the <!-- hint -->)"


def ensure(faults, name):
    faults = list(faults)
    need(not faults, f"{name}: " + "; ".join(faults))


class Store:
    """Everything on the main branch, loaded and cross-checked."""

    def __init__(self, root=ROOT):
        self.root = Path(root)
        self.config = json.loads((self.root / "programme.json").read_text(encoding="utf-8"))
        self.practice = json.loads((self.root / "practice/settings.json").read_text(encoding="utf-8"))
        self.themes = self.config["themes"]
        self.claims = self._load("knowledge/claims/*/clm-*.md")
        self.questions = self._load("knowledge/questions/*/qst-*.md")
        self.assumptions = self._load("knowledge/assumptions/asm-*.md")
        self.lines = self._load("record/lines/*.md")
        self.decisions = self._load("record/decisions/*/dec-*.md")
        # Findings and checks are kept word for word. What the main branch adds stands in the decision.
        self.findings, self.checks = {}, {}
        for d in self.decisions.values():
            for x in d.get("makes", []):
                folder, name = {"fnd": ("findings", "finding.md"), "chk": ("checks", "check.md")}.get(x[:3], (None, None))
                if folder:
                    path = self.root / "record" / folder / x / name
                    need(path.exists(), f"{d['file']}: {x} is missing")
                    need(digest(path.read_bytes()) == d["source"]["file_sha256"], f"{x}: not the same as when it was admitted")
                    meta, body = parse(path.read_text(encoding="utf-8"), x)
                    added = {"id": x, "body": body, "file": str(path.relative_to(self.root)), "line": d["source"]["line"],
                             "source": d["source"], "since": d["date"], "decision": d["id"]}
                    if folder == "checks":
                        added.update(claim=d["target"], believes=d.get("believes", []), drops=d.get("drops", []), kinds=d["kinds"])
                    (self.findings if folder == "findings" else self.checks)[x] = {**meta, **added}

    def _load(self, pattern):
        out = {}
        for path in sorted(self.root.glob(pattern)):
            name = str(path.relative_to(self.root))
            meta, body = parse(path.read_text(encoding="utf-8"), name)
            need(meta.get("id") == path.stem and path.stem not in out, f"{name}: the id must be the file name, and used once")
            out[path.stem] = {**meta, "body": body, "file": name}
        return out

    def person(self, line):
        """Compared without regard to capitals, as GitHub does."""
        return str(self.lines[line].get("person", "")).lower() if line in self.lines else ""

    def kinds(self, work):
        """Which kinds of mind took part: `human`, the maker of a model written as maker/name, or `unknown`.
        There is no list of models here. One that nobody knows today works tomorrow. The answer is written down when
        something is admitted, so a later change of this practice never acts backwards."""
        out = set()
        for w in work or [{}]:
            model = str(w.get("model") or "").lower().strip()
            maker = re.sub(r"[^a-z0-9]", "", model.partition("/")[0]) if "/" in model else ""
            out.add("human" if model in ("none", "human") else self.practice["same_maker"].get(maker, maker) or "unknown")
        return sorted(out)

    def validate(self):
        known = {**self.claims, **self.questions, **self.assumptions}
        everything = {**known, **self.findings, **self.checks, **self.decisions}
        need(self.config.get("mode") in ("paused", "shadow", "autonomous"), "programme.json: mode must be paused, shadow or autonomous")
        need(is_list(self.config.get("focus", [])), "programme.json: focus must be a list of texts")
        lost = [x for x in self.config.get("focus", []) if x not in {*self.themes, *self.claims, *self.questions}]
        need(not lost, f"programme.json: focus names something unknown: {', '.join(map(str, lost))}")
        for x in self.lines.values():
            need(LINE_ID.fullmatch(x["id"]) and PERSON.fullmatch(str(x.get("person", ""))), f"{x['file']}: id or person is wrong")
        for item in [*self.claims.values(), *self.questions.values()]:
            need(item.get("theme") in self.themes and item["file"].split("/")[2] == item["theme"], f"{item['file']}: theme and folder differ")
            need(item.get("line") in self.lines, f"{item['file']}: unknown line")
        for q in self.questions.values():
            need(q.get("status") in QUESTION_STATUS, f"{q['file']}: wrong status")
        for a in self.assumptions.values():
            need(a.get("same_as") is None or a["same_as"] in self.assumptions, f"{a['file']}: same_as does not exist")
        listed = self.root / "record/legacy_ids.tsv"
        makes = [x for d in self.decisions.values() for x in d.get("makes", []) if x[:4] in ("clm-", "chk-", "fnd-")]
        need(len(makes) == len(set(makes)), "two decisions say they made the same thing")
        seals = {x: y for d in self.decisions.values() for x, y in d.get("seals", {}).items() if x in d.get("makes", [])}
        seals.update({x[1]: x[2] for x in (l.split("\t") for l in listed.read_text(encoding="utf-8").splitlines()[1:]) if x[2:]} if listed.exists() else {})
        gone = sorted(x for x in set(seals) - set(self.claims) if x.startswith("clm"))
        need(not gone, f"claims are missing: {', '.join(gone[:5])}")
        made = {x: d for d in self.decisions.values() for x in d.get("makes", [])}
        for c in self.claims.values():
            n = c["file"]
            need(c.get("type") in TYPES and c.get("result") in RESULTS, f"{n}: wrong type or result")
            need(filled(section(c["body"], "Statement")) and filled(section(c["body"], "Scope")), f"{n}: statement or scope is missing")
            ensure(work_faults(c.get("work")), n)
            need(is_list(c.get("kinds")) and c["kinds"], f"{n}: kinds is missing")
            need(digest((self.root / n).read_bytes()) == seals.get(c["id"]), f"{n}: not the same as when it was admitted; claims are corrected by newer ones, never changed")
            for key, kind in LINKS.items():
                need(is_list(c.get(key, [])), f"{n}: {key} must be a list")
                for x in c.get(key, []):
                    need(x in known and x.startswith(kind) and x != c["id"], f"{n}: {key} points to {x}, which does not exist")
            need(c.get("legacy") or c["id"] in made and c.get("finding") in self.findings, f"{n}: no decision or no finding behind this claim")
        for key in ("depends", "corrects"):
            self._no_circles(key)
        for k in self.checks.values():
            need(k["claim"] in self.claims or self.checks.get(k["claim"], {}).get("outcome") == "objects", f"{k['file']}: {k['claim']} is no claim and no objection")
        for d in self.decisions.values():
            n = d["file"]
            ruling = d.get("kind") == "ruling"
            need(d.get("verdict") in (RULINGS if ruling else VERDICTS), f"{n}: wrong verdict")
            need(re.fullmatch(r"\d{4}-\d\d-\d\d", str(d.get("date"))), f"{n}: wrong date")
            need(filled(section(d["body"], "Reason")), f"{n}: a decision needs a reason")
            for x in [*d.get("makes", []), *([d["about"]] if ruling else [])]:
                need(x in everything, f"{n}: {x} does not exist")
        for folder, have in (("findings", self.findings), ("checks", self.checks)):
            for p in (self.root / "record" / folder).glob("*/"):
                need(not p.is_dir() or p.name in have, f"record/{folder}/{p.name}: no decision admitted this")
        self._pages(everything)
        need(self.config.get("while_private") is True or not (self.root / "lines").exists(), "lines/ belongs in your fork, never on the main branch of the programme")

    def by_hand(self):
        return [p for p in [self.root / "knowledge/UNDERSTANDING.md", *sorted((self.root / "knowledge/themes").glob("*.md"))] if p.exists()]

    def cited(self):
        """Which overview pages rest on which claims."""
        out = {}
        for path in self.by_hand():
            for x in sorted(set(ANY_ID.findall(path.read_text(encoding="utf-8")))):
                if x in self.claims:
                    out.setdefault(x, []).append(path.name)
        return out

    def _pages(self, everything):
        """Pages written by hand point only to things that exist."""
        for path in [*self.root.glob("*.md"), *self.root.glob("docs/*.md"), *self.root.glob("practice/*.md"), *self.by_hand()]:
            text, name = path.read_text(encoding="utf-8"), path.relative_to(self.root)
            for target in re.findall(r"\]\(([^)#\s]+)", text):
                need("://" in target or (path.parent / target).exists(), f"{name}: broken link {target}")
            for x in set(ANY_ID.findall(text)) if path in self.by_hand() else ():
                need(x in everything, f"{name}: {x} does not exist")

    def _no_circles(self, key):
        state = {}
        for start in self.claims:
            stack = [] if state.get(start) else [(start, iter(self.claims[start].get(key, [])))]
            state.setdefault(start, 1)
            while stack:
                node, rest = stack[-1]
                nxt = next(rest, None)
                if nxt is None:
                    state[node] = 2
                    stack.pop()
                elif state.get(nxt) == 1:
                    raise Problem(f"{node} and {nxt} lead back to each other ({key})")
                elif not state.get(nxt):
                    state[nxt] = 1
                    stack.append((nxt, iter(self.claims[nxt].get(key, []))))
