"""Everything that is computed and never typed by hand: grades, states, catalogue, open checks, metrics."""

import json
import math
import re
from collections import Counter, defaultdict

from store import CONTROL, HIDDEN, section

GRADES = {
    0: "E0 reported",
    1: "E1 recorded",
    2: "E2 repeated",
    3: "E3 independent",
    4: "E4 confirmed outside",
}
FEW = 20


MAKES = {"rebuild", "new-data", "proof"}
TESTS = MAKES | {"attack"}
TOP = {"measurement": {"new-data", "expert"}, "conjecture": {"new-data", "proof", "expert"}}
GONE = ("withdrawn", "corrected", "broken")


class Grades:
    """Grades follow from admitted checks and rulings alone. No person and no model can set one."""

    def __init__(self, store):
        self.s = store
        self.rulings, self.made_by = {}, {}
        for d in sorted(store.decisions.values(), key=lambda d: (d["date"], d.get("turn", 0), d["id"])):
            if d.get("kind") == "ruling":
                self.rulings[d["about"]] = d["verdict"]
            for x in d.get("makes", []):
                self.made_by[x] = d
        # A newer check from the same file replaces the older one. So an objection can be taken back.
        newest = {}
        for k in sorted(store.checks.values(), key=lambda k: (k["since"], self.made_by[k["id"]].get("turn", 0), k["id"])):
            if self.rulings.get(k["decision"]) not in ("wrong", "trap"):
                same = (k["line"], k["source"]["path"], k["claim"])
                old = newest.get(same)
                if old and (self.rulings.get(old["id"]) == "uphold" or any(x["claim"] == old["id"] and x["outcome"] == "holds" and self.person(x) != self.person(old) for x in store.checks.values())):
                    newest[(*same, old["id"])] = old  # what others have already judged is not taken back by its author
                newest[same] = k
        self.about = defaultdict(list)  # checks of a claim, or of an objection
        for k in newest.values():
            self.about[k["claim"]].append(k)
        self.links = {k: defaultdict(list) for k in ("depends", "corrects", "same_as", "contradicts")}
        for c in store.claims.values():
            for key, back in self.links.items():
                for x in c.get(key, []):
                    back[x].append(c["id"])
        self._state, self._tested, self._assumes = {}, {}, {}

    def person(self, item):
        return self.s.person(item["line"])

    # -------------------------------------------- objections and states

    def settled(self, objection):
        """uphold, dismiss or None. The author of a claim can give in, a steward can rule, and so can people on neither side.
        They count like all others, by unlike minds: more on one side than on the other, and more the better the claim was tested."""
        k, claim = objection, self.s.claims[objection["claim"]]
        if self.person(k) == self.person(claim):
            return "uphold"
        if k["id"] in self.rulings:
            return self.rulings[k["id"]]
        votes = [x for x in self.about[k["id"]] if self.person(x) not in (self.person(k), self.person(claim))]
        yes = len(self.unlike([x for x in votes if x["outcome"] == "holds"], k, self.canonical(k["believes"])))
        no = len(self.unlike([x for x in votes if x["outcome"] == "objects"], claim, set(self.assumes(claim["id"]))))
        return "dismiss" if no > yes else "uphold" if yes > no and yes >= self.tested(claim["id"], alone=True) - 1 else None

    def objections(self, cid):
        return [(k, self.settled(k)) for k in self.about[cid] if k["outcome"] == "objects"]

    def fell(self, cid):
        """Out by itself: admitted by mistake, or an objection was right."""
        made = self.made_by.get(cid, {}).get("id")
        return "withdrawn" if self.rulings.get(made) in ("wrong", "trap") else "broken" if any(r == "uphold" for _, r in self.objections(cid)) else None

    def outweighs(self, x, cid):
        """Weight decides, not date: a claim is moved only by one that is tested at least as well."""
        new, old = self.s.claims[x], self.s.claims[cid]
        return self.tested(x) >= (self.tested(cid) if self.person(new) == self.person(old) else max(1, self.tested(cid)))

    def corrections(self, cid):
        """The claims that replace this one, also through corrections in between that are too light or broke."""
        out, todo, seen = [], [cid], {cid}
        for x in todo:
            for y in self.links["corrects"][x]:
                if y not in seen and self.fell(y) != "withdrawn":
                    seen.add(y)
                    todo.append(y)
                    if not self.fell(y) and self.outweighs(y, cid):
                        out.append(y)
        return out

    def broken_corrections(self, cid):
        return [x for x in self.links["corrects"][cid] if self.fell(x) == "broken" and self.outweighs(x, cid)]

    def rivals(self, cid):
        """Claims that cannot be true together with this one."""
        both = {*self.links["contradicts"][cid], *self.s.claims[cid].get("contradicts", [])}
        return sorted(x for x in both if not self.fell(x) and not self.corrections(x))

    def against(self, cid):
        """Other claims that leave this one in doubt: a rival, or a correction that broke but may have been right about this."""
        return [x for x in self.rivals(cid) if self.outweighs(x, cid)] + self.broken_corrections(cid)

    def state(self, cid):
        if cid not in self._state:
            self._state[cid] = (
                self.fell(cid)
                or ("corrected" if self.corrections(cid) else None)
                or ("contested" if any(r is None for _, r in self.objections(cid)) or self.against(cid) else "active"))
        return self._state[cid]

    # -------------------------------------------- grades

    def outside(self, cid, alone=False):
        """What others did: their checks, and the same claim found by them on their own."""
        claim = self.s.claims[cid]
        found = [k for k in self.about[cid] if self.person(k) != self.person(claim)]
        for x in set() if alone else {*self.links["same_as"][cid], *claim.get("same_as", [])}:
            c = self.s.claims[x]
            given_up = self.fell(x) or any(self.person(self.s.claims[y]) == self.person(c) and not self.fell(y) for y in self.links["corrects"][x])
            if not (self.person(c) == self.person(claim) or given_up or c["type"] == "conjecture" or c.get("evidence_public") is False
                    or x in self.below(cid) or cid in self.below(x)):
                found.append({**c, "kind": "rebuild", "outcome": "holds", "believes": self.assumes(x), "drops": []})
        return found

    def unlike(self, checks, item, beliefs, top=()):
        """The largest group of checks by people who would probably not make the same mistake: each by another person and
        another kind of mind than the author of the item and than each other, and without the given beliefs.
        Where the author's kind is unknown, one machine could be of the same kind. It does not count."""
        fixed = set(item["kinds"]) - {"human"}  # a person who used a model counts as that model
        by = defaultdict(list)
        for k in checks:
            mine = set(k["kinds"]) - {"human"}
            if self.person(k) != self.person(item) and "unknown" not in mine and not mine & fixed and not self.canonical(k["believes"]) & beliefs:
                by[self.person(k)].append((mine, k))

        def value(group):
            kinds = [k["kind"] for _, k in group]
            made = any(x in MAKES for x in kinds)
            return 0 if not top else 2 if made and len(group) > 1 and any(x in top for x in kinds) else int(made), len(group)  # what lifts the grade most, then size

        def worth(group):
            machines = [x for x in group if x[0]]
            if "unknown" in fixed and machines:
                group = min(([y for y in group if y is not x] for x in machines), key=value)
            return group
        groups = [[]]
        for person in sorted(by):
            groups += [g + [x] for g in groups for x in by[person] if not any(x[0] & y[0] for y in g)]
            groups = sorted(groups, key=lambda g: (value(worth(g)), value(g)), reverse=True)[:200]
        return [k for _, k in worth(groups[0])]

    def tested(self, cid, alone=False):
        """The grade that the checks of this claim give, whatever its state."""
        if (cid, alone) not in self._tested:
            claim = self.s.claims[cid]
            nature = claim["type"] == "measurement"  # no proof can show what nature does
            top = TOP.get(claim["type"], {"proof", "expert"})
            makes = MAKES - {"proof"} if nature else MAKES
            base = 0 if claim["type"] == "conjecture" or claim.get("evidence_public") is False else 1
            good = [k for k in self.outside(cid, alone) if k["outcome"] == "holds" and not (nature and k["kind"] == "proof")]
            strong = self.unlike([k for k in good if k["kind"] in makes | top], claim, set(self.assumes(cid)), top)
            if not good or (base == 0 and not any(k["kind"] in makes for k in good)):
                grade = base
            elif not any(k["kind"] in makes for k in strong) or (
                    len({self.person(k) for k in good if k["kind"] in TESTS | top}) < 2 and not any(k["kind"] == "proof" for k in strong)):
                grade = 2
            else:
                grade = 4 if len(strong) > 1 and any(k["kind"] in top for k in strong) else 3
            self._tested[cid, alone] = grade
        return self._tested[cid, alone]

    def own(self, cid):
        return 0 if self.state(cid) in GONE else min(1, self.tested(cid)) if self.state(cid) == "contested" else self.tested(cid)

    def under(self, cid):
        """What a claim rests on directly. What it corrects itself is no ground that can fall away under it."""
        c = self.s.claims[cid]
        return [y for y in c.get("depends", []) if y not in c.get("corrects", [])]

    def below(self, cid):
        """The claim and everything it rests on."""
        order, seen = [cid], {cid}
        for x in order:
            for y in self.under(x):
                if y not in seen:
                    seen.add(y)
                    order.append(y)
        return order

    def grade(self, cid):
        """A chain is as strong as its weakest link. What rests on a claim that fell must be read again; until then it is no more than recorded."""
        return min(self.own(cid), *(min(1, self.tested(x)) if self.state(x) in GONE else self.own(x) for x in self.below(cid)))

    def changed_below(self, cid):
        return [x for x in self.below(cid)[1:] if self.state(x) in GONE]

    def canonical(self, assumptions):
        """Two wordings of one assumption count as one, once a steward has said so."""
        out = set()
        for a in assumptions:
            seen = set()
            while self.s.assumptions.get(a, {}).get("same_as") and a not in seen:
                seen.add(a)
                a = self.s.assumptions[a]["same_as"]
            out.add(a)
        return out

    def assumes(self, cid):
        """Assumptions beyond the charter, own and inherited, minus those that an unlike mind did without in a rebuild or proof."""
        todo = [x for x in reversed(self.below(cid))]
        while todo:
            later = []
            for x in todo:
                c = self.s.claims[x]
                if x in self._assumes:
                    continue
                under = self.under(x)
                if any(y not in self._assumes for y in under):
                    later.append(x)
                    continue
                out = self.canonical(c.get("assumes", []))
                for y in under:
                    out |= set(self._assumes[y])
                for a in sorted(out):
                    if self.unlike([k for k in self.about[x] if k["outcome"] == "holds" and a in self.canonical(k["drops"])], c, {a}):
                        out.discard(a)
                self._assumes[x] = sorted(out)
            todo = later
        return self._assumes[cid]

    def missing(self, cid):
        """The most useful next step for this claim."""
        claim, state, grade = self.s.claims[cid], self.state(cid), self.own(cid)
        if state == "contested":
            open_ = [k["id"] for k, r in self.objections(cid) if r is None]
            return f"a check of the objection {open_[0]}" if open_ else f"what decides between this and {self.against(cid)[0]}"
        if state != "active":
            return "a new claim that says what survives" if state == "broken" else ""
        if self.changed_below(cid):
            return "a new version that rests on the newer claim"
        if any(self.tested(x) < grade for x in self.below(cid)[1:]):
            return "checks of the claims below it"
        top = {"measurement": "new data", "conjecture": "new data or a proof"}.get(claim["type"], "a proof")
        if grade == 0:
            return top if claim["type"] == "conjecture" else "rebuild (the old source is not public)"
        if grade == 1:
            return "attack, rebuild or new data" if top == "new data" else "attack or rebuild"
        if grade == 2:
            made = [k for k in self.outside(cid) if k["outcome"] == "holds" and k["kind"] in MAKES]
            return "a test by one more person" if self.unlike(made, claim, set(self.assumes(cid))) else "a rebuild by another kind of mind"
        return f"{top} or an outside expert, from one more kind of mind" if grade == 3 else ""

    def reach(self, cid):
        order, seen = [cid], {cid}
        for x in order:
            for y in self.links["depends"][x]:
                if y not in seen:
                    seen.add(y)
                    order.append(y)
        return len(seen) - 1


def grade_text(g, cid):
    """The grade of the chain, and the own grade where it is better."""
    chain, own = g.grade(cid), g.own(cid)
    return f"E{chain}" + (f" (alone E{own})" if own > chain else "")


def cell(text, limit=260):
    text = re.sub(r"\[([^\[\]]{0,300})\]\([^()]{0,500}\)", r"\1", text)
    text = " ".join(CONTROL.sub(" ", HIDDEN.sub("", text)).split())
    for a, b in (("|", "&#124;"), ("<", "&lt;"), ("[", "&#91;"), ("]", "&#93;"), ("`", "'")):
        text = text.replace(a, b)
    text = re.sub(r"\bwww\.", "www .", re.sub(r"\b(https?):(?=//)", r"\1 :", text), flags=re.IGNORECASE)
    text = re.sub(r"(?<!\w)@(?=\w)", "@ ", text)
    return text if len(text) <= limit else text[: limit - 1].rsplit(" ", 1)[0] + " …"


def link(item, up):
    return f"[{item['id']}]({up}{item['file']})"


def state_text(g, cid, up):
    s, state = g.s, g.state(cid)
    if state == "corrected":
        return "corrected by " + ", ".join(link(s.claims[x], up) for x in g.corrections(cid))
    if state in ("contested", "broken"):
        by = [link(k, up) for k, r in g.objections(cid) if r != "dismiss"] or [link(s.claims[x], up) for x in g.against(cid)]
        return f"{state}: " + ", ".join(by)
    return state + (", rests on a changed claim" if g.changed_below(cid) else "")


def check_text(g, k, up):
    """A check, and what became of it if it objects."""
    end = {"uphold": ", upheld", "dismiss": ", dismissed", None: ", open"}[g.settled(k)] if k["outcome"] == "objects" and k["claim"] in g.s.claims else ""
    return f"[{k['kind']} {k['outcome']}]({up}{k['file']}){end}"


def checks_text(g, cid, up):
    found = [check_text(g, k, up) for k in g.about[cid]] + [
        f"[found again]({up}{k['file']})" for k in g.outside(cid) if k["id"].startswith("clm")]
    return ", ".join(found) or ("imported, not reviewed here" if g.s.claims[cid].get("legacy") else "none yet")


NOTE = "<!-- Generated by tools/crowd.py catalogue. Do not edit. -->\n\n"
LIVE = ("open", "partial", "waiting")


def catalogue(store):
    """Path to text of each generated page."""
    g = Grades(store)
    out = {}
    answers = defaultdict(list)
    for c in store.claims.values():
        for q in c.get("answers", []):
            answers[q].append(c["id"])
    lines = [
        NOTE + "# Catalogue\n",
        f"{len(store.claims)} claims and {len(store.questions)} questions in {len(store.themes)} themes. "
        "The [grades](../docs/evidence.md) are computed from admitted checks. New here? Read the introduction of a theme first.\n",
        "| Theme | About | Introduction | Claims | E0 | E1 | E2 | E3 | E4 | Open questions |",
        "| --- | --- | --- | --: | --: | --: | --: | --: | --: | --: |",
    ]
    total = Counter()
    for theme, about in store.themes.items():
        mine = [c for c in store.claims.values() if c["theme"] == theme]
        qs = [q for q in store.questions.values() if q["theme"] == theme]
        n = Counter(g.grade(c["id"]) for c in mine)
        total += n
        intro = f"[read](themes/{theme}.md)" if (store.root / f"knowledge/themes/{theme}.md").exists() else "–"
        lines.append(f"| [{theme}](catalogue/{theme}.md) | {about} | {intro} | {len(mine)} | " + " | ".join(str(n[i]) for i in GRADES)
                     + f" | {sum(q['status'] in LIVE for q in qs)} |")
        live = ("active", "contested")

        def order(c):
            return (g.state(c["id"]) not in live, not c.get("core"), -g.grade(c["id"]), -g.reach(c["id"]), c["id"])
        page = [NOTE + f"# {theme}\n", about + (f" [Introduction](../themes/{theme}.md)" if intro != "–" else "") + "\n"]
        parts = [("Start here", [c for c in mine if c.get("core") and g.state(c["id"]) in live]),
                 ("All other claims", [c for c in mine if not (c.get("core") and g.state(c["id"]) in live)])]
        for name, rows in parts:
            if rows:
                page += [f"## {name}\n", "| Claim | Grade | State | Type, result | Statement | Assumes beyond the charter | Checks |", "| --- | --- | --- | --- | --- | --- | --- |"]
                for c in sorted(rows, key=order):
                    cid = c["id"]
                    page.append(f"| {link(c, '../../')} | {grade_text(g, cid)} | {state_text(g, cid, '../../')} | {c['type']}, {c['result']} | {cell(section(c['body'], 'Statement'))} | "
                                f"{', '.join(link(store.assumptions[a], '../../') for a in g.assumes(cid)) or '–'} | {checks_text(g, cid, '../../')} |")
                page.append("")
        page += ["## Questions\n", "| Question | Status | Text | Answers offered |", "| --- | --- | --- | --- |"]
        for q in sorted(qs, key=lambda q: ([*LIVE, "answered", "closed"].index(q["status"]), q["id"])):
            page.append(f"| {link(q, '../../')} | {q['status']} | {cell(section(q['body'], 'Question'))} | {', '.join(link(store.claims[x], '../../') for x in answers[q['id']]) or '–'} |")
        out[f"knowledge/catalogue/{theme}.md"] = "\n".join(page) + "\n"
    lines.append(f"| **all** | | | {len(store.claims)} | " + " | ".join(str(total[i]) for i in GRADES) + f" | {sum(q['status'] in LIVE for q in store.questions.values())} |")
    lines.append("\nTo find a number of the older programme (U-, C-, B-, D-, L-), look in [legacy_ids.tsv](../record/legacy_ids.tsv) or use `python3 tools/crowd.py search U-0203-R01`.")
    out["knowledge/CATALOGUE.md"] = "\n".join(lines) + "\n"
    out["knowledge/OPEN_CHECKS.md"] = open_checks(store, g)
    out["knowledge/CONNECTIONS.md"] = connections(store, g, answers)
    out["record/STATUS.md"] = status(store)
    return out


def open_checks(store, g):
    todo = [(cid, g.missing(cid)) for cid in store.claims]
    todo = [(cid, want) for cid, want in todo if want]
    page = [NOTE + "# Open checks\n", "Useful work that needs no new idea. [How to do a check](../docs/evidence.md#checks). You can also check findings that still [wait to be read](../record/STATUS.md).\n"]

    def table(rows):
        yield "| Claim | Theme | Used by | Grade | Wanted | Statement |"
        yield "| --- | --- | --: | --- | --- | --- |"
        for cid, want in rows:
            c = store.claims[cid]
            yield f"| {link(c, '../')} | {c['theme']} | {g.reach(cid)} | {grade_text(g, cid)} | {want} | {cell(section(c['body'], 'Statement'), 220)} |"
        yield ""
    contested = [x for x in todo if g.state(x[0]) == "contested"]
    if contested:
        page += ["## Objections that need an answer\n", *table(contested)]
    rest = [x for x in todo if g.state(x[0]) != "contested"]
    focus = set(store.config.get("focus", []))
    asked = sorted((x for x in rest if {x[0], store.claims[x[0]]["theme"]} & focus), key=lambda x: (x[0] not in focus, -g.reach(x[0]), x[0]))[:10]
    if focus:
        page += ["## The stewards ask for these first\n", *(f"- {link(q, '../')}" for i, q in store.questions.items() if i in focus), "", *table(asked)]
        rest = [x for x in rest if x not in asked]
    # Easy to read and near the top of a theme. One or two from each theme, so that everybody finds something.
    good, per = [], Counter()
    for x in sorted((x for x in rest if store.claims[x[0]].get("core") and store.claims[x[0]].get("clear")), key=lambda x: (g.own(x[0]) == 0, -g.reach(x[0]), x[0])):
        if per[store.claims[x[0]]["theme"]] < 2:
            per[store.claims[x[0]]["theme"]] += 1
            good.append(x)
    if good:
        page += ["## Good to start with\n", "Readable without knowing the programme.\n", *table(good)]
    much = sorted((x for x in rest if x not in good), key=lambda x: (-g.reach(x[0]), g.own(x[0]), x[0]))[:30]
    page += ["## Much rests on these\n", "Some use the special words of their field.\n", *table(much)]
    return "\n".join(page)


def connections(store, g, answers):
    """Where lines meet. Facts for whoever writes a synthesis; nothing here is a claim."""
    page = [NOTE + "# Connections\n", "Where claims meet, computed from the links in their files. Material for a [synthesis](../docs/harvest.md#seeing-the-whole), not a result.\n"]

    def pair(a, b, extra=""):
        x, y = store.claims[a], store.claims[b]
        return f"| {link(x, '../')} | {cell(section(x['body'], 'Statement'), 140)} | {link(y, '../')} | {cell(section(y['body'], 'Statement'), 140)} |{extra}"
    top = ["| Claim | | Claim | |", "| --- | --- | --- | --- |"]
    alive = {c for c in store.claims if g.state(c) in ("active", "contested")}
    for title, key, about in (("Cannot both be true", "contradicts", "At least one of each pair needs work. The one that is tested less counts as contested."),
                              ("A correction is on offer", "corrects", "The newer claim is tested less than the older one. It replaces it as soon as it has caught up."),
                              ("Say the same", "same_as", "Found twice. Counts like a rebuild if the two share neither person, kind of mind nor belief.")):
        rows = [pair(c, x) for c in sorted(alive) for x in store.claims[c].get(key, []) if x in alive]
        page += [f"## {title}\n", about + "\n", *(top + rows if rows else ["None recorded."]), ""]
    rows = []
    for c in sorted(alive):
        for x in store.claims[c].get("same_as", []):
            a, b = set(g.assumes(c)), set(g.assumes(x))
            if x in alive and store.person(store.claims[c]["line"]) != store.person(store.claims[x]["line"]) and not a & b and (a or b):
                rows.append(pair(c, x))
    page += ["## Reached from different beliefs\n", "The same claim from lines that share no assumption beyond the charter. The strongest kind of agreement.\n", *(top + rows if rows else ["None recorded."]), ""]
    rows = []
    for c in sorted(alive):
        for x in store.claims[c].get("depends", []):
            if g.state(x) in GONE:
                rows.append(f"| {link(store.claims[c], '../')} | {link(store.claims[x], '../')} | {state_text(g, x, '../')} |")
    cited = store.cited()
    stale = [f"| {name} | {link(store.claims[c], '../')} | {state_text(g, c, '../')} |" for c in sorted(cited) if g.state(c) in GONE for name in cited[c]]
    page += ["## Pages that cite a claim that fell\n", "A sentence has to be rewritten.\n", *(["| Page | Cites | Which is |", "| --- | --- | --- |", *stale] if stale else ["None."]), ""]
    page += ["## Rests on a claim that changed\n", "Must be read again.\n", *(["| Claim | Rests on | Which is |", "| --- | --- | --- |", *rows] if rows else ["None."]), ""]
    rows = [f"| {link(store.questions[q], '../')} | {', '.join(link(store.claims[c], '../') for c in cs)} |" for q, cs in sorted(answers.items()) if store.questions[q]["status"] in LIVE and set(cs) & alive]
    page += ["## Open questions with an answer on offer\n", "Is the question settled?\n", *(["| Question | Claims |", "| --- | --- |", *rows] if rows else ["None."]), ""]
    return "\n".join(page)


def status(store):
    """What happened to each line, so that nobody has to ask."""
    g, last, seen, trouble = Grades(store), {}, {}, {}
    for p in sorted((store.root / "record/harvests").glob("*.json")):
        log = json.loads(p.read_text(encoding="utf-8"))
        for line, x in log["lines"].items():
            last[line], seen[line] = x, p.stem
            trouble.pop(line, None)
        trouble.update({k: (p.stem, v) for k, v in log.get("trouble", {}).items()})
    done, marks = defaultdict(list), set()
    for d in store.decisions.values():
        if d.get("source"):
            done[d["source"]["line"]].append(d)
            marks.add(d["source"]["sha256"])
    page = [NOTE + "# Status of the lines\n", "What the harvest saw and decided. Your line is not here? Then no harvest has seen it yet; see [be found sooner](../CONTRIBUTING.md#be-found-sooner). "
            "What waits can already be [checked by others](../docs/evidence.md#checks).\n"]
    for line in sorted({*last, *done, *trouble}):
        x = last.get(line, {})
        page.append(f"## {line}\n")
        if x:
            where = f" in [{cell(x['repository'], 200)}]({x['repository']})" if x["repository"].startswith("https://") else ""
            page.append(f"Last seen {seen[line][:10]} at commit `{x['head'][:10]}`{where}.\n")
        if line in trouble:
            page.append(f"- **Could not be read** on {trouble[line][0][:10]}: {cell(trouble[line][1], 300)}")
        waiting = [k for k, m in sorted(x.get("items", {}).items()) if m not in marks]
        if x.get("notes") and x["notes"] not in marks:
            waiting.append("free notes")
        if waiting:
            page.append("- Waiting to be read: " + ", ".join(map(cell, waiting[:50])) + (f" and {len(waiting) - 50} more" if len(waiting) > 50 else ""))
        for k, why in sorted(x.get("failed", {}).items())[:50]:
            page.append(f"- **To repair**, {cell(k)}: {cell(why, 300)}")
        for p in sorted(x.get("plans", {}))[:50]:
            page.append(f"- Plan seen: `{cell(p, 100)}`")
        for d in sorted(done[line], key=lambda d: (d["date"], d.get("turn", 0)), reverse=True):
            page.append(f"- {d['date']} **{d['verdict']}** {'free notes' if d['kind'] == 'dig' else '`' + cell(d['source']['path'], 120) + '`'} ([decision]({d['file'].partition('/')[2]})): {cell(section(d['body'], 'Reason'), 400)}")
            if section(d["body"], "What would reopen this"):
                page.append(f"  - To go on: {cell(section(d['body'], 'What would reopen this'), 400)}")
            for c in d.get("makes", []):
                if c in store.questions:
                    page.append(f"  - Now the question {link(store.questions[c], '../')}.")
                if c in store.checks:
                    page.append(f"  - Now {check_text(g, store.checks[c], '../')}, about [{store.checks[c]['claim']}]({'../' + {**store.claims, **store.checks}[store.checks[c]['claim']]['file']}).")
                if c in store.claims:
                    page.append(f"  - Now {link(store.claims[c], '../')}, {grade_text(g, c)}, {state_text(g, c, '../')}. Checks: {checks_text(g, c, '../')}. Next step: {g.missing(c) or 'none'}.")
        page.append("")
    return "\n".join(page)


def interval(k, n):
    """Wilson interval, 95 percent."""
    if not n:
        return None
    z, p = 1.96, k / n
    mid, half = p + z * z / (2 * n), z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return [round(max(0, (mid - half) / (1 + z * z / n)), 3), round(min(1, (mid + half) / (1 + z * z / n)), 3)]


def rate(k, n):
    return {"count": k, "of": n, "interval95": interval(k, n), "enough": n >= FEW}


def metrics(store, everybody=False):
    """Facts for profiles. Many sides, never one total. The definitions may change; the record does not."""
    g = Grades(store)
    people, tools = defaultdict(Counter), defaultdict(Counter)

    def used(work):
        """Every model and effort that was named, `unknown` where nothing was."""
        name = lambda x: re.sub(r"[\s._]+", "-", str(x or "unknown").strip().lower())
        return {(name(w.get("model")), name(w.get("effort"))) for w in work or [{}]}

    # Claims of one old record come from one piece of work. They count as one case for shares.
    cases = defaultdict(list)
    for cid, c in store.claims.items():
        cases[(c["line"], c["source"]["path"] if c.get("legacy") else cid)].append(cid)
    for (line, _), ids in cases.items():
        work = [w for x in ids for w in store.claims[x].get("work") or [{}]]
        who = store.person(line)
        overturned = any(g.state(x) in ("corrected", "broken", "withdrawn") for x in ids)
        own = any(store.person(store.claims[y]["line"]) == who for x in ids for y in g.corrections(x))
        inferred = any(store.claims[x].get("work_is") == "inferred" for x in ids)
        for p in [people[who]] + ([] if inferred else [tools[t] for t in used(work)]):
            p["admitted"] += 1
            p["claims"] += len(ids)
            p["overturned"] += overturned
            p["reached_E3"] += any(g.tested(x) >= 3 for x in ids)
            p["negative_or_undecided"] += any(store.claims[x]["result"] != "positive" for x in ids)
        people[who]["own_errors_corrected"] += own
        people[who]["built_on_by_others"] += len({store.person(store.claims[y]["line"]) for x in ids for y in g.links["depends"][x]} - {who})
    for d in store.decisions.values():
        if d.get("kind") == "ruling" or not d.get("source"):
            continue
        if d["kind"] not in ("dig", "issue"):  # nobody offered these notes
            for p in [people[store.person(d["source"]["line"]) or "unregistered"]] + [tools[t] for t in used(d.get("offered_with"))]:
                p["offered"] += 1
                p["let_in"] += d["verdict"] == "admit"
        bad = g.rulings.get(d["id"]) in ("wrong", "trap") and (d.get("proposed") or d["verdict"]) == "admit"
        for role, work in (("read", d.get("work")), ("criticised", (d.get("challenge") or {}).get("work"))):
            for t in used(work) if work else ():
                tools[t][role] += 1
                tools[t][role + "_missed"] += bad
    for k in store.checks.values():
        target = store.claims.get(k["claim"]) or store.claims[store.checks[k["claim"]]["claim"]]
        if store.person(k["line"]) == store.person(target["line"]):
            continue
        for p in [people[store.person(k["line"])]] + [tools[t] for t in used(k["work"])]:
            p["checks"] += 1
            # An objection counts when it was upheld or led to a correction, never for being made.
            p["errors_found"] += k["outcome"] == "objects" and k["claim"] in store.claims and (g.settled(k) == "uphold" or g.settled(k) is None and bool(g.corrections(k["claim"])))
    for q in store.questions.values():
        people[str(q.get("asked_by") or store.person(q["line"])).lower()]["questions"] += 1

    def profile(p):
        return {
            "discovery": {"claims": p["claims"], "questions": p["questions"], "let_in": rate(p["let_in"], p["offered"])},
            "rigour": {"reached_E3": rate(p["reached_E3"], p["admitted"]), "overturned": rate(p["overturned"], p["admitted"])},
            "criticism": {"checks": p["checks"], "errors_found": rate(p["errors_found"], p["checks"])},
            "candour": {"own_errors_corrected": p["own_errors_corrected"], "negative_or_undecided": rate(p["negative_or_undecided"], p["admitted"])},
            "usefulness": {"built_on_by_others": p["built_on_by_others"]},
            "judgement": {"read": p["read"], "read_wrongly_let_in": rate(p["read_missed"], p["read"]),
                          "criticised": p["criticised"], "critic_missed": rate(p["criticised_missed"], p["criticised"])},
        }

    willing = {store.person(x) for x, y in store.lines.items() if y.get("profile") is True}
    return {
        "note": "Self-reported, not a controlled comparison: people choose their tools and their questions. Shares with enough=false are too small to compare.",
        "claims": len(store.claims),
        "claims_with_unknown_tool": sum("unknown" in {m for m, _ in used(c.get("work"))} for c in store.claims.values()),
        "claims_with_inferred_tool": sum(c.get("work_is") == "inferred" for c in store.claims.values()),
        "people": {k: profile(v) for k, v in sorted(people.items()) if everybody or k in willing},
        "tools": [{"model": m, "effort": e, **profile(p)} for (m, e), p in sorted(tools.items())],
    }


def readers(work, challenge, of=lambda model: model):
    """The minds behind a decision, reader and critic, as one name."""
    effort = lambda x: "" if str(x.get("effort") or "unknown") == "unknown" else "@" + str(x["effort"]).lower()
    name = lambda w: "+".join(sorted({of(str(x.get("model") or "unknown").lower() + effort(x)) for x in w or [{}]}))
    return name(work) + " / " + name((challenge or {}).get("work"))


def trust(store):
    """How well did each pair of reader and critic judge? A new one earns its freedom like all before it.
    Where earlier models of the same makers did, a short test is enough."""
    g, ask = Grades(store), store.practice["freedom"]
    maker = lambda m: m.partition("/")[0]
    real = [d for d in store.decisions.values() if d.get("kind") != "ruling"]

    def record(all_, judged):
        blind = [d for d in all_ if d.get("steward_before")]
        proposed = lambda d: d.get("proposed") or d["verdict"]
        traps = [d for d in all_ if g.rulings.get(d["id"]) == "trap"]
        same = rate(sum(d["steward_before"] == proposed(d) for d in blind), len(blind))
        fell = sum(proposed(d) == "admit" for d in traps)
        wrong = sum(g.rulings.get(d["id"]) == "wrong" and proposed(d) == "admit" for d in all_)
        good = len(blind) >= judged and same["count"] >= ask["agree"] * len(blind) and not fell and wrong <= ask["wrong"] * len(all_)
        return {"decisions": len(all_), "agrees_with_a_steward_who_judged_first": same, "admissions_found_wrong": wrong,
                "traps": len(traps), "traps_admitted": fell}, good and len(traps) >= (ask["traps"] if judged == ask["judged_first"] else min(1, ask["traps"]))

    pairs, families = defaultdict(list), defaultdict(list)
    for d in real:
        pairs[readers(d.get("work"), d.get("challenge"))].append(d)
        families[readers(d.get("work"), d.get("challenge"), maker)].append(d)
    out = {}
    for pair, all_ in sorted(pairs.items()):
        family = families[readers(all_[0].get("work"), all_[0].get("challenge"), maker)]
        facts, proven = record(all_, ask["judged_first"])
        older = "unknown" not in pair and any(record([d for d in family if readers(d.get("work"), d.get("challenge")) == p], ask["judged_first"])[1]
                                              for p in {readers(d.get("work"), d.get("challenge")) for d in family} - {pair})
        out[pair] = {**facts, "proven": proven or older and record(all_, ask["judged_first_successor"])[1]}
    return out
