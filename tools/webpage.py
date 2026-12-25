"""The data of the web page. Written together with the catalogue, so the page never needs an update by hand.
Facts are computed here. Sentences for visitors stand in site/words.json."""

import json
import re

import report
from store import digest, need, section

SIDES = {"people": ("discovery", "rigour", "criticism", "candour", "usefulness"), "models": ("discovery", "rigour", "criticism", "judgement")}
LIVE = ("open", "partial", "waiting")
RINGS = 10  # the drawing has one ring for each theme


def plain(text, limit):
    """Text without marks, cut at a word."""
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"\s+", " ", re.sub(r"[*`]", "", text)).strip()
    return text if len(text) <= limit else text[:limit].rsplit(" ", 1)[0] + " …"


def ranks(store):
    """One order for each side, never a sum over sides. Only work that others can see and that was let in counts.
    People stand here only if they asked for a profile. `unknown` is shown, but it is nobody, so it has no place."""
    facts = report.metrics(store)
    models = {}
    for t in facts["tools"]:  # efforts of one model belong together here
        models.setdefault(t["model"], []).append(t)

    def score(side, profiles):
        add = lambda *path: sum(value(p, path) for p in profiles)
        return {
            "discovery": lambda: add("discovery", "let_in", "count"),
            "rigour": lambda: add("rigour", "reached_E3", "count"),
            "criticism": lambda: add("criticism", "errors_found", "count"),
            "candour": lambda: add("candour", "own_errors_corrected"),
            "usefulness": lambda: add("usefulness", "built_on_by_others"),
            "judgement": lambda: add("judgement", "read") + add("judgement", "criticised") - add("judgement", "read_wrongly_let_in", "count") - add("judgement", "critic_missed", "count"),
        }[side]()

    def value(profile, path):
        for x in path:
            profile = profile[x]
        return profile

    def order(side, rows):
        out = sorted(([name, score(side, ps)] for name, ps in rows.items()), key=lambda r: (-r[1], r[0]))
        return [r for r in out if r[1] > 0 and r[0] != "none"][:20]

    people = {k: [v] for k, v in facts["people"].items()}
    return {who: {s: order(s, rows) for s in SIDES[who]} for who, rows in (("people", people), ("models", models))}


def pages(store):
    """Path to text, like report.catalogue. Nothing without site/words.json."""
    source = store.root / "site/words.json"
    if not source.exists():
        return {}
    words = json.loads(source.read_text(encoding="utf-8"))
    g = report.Grades(store)
    themes = list(store.themes)
    need(len(themes) <= RINGS, f"the web page has room for {RINGS} themes")
    alive = lambda cid: g.state(cid) in ("active", "contested")
    claims = sorted((c for c in store.claims.values() if alive(c["id"])), key=lambda c: (themes.index(c["theme"]), c["id"]))
    at = {c["id"]: i for i, c in enumerate(claims)}
    title = lambda c: plain(re.search(r"^# (.+)$", c["body"], re.M).group(1), 300)
    text = [[c["id"], title(c), plain(section(c["body"], "Statement"), 420), plain(section(c["body"], "Scope"), 260), c["type"]] for c in claims]
    # Some old titles are the first words of their statement and stop in the middle of a sentence.
    half = {t[0] for t in text if t[2].startswith(t[1] + " ")}
    text = [[t[0], t[1] + " …" if t[0] in half else t[1], *t[2:]] for t in text]
    kinds = ("positive", "negative", "undecided")

    # A claim that was overturned leaves the page by itself. A number that never existed is a slip of the pen.
    known = lambda ids, all_, what: [need(x in all_, f"site/words.json: no {what} {x}") for x in ids]
    known(words["plain"], store.claims, "claim")
    known([t["id"] for t in words["trials"]], store.claims, "claim")
    known(words["take"], store.questions, "question")
    simple = []
    for cid, w in words["plain"].items():
        need((store.claims[cid]["result"] == "negative") == ("rejected" in w), f"site/words.json: {cid}: `rejected` belongs to negative claims, and only to them")
        if cid in at:
            simple.append([at[cid], w["says"]] + ([w["rejected"]] if "rejected" in w else []))
    live = [q for q in store.questions.values() if q["status"] in LIVE]
    take = [store.questions[x] for x in words["take"] if store.questions[x]["status"] in LIVE] or sorted(live, key=lambda q: q["id"])[:3]
    odd = re.compile(r"[A-Z]-\d|[=√≤≥<>δεγλ_^\\]|\+-|\b[a-z]\(")
    grade = [g.grade(c["id"]) for c in claims]
    outside = sum(store.person(k["line"]) != store.person((store.claims.get(k["claim"]) or store.claims[store.checks[k["claim"]]["claim"]])["line"]) for k in store.checks.values())
    page = {
        "form": 1,
        "repository": f"https://github.com/{store.config['repository']}",
        "themes": [{"id": t, "name": words["themes"].get(t, t.replace("-", " ").capitalize()), "about": store.themes[t], "n": sum(c["theme"] == t for c in claims)} for t in themes],
        "theme": [themes.index(c["theme"]) for c in claims],
        "result": [kinds.index(c["result"]) for c in claims],
        "grade": grade,
        "easy": [i for i, (c, t) in enumerate(zip(claims, text)) if c.get("clear") is True and c["id"] not in half and len(t[2]) < 330 and not odd.search(t[1] + t[2])],
        "links": [[at[c["id"]], at[d]] for c in claims for d in c.get("depends") or [] if d in at],
        "plain": simple,
        "trials": [t for t in words["trials"] if t["id"] in at],
        "take": [{"id": q["id"], "text": plain(section(q["body"], "Question"), 300)} for q in take],
        "gone": len(store.claims) - len(claims),
        "questions": len(store.questions),
        "checks": outside,
        "people": len({store.person(c["line"]) for c in store.claims.values()} - {""}),
        "results": {k: sum(c["result"] == k for c in claims) for k in kinds},
        "grades": {str(k): grade.count(k) for k in report.GRADES},
        "ranks": ranks(store),
        **{k: words[k] for k in ("links_out", "ways", "round", "example", "words", "support", "sides")},
    }
    need(page["trials"] and page["plain"], "site/words.json: no claim left to show; choose others")
    # The page takes both files together. The key tells whether they belong to each other.
    compact = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":")) + "\n"
    page["key"] = digest(compact(text))
    return {"site/page.json": compact(page), "site/claims.json": compact(text)}
