#!/usr/bin/env python3
"""S-0020: draw the pages and build the packets. Reads only; writes only into --out (keep it OUTSIDE the repository).

  draw.py pool    --repo R --records F                      count the pages, show nobody any text
  draw.py bases   --repo R --records F --seed N             24 other claims in order; the maker uses the first 12 that fit
  draw.py packets --repo R --records F --seed N --controls controls.json --out OUT
  draw.py cold    --repo R --records F --seed N --out OUT   12 core pages without a "false" hit, for the cold reader

F is the folder with the founding records. controls.json, by the maker:
  {"clm-...": {"kind": "...", "false_conclusion": "...", "record_quote": "...",
               "repaired": {"title": "", "statement": "", "scope": ""}, "cut": {the same three}}}
"""
import argparse, glob, hashlib, html, json, os, random, re, sys

SEEN_CORE = ["clm-qd9bwk8k", "clm-s862emys", "clm-24ewwq7j", "clm-mkm5h8km"]     # read in S-0018 and S-0019
SEEN_OTHER = ["clm-kmm94wtp", "clm-zheqcecr"]
READ_BEFORE = ["clm-qcrehaua", "clm-jx7gb7zv", "clm-kbnqrq8x", "clm-y2rt84xs", "clm-pfvcqbwy",   # S-0019
               "clm-x2ms3jw6", "clm-r7c44gr7", "clm-axnuecvm", "clm-g5an6782"]                   # tests of the form
READERS, CONTROLS, COLD, TOO_LONG = 8, 12, 12, 40000
SMALL = ("measurement", "simulation")


def load(repo, records):
    claims = {}
    for path in glob.glob(os.path.join(repo, "knowledge/claims/*/*.md")):
        _, head, body = open(path, encoding="utf-8").read().split("---", 2)
        field = lambda k: json.loads(re.search(rf"^{k}: (.*)$", head, re.M)[1])
        part = lambda k: html.unescape(re.search(rf"^## {k}\n(.*?)(?=^## |\Z)", body, re.M | re.S)[1].strip())
        source = field("source") or {}
        file = os.path.join(records, source.get("path", ""))
        raw = open(file, "rb").read() if os.path.isfile(file) else b""
        claims[field("id")] = dict(
            id=field("id"), core=field("core"), type=field("type"), legacy=field("legacy"), assumes=field("assumes"),
            title=html.unescape(re.search(r"^# (.*)$", body, re.M)[1]), statement=part("Statement"), scope=part("Scope"),
            path=source.get("path"), file=file, size=len(raw),
            good=bool(raw) and hashlib.sha256(raw).hexdigest() == source.get("sha256"))
    return claims


def pool(claims):
    core = [c for c in claims.values() if c["core"]]
    usable = [c for c in core if c["good"] and c["size"] <= TOO_LONG]
    return core, sorted(c["id"] for c in usable if c["id"] not in SEEN_CORE)


def bases(claims, seed):
    core_files = {c["path"] for c in claims.values() if c["core"]}
    skip = {claims[i]["path"] for i in SEEN_OTHER + READ_BEFORE} | core_files
    free = sorted(i for i, c in claims.items() if c["good"] and c["path"] not in skip and c["size"] <= 20000)
    random.Random(f"bases-{seed}").shuffle(free)
    small, other, used = [], [], set()
    for i in free:                                    # one claim for each record; 1 of 3 a measurement, as among the core
        c, box = claims[i], small if claims[i]["type"] in SMALL else other
        if c["path"] not in used and len(box) < (8 if box is small else 16):
            box.append(i); used.add(c["path"])
    return [x for k in range(8) for x in (other[2 * k], small[k], other[2 * k + 1])]


def page(repo, c, text=None):
    t = text or c
    out = [f"TITLE: {t['title']}", f"KIND: {c['type']}", f"STATEMENT: {t['statement']}", f"SCOPE: {t['scope']}"]
    for a in c["assumes"]:
        body = open(os.path.join(repo, f"knowledge/assumptions/{a}.md"), encoding="utf-8").read()
        out.append("ASSUMPTION: " + re.search(r"^# (.*)$", body, re.M)[1])
    return "\n\n".join(out + [f"(The record calls this claim {c['legacy']}.)"]) + "\n"


def words(t):
    return len((t["statement"] + " " + t["scope"]).split())


def check_controls(claims, controls):
    lengths = [words(c) for c in claims.values() if c["core"]]
    bad = [] if len(controls) == CONTROLS else [f"{len(controls)} controls, {CONTROLS} are needed"]
    squeeze = lambda s: re.sub(r"\s+", " ", s)
    for i, k in controls.items():
        a, b = words(k["repaired"]), words(k["cut"])
        if not min(lengths) <= min(a, b) <= max(a, b) <= max(lengths): bad.append(f"{i}: {a} and {b} words, core pages have {min(lengths)} to {max(lengths)}")
        if abs(a - b) > 12: bad.append(f"{i}: the two forms differ by {abs(a - b)} words, at most 12")
        if squeeze(k["record_quote"]) not in squeeze(open(claims[i]["file"], encoding="utf-8").read()): bad.append(f"{i}: quote not in the record")
    return bad


def packets(a, claims):
    controls = json.load(open(a.controls, encoding="utf-8"))
    bad = check_controls(claims, controls)
    if bad: sys.exit("controls not good:\n" + "\n".join(bad))
    rng = random.Random(f"packets-{a.seed}")
    hands = [[] for _ in range(READERS)]
    names = sorted(controls); rng.shuffle(names)
    for n, i in enumerate(names):                     # the two forms of one claim never go to the same reader
        hands[n % READERS].append((i, "cut")); hands[(n + READERS // 2) % READERS].append((i, "repaired"))
    rest = [(i, "seen") for i in SEEN_CORE + SEEN_OTHER]; rng.shuffle(rest)
    core = [(i, "core") for i in pool(claims)[1]]; rng.shuffle(core)
    for item in rest + core: min(hands, key=len).append(item)
    rng.shuffle(hands)
    key = {}
    for r, hand in enumerate(hands, 1):
        rng.shuffle(hand)
        folder = os.path.join(a.out, "readers", f"reader{r}"); os.makedirs(folder)
        for n, (i, sort) in enumerate(hand, 1):
            name, c = f"{r}-{n:02d}", claims[i]
            open(f"{folder}/{name}-page.txt", "w", encoding="utf-8").write(page(a.repo, c, controls[i][sort] if sort in ("cut", "repaired") else None))
            open(f"{folder}/{name}-record.txt", "w", encoding="utf-8").write(open(c["file"], encoding="utf-8").read())
            key[name] = {"claim": i, "sort": sort}
    os.makedirs(os.path.join(a.out, "key"))
    text = json.dumps(key, indent=1, sort_keys=True)
    open(os.path.join(a.out, "key", "key.json"), "w").write(text)
    print("items for each reader:", [len(h) for h in hands], " in all:", len(key))
    print("SHA-256 of the key, for the locked plan:", hashlib.sha256(text.encode()).hexdigest())


def cold(a):
    key = json.load(open(os.path.join(a.out, "key", "key.json")))
    free = []
    for name, k in sorted(key.items()):
        answer = json.load(open(os.path.join(a.out, "answers", f"{name}.json"), encoding="utf-8"))
        if k["sort"] == "core" and not any(h["grade"] == "false" for h in answer["hits"]): free.append(name)
    print("core pages without a 'false' hit:", len(free))
    print("for the cold reader:", sorted(random.Random(f"cold-{a.seed}").sample(free, min(COLD, len(free)))))


p = argparse.ArgumentParser()
p.add_argument("do", choices=["pool", "bases", "packets", "cold"])
for o in ("--repo", "--records", "--seed", "--controls", "--out"): p.add_argument(o)
a = p.parse_args()
if a.do == "cold": cold(a); sys.exit()
claims = load(a.repo, a.records)
if a.do == "pool":
    core, ready = pool(claims)
    print("core pages:", len(core), " seen before:", len(SEEN_CORE), " to be counted:", len(ready))
    print("left out:", [(c["id"], "record too long" if c["good"] else "no record") for c in core if not c["good"] or c["size"] > TOO_LONG])
    print("their records together:", sum(claims[i]["size"] for i in ready), "bytes")
elif a.do == "bases": print("\n".join(f"{n:2d} {i} {claims[i]['type']}" for n, i in enumerate(bases(claims, a.seed), 1)))
else:
    if os.path.abspath(a.out).startswith(os.path.abspath(a.repo)): sys.exit("--out must lie outside the repository")
    packets(a, claims)
