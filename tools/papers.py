"""The papers that could come out of this programme: read the cards, test them, write papers/CATALOGUE.md. Rules: papers/README.md"""

import re

from store import CONTROL, HIDDEN, SLUG, Problem, filled, is_list, need, parse, section
from report import NOTE, Grades, cell

STAGES = {
    "candidates": {"idea": "seen, print not searched yet", "searched": "print was searched", "parked": "good, but not now", "dropped": "not worth a paper; the reason stays"},
    "in-work": {"draft": "somebody writes it in a line", "outside-reading": "a person from outside reads it", "submitted": "sent to a journal"},
    "published": {"preprint": "open for all, not reviewed", "journal": "reviewed and printed", "withdrawn": "taken back; the reason stays"},
}
FOLDER = {stage: folder for folder, stages in STAGES.items() for stage in stages}
KINDS = ("article", "short-note", "data-note", "method", "review")
WAITS = ("search-in-print", "unread-works", "proof", "data", "second-check", "outside-reader", "text", "yes")
SCORES = ("potential", "novelty", "soundness", "readiness")
FIELDS = ("title", "stage", "kind", "theme", "claims", "sources", *SCORES, "odds", "weeks", "waits_for", "overlaps", "agreed", "links", "judged")
SECTIONS = ("In short", "Why it matters", "Who would read it", "What speaks against it", "Is it in print", "What is missing", "Where it comes from")
LOOKED = "papers/looked_at.tsv"
DAY = re.compile(r"\d{4}-\d\d-\d\d")


def cards(store):
    out = {}
    for folder in STAGES:
        for path in sorted((store.root / "papers" / folder).glob("*.md")):
            name = f"papers/{folder}/{path.name}"
            meta, body = parse(path.read_text(encoding="utf-8"), name)
            need(path.stem not in out, f"{name}: this name is used twice")
            out[path.stem] = {**meta, "id": path.stem, "file": name, "folder": folder, "body": body}
    return out


def faults(store, c, names):
    missing = [k for k in FIELDS if k not in c]
    if missing:
        yield "missing: " + ", ".join(missing)
        return
    if not SLUG.fullmatch(c["id"]):
        yield "the file name may hold small letters, digits and hyphens"
    if FOLDER.get(c["stage"]) != c["folder"]:
        yield f"stage {c['stage']!r} does not belong into the folder {c['folder']}"
    if c["kind"] not in KINDS:
        yield "kind must be one of " + ", ".join(KINDS)
    if c["theme"] not in store.themes:
        yield "unknown theme"
    if not filled(c["title"]):
        yield "title is missing"
    for k in ("claims", "sources", "waits_for", "overlaps", "links"):
        if not is_list(c[k]):
            yield f"{k} must be a list of texts"
            return
    yield from (f"unknown claim {x}" for x in c["claims"] if x not in store.claims)
    yield from (f"overlaps with an unknown card {x}" for x in c["overlaps"] if x not in names or x == c["id"])
    yield from (f"waits_for: {x!r} is not one of " + ", ".join(WAITS) for x in c["waits_for"] if x not in WAITS)
    if not c["claims"] and not c["sources"]:
        yield "name at least one claim or source"
    yield from (f"{k} must be a whole number from 1 to 5" for k in SCORES if type(c[k]) is not int or not 1 <= c[k] <= 5)
    if type(c["odds"]) is not int or not 0 <= c["odds"] <= 100:
        yield "odds must be a whole number from 0 to 100"
    if type(c["weeks"]) not in (int, float) or not 0 <= c["weeks"] <= 200:
        yield "weeks must be a number from 0 to 200"
    j = c["judged"]
    if not (isinstance(j, dict) and filled(j.get("model"), 3) and DAY.fullmatch(str(j.get("date", "")))):
        yield 'judged must name model and date, for example {"model": "maker/name", "date": "2027-01-31"}'
    a = c["agreed"]
    if not isinstance(a, list) or not all(isinstance(x, dict) and x.get("by") in store.config["stewards"] and filled(x.get("step"), 3) and DAY.fullmatch(str(x.get("date", ""))) for x in a):
        yield 'agreed must be a list of {"step": stage, "by": steward, "date": day}'
    elif c["folder"] != "candidates" and c["stage"] not in [x["step"] for x in a]:
        yield f"nobody agreed to the stage {c['stage']!r}: a steward says yes to each step out of candidates"
    if c["folder"] == "published" and not any(x.startswith("https://") for x in c["links"]):
        yield "a published paper needs its public address under links"
    if c["stage"] != "idea" and "search-in-print" in c["waits_for"] and c["stage"] not in ("parked", "dropped"):
        yield "print was not searched, so the stage is idea"
    yield from (f"section {s!r} is empty" for s in SECTIONS if not filled(section(c["body"], s)))
    if HIDDEN.search(c["body"]) or CONTROL.search(c["body"]):
        yield "hidden signs in the text"


def looked(store):
    """What was already asked "could this become a paper?": name, cards or -, reason."""
    path, out = store.root / LOOKED, {}
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines() if path.exists() else [], 1):
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        need(len(parts) == 3 and all(parts), f"{LOOKED}, line {n}: three columns with tabs: what, cards or -, reason")
        need(parts[0] not in out, f"{LOOKED}, line {n}: {parts[0]} stands there twice")
        out[parts[0]] = ([] if parts[1] == "-" else parts[1].split(","), parts[2])
    return out


def validate(store):
    if not (store.root / "papers").exists():
        return
    have = cards(store)
    bad = [f"{c['file']}: {f}" for c in have.values() for f in faults(store, c, have)]
    rows = looked(store)
    for what, (names, _) in rows.items():
        if what.startswith("clm-") and what not in store.claims:
            bad.append(f"{LOOKED}: unknown claim {what}")
        bad += [f"{LOOKED}: {what} names an unknown card {n}" for n in names if n not in have]
    bad += [f"{c['file']}: {x} is not marked with this card in {LOOKED}" for c in have.values() for x in c.get("claims", []) if c["id"] not in rows.get(x, ([],))[0]]
    if bad:
        raise Problem("papers to repair:\n  " + "\n  ".join(bad[:30]))


def value(c):
    """What the paper would be worth, times the odds that it gets there."""
    return round(c["potential"] * c["odds"] / 100, 2)


def ranked(have):
    return sorted(have, key=lambda c: (-value(c), -c["readiness"], c["weeks"], c["id"]))


def unseen(store):
    return sorted(set(store.claims) - set(looked(store)))


def pages(store):
    if not (store.root / "papers").exists():
        return {}
    have, g, out = cards(store), Grades(store), []
    left = len(unseen(store))
    out += [NOTE + "# Papers\n", f"What could be told to the world, and how far it is. {len(have)} cards. "
            f"{len(store.claims) - left} of {len(store.claims)} claims were asked \"could this become a paper?\". The rules: [README](README.md).\n",
            "Value = potential (1 to 5) times the odds that a serious journal takes it. All numbers are guesses of the judge named on the card, not measurements.\n"]
    for folder, stages in STAGES.items():
        for stage, about in stages.items():
            rows = ranked([c for c in have.values() if c["stage"] == stage])
            if not rows:
                continue
            out += [f"## {stage}: {about}\n", "| # | Paper | Kind | Value | Potential | Odds | New | Sound | Ready | Weeks | Lowest grade | Waits for |",
                    "| --: | --- | --- | --: | --: | --: | --: | --: | --: | --: | --- | --- |"]
            for n, c in enumerate(rows, 1):
                grades = [int(g.grade(x)) for x in c["claims"]]
                out.append(f"| {n} | [{cell(c['title'], 160)}]({folder}/{c['id']}.md) | {c['kind']} | {value(c)} | {c['potential']} | {c['odds']} % | {c['novelty']} | {c['soundness']} | "
                           f"{c['readiness']} | {c['weeks']} | {'E' + str(min(grades)) if grades else 'not in main'} | {', '.join(c['waits_for']) or '-'} |")
            out.append("")
    return {"papers/CATALOGUE.md": "\n".join(out).rstrip() + "\n"}
