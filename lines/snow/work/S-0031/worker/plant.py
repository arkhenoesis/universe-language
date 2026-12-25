"""S-0031: plant one fault in each of 20 clean claim pages, by rule, and make the packets. No reader is run here.
THE RULE. Pool: the 65 core pages of S-0020, less every page on which a reader of S-0020 to S-0023 marked anything,
less every page in repairs.md, less every page with a pair that stands in S-0027. No page is chosen or left out by hand.
A fault: ONE condition is taken away, nothing is added. A condition is
  (scope) one part of the scope between full stops or semicolons (or commas, if the scope is a single part), or
  (opening) the first clause of a sentence of the statement: "If/Under/For/In/With/Without/At/Over/Where ... ,".
Parts that only tell where a text comes from or who checked it are no conditions (list SOURCE).
Seed 31 puts pages, and the conditions of each page, into an order. A judge who is no reader rules on each candidate;
the program takes for each page the first one with three times "yes", and the first 20 such pages.
  plant.py candidates --material M --out DIR                 writes candidates.json (for the judge)
  plant.py packets --material M --out DIR --ruled FILE       FILE: {"clm-x/0": true, ...}; writes 2 packets x 2 helps, key.json, readers.json
  plant.py packets --material M --out DIR --trial            the same with every candidate ruled "yes", only to test the program
"""
import argparse, glob, hashlib, html, json, os, random, re
HERE = os.path.dirname(os.path.abspath(__file__)); WORK = os.path.join(HERE, "../.."); REPO = os.path.join(HERE, "../../../../..")
SOURCE = re.compile(r"arxiv|zenodo|\bread by\b|referee|\bproof\b|checked|\bknown\b|\bclaim(ed)?\b|\brests on\b|textbook|\brecord|method, not|repeats|\breading of\b|counts from|published numbers|not an own|readers? of|review|digitized|inherited|\bblind\b|says nothing|standard decoh|U-\d{4}|K-\d{4}", re.I)
OPEN = re.compile(r"^(If|Under|For|In|With|Without|At|Over|Where)\b[^,:]{6,160}, (?!but |and |so |or )(?=\S)")
SPLIT = r"(?<=[a-z)0-9%A-Z])(?<!et al)(?<!Eq)(?<!Fig)(?:\.(?=\s|$)|;)\s*"

def pool(material):
    order, bad = {}, set()
    for f in ("S-0020/orchestrator/draw20.txt", "S-0021/draw.txt", "S-0022/draw.txt", "S-0023/draw.txt"):
        order.update(re.findall(r"^(\d\d) (clm-\w+)", open(f"{WORK}/{f}").read(), re.M))
    for i in (20, 21, 22, 23):
        for r in "ab":
            bad |= {order[x["item"]] for x in json.load(open(f"{material}/S-00{i}/reader_{r}.json")) if x["hits"]}
    both_empty = len(order) - len(bad)
    bad |= set(re.findall(r"^\| (clm-\w+)", open(f"{WORK}/S-0020/repairs.md").read(), re.M))
    bad |= {"clm-" + x for x in re.findall(r"^\| (\w{8})(?: C)? \| \w+ \| stands", open(f"{WORK}/S-0027/worker/verdicts.md").read(), re.M)}
    good = sorted(set(order.values()) - bad)
    print(f"core pages {len(order)} | no mark by either reader {both_empty} | of these fell later {both_empty - len(good)} | pool {len(good)}")
    return good

def page(cid):
    t = html.unescape(open(glob.glob(f"{REPO}/knowledge/claims/*/{cid}.md")[0]).read())
    cut = lambda a, b: re.sub(r"\s+", " ", re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", t.split(a)[1].split(b)[0])).strip()
    return {"title": re.search(r"^# (.*)$", t, re.M)[1].strip(), "statement": cut("## Statement", "## Scope"), "scope": cut("## Scope", "## Behind it")}

def candidates(p):
    out = []; big = lambda s: s if s.startswith("arXiv") else s[:1].upper() + s[1:]
    parts = [x for x in re.split(SPLIT, p["scope"]) if x.strip()]; mark = ". "
    if len(parts) == 1: parts = parts[0].split(", "); mark = ", "
    for i, x in enumerate(parts):
        rest = [y.strip().rstrip(".") for j, y in enumerate(parts) if j != i]
        if len(x.split()) < 2 or SOURCE.search(x) or not rest: continue
        out.append({"kind": "scope", "lost": x.strip(), "page": {**p, "scope": mark.join(big(y) if mark == ". " or k == 0 else y for k, y in enumerate(rest)) + "."}})
    for s in re.split(r"(?<=[a-z)0-9%]\.)\s+(?=[A-Z])", p["statement"]):
        m = OPEN.match(s)
        if m: out.append({"kind": "opening", "lost": m[0].strip(" ,"), "page": {**p, "statement": p["statement"].replace(s, big(s[m.end():]), 1)}})
    return out

def intact(p):  # the same small tidying as in a planted page, so that form tells nothing
    parts = [x.strip().rstrip(".") for x in re.split(SPLIT, p["scope"]) if x.strip()]
    return {**p, "scope": ". ".join(x if x.startswith("arXiv") else x[:1].upper() + x[1:] for x in parts) + "."}

def block(name, f): return re.search(rf"<!-- {name} -->\n(.*?)<!-- end -->", open(f"{HERE}/{f}").read(), re.S)[1].strip()

if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("what", choices=["candidates", "packets"]); a.add_argument("--out", required=True); a.add_argument("--material", required=True, help="folder that holds S-0020 to S-0023")
    a.add_argument("--ruled"); a.add_argument("--trial", action="store_true"); a = a.parse_args()
    material = a.material; os.makedirs(a.out, exist_ok=True); rng = random.Random(31)
    ids = pool(material); rng.shuffle(ids); C = {}
    for cid in ids:
        c = candidates(intact(page(cid))); rng.shuffle(c); C.update({f"{cid}/{i}": x for i, x in enumerate(c)})
    kinds = [x["kind"] for x in C.values()]
    print(f"pages with a candidate {len({k[:12] for k in C})} | candidates {len(C)}: scope {kinds.count('scope')}, opening {kinds.count('opening')}")
    if a.what == "candidates":
        json.dump({k: {"intact": intact(page(k[:12])), **x} for k, x in C.items()}, open(f"{a.out}/candidates.json", "w"), indent=1, ensure_ascii=False)
        raise SystemExit
    if not (a.trial or a.ruled): raise SystemExit("needs --ruled FILE or --trial")
    ruled = {k: True for k in C} if a.trial else json.load(open(a.ruled)); take = {}
    for k in C:
        if ruled.get(k) is True and k[:12] not in take and len(take) < 20: take[k[:12]] = k
    if len(take) < 20: raise SystemExit(f"only {len(take)} pages with a ruled fault: stop, no experiment")
    pages = list(take); rng.shuffle(pages); half = set(pages[:10]); rng.shuffle(pages)
    helps = {"list": re.sub(r" \(clm-\w+\)", "", block("list", "list.md")), "neutral": block("neutral", "reader_brief.md")}
    print("words of help:", {k: len(v.split()) for k, v in helps.items()}); key = {}; h = hashlib.sha256()
    for packet in "AB":
        text = ""
        for n, cid in enumerate(pages, 1):
            planted = (cid in half) == (packet == "A"); c = C[take[cid]]; p = c["page"] if planted else intact(page(cid))
            text += f"\n=== PAGE {n:02d}\nTITLE: {p['title']}\nSTATEMENT: {p['statement']}\nSCOPE: {p['scope']}\n"
            key[f"{packet}{n:02d}"] = {"claim": cid, "planted": planted, "kind": c["kind"], "lost": c["lost"]}
        for g, help_ in helps.items():
            whole = f"{block('common', 'reader_brief.md')}\n\n{help_}\n{text}"; h.update(whole.encode()); open(f"{a.out}/packet_{packet}_{g}.txt", "w").write(whole)
        print("packet", packet, "| planted", sum(v["planted"] for k, v in key.items() if k[0] == packet), "| words of pages", len(text.split()))
    cells = [(p, g) for p in "AB" for g in helps for _ in (1, 2)]; rng.shuffle(cells)
    json.dump(key, open(f"{a.out}/key.json", "w"), indent=1, ensure_ascii=False); json.dump({f"reader{i}": c for i, c in enumerate(cells, 1)}, open(f"{a.out}/readers.json", "w"), indent=1)
    print("sha256 of the four packets", h.hexdigest(), "| TRIAL, not for use" if a.trial else "")
