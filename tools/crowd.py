#!/usr/bin/env python3
"""One tool for contributors and for the main branch. Python 3.9+, no packages.

In your fork:        way, search, start, finding, check, test
Reading the lines:   scan, ask, judge, decide, rule, rerun, harvest
The main branch:     validate, catalogue, metrics, trust, registration
"""

import argparse
import json
import re
import subprocess
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))

import harvest as engine  # noqa: E402
import papers  # noqa: E402
import report  # noqa: E402
from store import (  # noqa: E402
    ANY_ID, CHECK_SECTIONS, CHECKS, FINDING_SECTIONS, LINE_ID, LINKS, ROOT, RULINGS, SLUG, VERDICTS, Problem, Store,
    check_faults, digest, finding_faults, hidden, line_faults, need, parse, render, section,
)

HINTS = {
    "Statement": "One claim, at most 900 signs, that a reader can check. Its size and its main condition belong in the same sentence.",
    "Scope": "For what does it hold? What was not covered?",
    "Why": "The argument or the test, step by step. Point to files with their path. What result would have shown that you are wrong?",
    "Known before": "What did you search, where and when? Who said something like it? If you did not search, say so.",
    "Against it": "The strongest objection you know, and why the claim still stands.",
    "What I did": "Steps, commands, versions. What had you seen before you started?",
    "What I found": "Your own numbers, or the gap in the argument.",
    "What I did not check": "What must a reader not think you confirmed?",
}
WORK = [{"part": "all", "model": "unknown", "effort": "unknown", "tool": "unknown", "hours": "unknown", "cost": "unknown"}]


def page(sections):
    return "\n\n".join(f"## {s}\n\n<!-- {HINTS[s]} -->" for s in sections)


def save(path, meta, text):
    need(not path.exists(), f"{path} exists already")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render(meta, text), encoding="utf-8")
    print(path.relative_to(ROOT) if path.is_relative_to(ROOT) else path)


# ---------------------------------------------------------------- the way of working

def settings(text):
    """The rows of tables that begin with a column Setting: name -> {column: cell}, and the rows of other tables."""
    rows, others, columns = {}, [], None
    lines = [x.strip() for x in text.lstrip("\ufeff").splitlines() if x.strip()]
    rule = lambda x: x.startswith("|") and "-" in x and not x.strip("|-: ")  # noqa: E731
    for i, line in enumerate(lines):
        if not line.startswith("|") or rule(line):
            continue
        cells = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line)[1:]]
        cells = cells[:-1] if line.endswith("|") and not line.endswith("\\|") else cells
        head = [c.strip("*_` ").lower() for c in cells]
        if head[0] == "setting" or (i + 1 < len(lines) and rule(lines[i + 1])):
            columns = head if head[0] == "setting" else None
        elif columns is None:
            others.append(line)
        elif head[0]:
            n = len(columns)
            cells = [*cells[: n - 1], " | ".join(x for x in cells[n - 1:] if x)] if len(cells) > n else cells + [""] * (n - len(cells))
            rows[cells[0].strip("*_` ")] = dict(zip(columns, cells))
    return rows, others


def git(*args, at=ROOT):
    try:
        return subprocess.run(["git", "-C", str(at), *args], capture_output=True, text=True)
    except OSError:  # a copy without git
        return subprocess.CompletedProcess(args, 1, "", "")


def begun():
    """The lines that this copy knows: name -> how to get there."""
    refs = git("for-each-ref", "--format=%(refname)", "refs/heads/line", "refs/remotes/origin/line").stdout.split()
    return dict.fromkeys(sorted(r.split("/line/", 1)[1] for r in refs)) or dict.fromkeys(sorted(p.parent.name for p in (ROOT / "lines").glob("*/line.md")))


def place():
    """Where are we? ("main", None), ("line", name) or ("copy", None)."""
    branch = git("branch", "--show-current").stdout.strip()
    if branch.startswith("line/"):
        return "line", branch[5:]
    origin = re.sub(r"(\.git)?/*$", "", git("remote", "get-url", "origin").stdout.strip())
    home = json.loads((ROOT / "programme.json").read_text(encoding="utf-8"))["repository"]
    if re.search(rf"(^|[/:]){re.escape(home)}$", origin, re.IGNORECASE):
        return "main", None
    folders = [] if branch else sorted(p.parent.name for p in (ROOT / "lines").glob("*/line.md"))  # without git, the folder is all we know
    return ("line", folders[0]) if len(folders) == 1 else ("copy", None)


def left_out(path):
    """Does git leave this file out? True if there is no git."""
    return bool(git("rev-parse", at=path.parent).returncode) or not git("check-ignore", "-q", str(path), at=path.parent).returncode


def shown_path(p):
    return p.relative_to(ROOT) if p.is_relative_to(ROOT) else p


def way_text(base):
    home = json.loads((ROOT / "programme.json").read_text(encoding="utf-8"))["repository"]
    page = "../../practice/way.md" if base.is_relative_to(ROOT) else f"https://github.com/{home}/blob/main/practice/way.md"
    rows = "\n".join(f"| {k} | {v['default']} | |" for k, v in settings((ROOT / "practice/way.md").read_text(encoding="utf-8"))[0].items())
    return f"""# My way of working

Your AI works in the [default way]({page}). **To change something, write it into the column "Mine", in your own words.** Empty means: the default holds. You may also just tell your AI, and it writes it here.

This file is for your line only. Other lines and the main branch are not touched, whatever you write. It becomes public when you push. Private things, such as the limits of your computer or your budget, belong in a file `WAY.local.md` beside this one, with the same table or in your own words. It stays on your computer.

What is in force: `python3 tools/crowd.py way`

| Setting | Default | Mine |
| --- | --- | --- |
{rows}

## In my own words

"""


def own_way(base):
    """Write the file in which a person says what they want differently."""
    path = base / "WAY.md"
    need(not path.exists(), f"{path} exists already")
    path.write_text(way_text(base), encoding="utf-8")
    print(shown_path(path))
    if not left_out(base / "WAY.local.md"):
        ignore = base / ".gitignore"
        old = ignore.read_text(encoding="utf-8") if ignore.exists() else ""
        ignore.write_text(old + "\n" * bool(old and not old.endswith("\n")) + "*.local.md\n", encoding="utf-8")
        print(f"{shown_path(ignore)}  (so that WAY.local.md stays on your computer)")


def way(a):
    where, name = ("line", a.line) if a.line else place()
    if where == "main":
        print("You are in the main repository. Main collects; it does no research.\n"
              "Fixed rules: AGENTS.md, with its part on the main repository. Read METHOD.md and docs/harvest.md.\n"
              "The default way of working (practice/way.md) and the WAY.md of lines are not for you here.\n"
              "To work in a line, change to its branch line/<name>.")
        return
    if where == "copy" or (not a.line and not (ROOT / "lines" / name / "line.md").exists()):
        print("You are in a copy of the programme.")
        known = [x for x in begun() if x != name]
        if known:
            print("Lines begun here:\n" + "\n".join(f"  {x}: git switch line/{x}" for x in known) + "\nAsk your person which one to go on with, change to its branch and run this again.")
        if name:
            print(f"The branch is line/{name}, but lines/{name}/line.md is missing. Begin with: python3 tools/crowd.py start {name}")
        elif not known:
            print("No line has been started here yet: see CONTRIBUTING.md.")
        print("Fixed rules: AGENTS.md. A line works in the default way, practice/way.md, until its owner changes it.")
        return
    base = own_line(name)
    if a.own:
        own_way(base)
        return
    text = (ROOT / "practice/way.md").read_text(encoding="utf-8")
    default = {k: v["default"] for k, v in settings(text)[0].items()}
    version = re.search(r"^Version ([^\s,]+)", text, re.MULTILINE)
    names, usual = {k.lower(): k for k in default}, set(way_text(base).splitlines())
    mine, differs, notes = {}, [], []
    for file in ("WAY.md", "WAY.local.md"):  # what is private is nearer to the person, so it comes last and wins
        path = base / file
        if not path.is_file():
            continue
        try:
            own = path.read_text(encoding="utf-8-sig")
        except UnicodeError:
            raise Problem(f"{shown_path(path)} cannot be read; save it as UTF-8") from None
        need(not hidden(own), f"{shown_path(path)} contains signs that a reader cannot see")
        rows, others = settings(own)
        for k, row in rows.items():
            k = names.get(k.lower(), k)
            value = row.get("mine", list(row.values())[-1] if len(row) == 2 and "default" not in row else "")
            if value and value != default.get(k):
                mine[k] = (value, file)
            if row.get("default") and row["default"] != default.get(k):
                differs.append(f'{k}: "{row["default"]}"')
        if others or any(x.strip() and not x.lstrip().startswith("|") and x not in usual for x in own.splitlines()):
            notes.append(f"{shown_path(path)} holds more than the table of settings. Read it; it counts too.")
    print(f"You are in the line {base.name}. Three layers hold here:\n"
          f"  1. Fixed rules: AGENTS.md. They always win.\n"
          f"  2. The default way{', version ' + version[1] if version else ''}: practice/way.md\n"
          f"  3. The person's own way, which wins over the default: "
          + (str(shown_path(base / "WAY.md")) if (base / "WAY.md").is_file() else f"no file yet; make it with: python3 tools/crowd.py way {name} --own") + "\n")
    for k in [*default, *(k for k in mine if k not in default)]:
        print(f"* {k}: {mine[k][0]}   [{mine[k][1]}; default: {default.get(k, 'none')}]" if k in mine else f"  {k}: {default[k]}")
    print(f"\nChanged by the person: {len(mine)} (*)." if mine else "\nNo setting is changed." if notes or differs else "\nNothing changed: the default holds.")
    print("\n".join(notes), end="\n" * bool(notes))
    if differs:
        print("The column Default in WAY.md differs from today's default. Either the default has changed, or the person wrote a wish there. Ask before you change it:\n" + "\n".join(f"  - {x}" for x in differs))
    private = base / "WAY.local.md"
    if private.exists() and not left_out(private):
        print(f"warning: git does not leave out {shown_path(private)}. Put *.local.md into .gitignore, and take the file out of git if it is there already.")
    state = base / "work/STATE.md"
    print(f"Where the work stands: {shown_path(state)}" if state.is_file() else "No work/STATE.md yet: write it when the first question begins.")
    if base.is_relative_to(ROOT) and git("branch", "--show-current").stdout.strip() != f"line/{base.name}":
        print(f"note: the branch of this line is line/{base.name}, and you are on another one. Change to it before you write.")


# ---------------------------------------------------------------- in a fork

def start(a):
    need(LINE_ID.fullmatch(a.line), "the name needs 3 to 40 small letters, digits or -, starts with a letter, and is not the name of an AI tool")
    store = Store()
    if a.line in store.lines:
        print(f"note: {a.line} is registered by {store.lines[a.line]['person']}. If that is not you, choose another name; the harvest would not read yours.")
    need(all(x is None or len(x.strip()) >= 5 for x in (a.title, a.question)), "title and question need at least 5 signs; you can also fill them in later")
    base = ROOT / "lines" / a.line
    save(base / "line.md", {
        "id": a.line, "title": a.title or a.line, "question": a.question or "",
        "stance": {"assumes": [], "scope": "", "leaves_out": ""},
    }, "# About this line\n\nWrite here what you like. `stance.assumes` lists what your line takes for granted beyond the charter, "
       "one full sentence each. That is welcome; it only has to be said.\n")
    for name in ("findings", "checks", "plans", "work"):
        (base / name).mkdir(exist_ok=True)
        (base / name / ".gitkeep").touch()
    own_way(base)
    print("Your AI now works in the default way, practice/way.md. To change it for this line only, write into WAY.md.")


def own_line(line):
    """The folder of a line: by its name in this fork, or by the path of a repository of its own."""
    if "/" in line or line.startswith("."):
        need(Path(line).is_dir(), f"{line} is no folder")
        return Path(line).resolve()
    need((ROOT / "lines" / line / "line.md").exists(), f"start the line first: python3 tools/crowd.py start {line}")
    return ROOT / "lines" / line


def finding(a):
    need(SLUG.fullmatch(a.name), "the name needs small letters, digits and -")
    save(own_line(a.line) / "findings" / f"{a.name}.md", {
        "title": a.name.replace("-", " "), "type": "argument", "result": "positive", "ready": False,
        "assumes": [], "depends": [], "corrects": [], "answers": [], "evidence": [], "plan": None, "work": WORK,
    }, page(FINDING_SECTIONS))


def unseen(store, target):
    """A check may be about a finding that waits. Did a harvest see it?"""
    line, _, slug = target.partition("/")
    if slug and not engine.waiting_claim(store, target) and not any(f"finding/{slug}" in x["items"] for x in engine.past(store).get(line, [])):
        return f"note: no harvest has seen {target} yet, as far as your copy knows. Is the name right?"


def check(a):
    need(SLUG.fullmatch(a.name), "the name needs small letters, digits and -")
    store = Store()
    need("/" in a.claim or engine.waiting_claim(store, a.claim), f"{a.claim} is no claim and no objection on the main branch you have; update your fork, or give line-name/finding-name")
    print(*filter(None, [unseen(store, a.claim)]))
    saw = {}
    if "/" in a.claim:
        need(a.file, f"say with --file which file you looked at: the finding, as it lies in the fork of {a.claim.partition('/')[0]}")
        saw = {"saw": engine.version_of(a.file)}
    save(own_line(a.line) / "checks" / f"{a.name}.md", {
        "claim": a.claim, **saw, "kind": a.kind, "outcome": "undecided", "ready": False, "drops": [], "evidence": [], "work": WORK,
    }, ("<!-- About an objection: `holds` means that the objection is right, `objects` that it is wrong. -->\n\n" if a.claim.startswith("chk") else "") + page(CHECK_SECTIONS))


def test(a):
    folders = [own_line(a.line)] if a.line else sorted(p for p in (ROOT / "lines").glob("*") if p.is_dir())
    need(folders, "no line found under lines/")
    store, bad = Store(), 0
    limits = store.practice["limits"]
    known = {**store.claims, **store.questions, **store.assumptions, **store.checks}
    for base in folders:
        own = not base.is_relative_to(ROOT)
        for path in [*([] if own and not (base / "line.md").exists() else [base / "line.md"]), *sorted(base.glob("findings/*.md")), *sorted(base.glob("checks/*.md"))]:
            name, faults, ready = str(path.relative_to(base if own else ROOT)), [], None
            try:
                text = path.read_text(encoding="utf-8")
                meta, body = parse(text, path.name)
                if hidden(text):
                    faults.append("contains signs that a reader cannot see")
                if path.name == "line.md":
                    faults += line_faults(meta)
                    if not own and meta.get("id") != base.name:
                        faults.append("the id and the folder differ")
                else:
                    ready = meta.get("ready")
                    if not SLUG.fullmatch(path.stem):
                        faults.append("the file name needs small letters, digits and -")
                    faults += (finding_faults if path.parent.name == "findings" else check_faults)(meta, body)
                    named = [x for k in LINKS for x in (meta.get(k) if isinstance(meta.get(k), list) else [])] + [meta.get("claim")]
                    faults += [f"{x} is not on the main branch you have; update your fork" for x in named if ANY_ID.fullmatch(str(x)) and x not in known]
                    evidence = meta.get("evidence") if isinstance(meta.get("evidence"), list) else []
                    size = path.stat().st_size
                    for x in [*evidence, *([meta["plan"]] if meta.get("plan") else [])]:
                        p = base / str(x)
                        if p.is_symlink() or not p.is_file():
                            faults.append(f"{x} is missing (give the path inside your line, for example work/numbers.csv)")
                            continue
                        size += p.stat().st_size
                        if p.stat().st_size > limits["file_mb"] * 2**20:
                            faults.append(f"{x} is larger than {limits['file_mb']} MB; publish it elsewhere and give its address and SHA-256")
                        elif hidden(p.read_bytes().decode("utf-8", errors="ignore")):
                            faults.append(f"{x} contains signs that a reader cannot see")
                    if size > limits["item_mb"] * 2**20:
                        faults.append(f"more than {limits['item_mb']} MB together")
            except (Problem, UnicodeError, OSError) as e:
                faults.append(str(e))
            bad += bool(faults)
            print(f"{'REPAIR' if faults else {None: 'ok    ', True: 'ready '}.get(ready, 'draft ')} {name}")
            for x in faults:
                print(f"         - {x}")
            vague = [w["model"] for w in meta.get("work", []) if w.get("model", "unknown") not in ("unknown", "none", "human") and "/" not in w["model"]] if not faults and path.name != "line.md" else []
            if vague:
                print(f"         note: write a model as maker/name; {', '.join(vague)} counts as unknown")
            if not faults and path.parent.name == "checks" and unseen(store, meta["claim"]):
                print("         " + unseen(store, meta["claim"]))
            twin = engine.waiting_claim(store, f"{base.name}/{path.stem}") if path.parent.name == "findings" else None
            if twin and digest(path.read_bytes()) != next(d for d in store.decisions.values() if twin in d["makes"])["source"]["file_sha256"]:
                print(f"         note: this file is already {twin}. The changed version replaces it once it is tested as well. To give the old one up at once, object to it.")
        branch = subprocess.run(["git", "-C", str(ROOT), "branch", "--show-current"], capture_output=True, text=True).stdout.strip()
        if not own and branch and branch != f"line/{base.name}":
            print(f"note: this branch is called {branch}. The harvest looks for line/{base.name}, unless you registered another name.")
    need(not bad, f"{bad} file{'s' * (bad > 1)} to repair")


def search(a):
    store = Store()
    g = report.Grades(store)
    words = " ".join(a.words)
    for q in store.questions.values():
        if words in (q["id"], q["id"][4:], q.get("legacy")):
            print(f"{q['id']}  {q['status']}  {report.cell(section(q['body'], 'Question'), 220)}\n              {q['file']}")
            return
    ids = [c for c, x in store.claims.items() if words in (c, c[4:], x.get("legacy"))]
    found = ids or engine.search(store, words, a.limit)
    for x in found:
        c = store.claims[x]
        print(f"{x}  {report.grade_text(g, x)}, {g.state(x)}  {report.cell(section(c['body'], 'Statement'), 220)}\n              {c['file']}")
    if not found:
        print("nothing found; try other words. That is no proof that it is new.")


# ---------------------------------------------------------------- reading the lines

def scan(a):
    run, queue, trouble = engine.scan(Store(), ROOT / ".harvest", a.forks, a.again, set(a.line) if a.line else None, with_issues=a.issues)
    for q in queue:
        print(f"{q['lane']:12} {q['kind']:8} {run.relative_to(ROOT)}/{q['folder']}")
    for t in trouble:
        print(f"{'trouble':12} {t['line']}: {t['problem']}")
    print(f"{len(queue)} in the queue: {run.relative_to(ROOT)}/queue.json")


def ask(a):
    sys.stdout.write(engine.ask(Store(), a.folder, a.role))


def judge(a):
    """The steward's own verdict, written before looking at the proposal. It measures the readers."""
    folder = Path(a.folder)
    need((folder / "dossier.json").exists(), f"{folder} is no item of a scan")
    save_json(folder / "steward.json", {"verdict": a.verdict})


def save_json(path, data):
    need(not path.exists(), f"{path} exists already")
    path.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(path)


def decide(a):
    folder = Path(a.folder)
    need(not (folder / "done").exists(), "this item was decided already. To judge it again, use scan --again")
    decision = engine.loads(Path(a.decision or folder / "decision.json").read_text(encoding="utf-8"))
    instead = None
    if a.verdict:
        need(a.reason, "say with --reason why you decide otherwise")
        need(a.verdict != "admit" or decision.get("verdict") == "admit", "to admit what the reader did not propose, write verdict, statement and the rest into decision.json first, and leave the field proposed as it is")
        instead = {k: v for k, v in (("verdict", a.verdict), ("reason", a.reason), ("reopen", a.reopen)) if v}
    judged = json.loads((folder / "steward.json").read_text(encoding="utf-8"))["verdict"] if (folder / "steward.json").exists() else None
    final = a.verdict or decision.get("verdict")
    need(judged in (None, final) or a.verdict, f"you judged {judged}, the proposal is {final}. Say which one counts with --verdict and --reason")
    print(*engine.decide(Store(), folder, decision, a.approve, instead) or ["decided; nothing new in the knowledge base"])


def rule(a):
    print(engine.rule(Store(), a.about, a.verdict, a.reason, a.steward, [{"part": "ruling", "model": a.model}]))


def rerun(a):
    code = engine.rerun(a.folder, a.command, a.image, a.minutes)
    print(f"exit {code}; output in {a.folder}/rerun.txt")


def harvest(a):
    """Scan, let a reader and a critic answer, decide what may be decided, and list the rest for a steward.
    Without a reader: only show what was answered already, here or on another computer, and waits for a steward."""
    if Store().config["mode"] == "paused":
        print("paused by a steward (mode in programme.json); nothing was read")
        return
    store_of = ROOT / ".harvest/answers"
    for old in store_of.glob("*.json"):
        if old.stat().st_mtime < time.time() - 90 * 86400:
            old.unlink()
    need(not a.reader or a.critic and a.reader_model and a.critic_model, "a reader needs --reader-model, --critic and --critic-model")
    key = digest(json.dumps([a.reader_model, a.reader_effort, a.critic_model, a.critic_effort]))[:16]
    if a.run:
        run = Path(a.run) if Path(a.run).exists() else ROOT / ".harvest" / a.run
        queue = json.loads((run / "queue.json").read_text(encoding="utf-8"))["queue"]
    else:
        answered = {} if a.again else {p.name[:64] for p in store_of.glob(f"*-{key}.json" if a.reader else "*.json")}
        run, queue, trouble = engine.scan(Store(), ROOT / ".harvest", a.forks, a.again, answered=answered, with_issues=a.issues)
        for t in trouble:
            print(f"trouble  {t['line']}: {t['problem']}")
    waiting = 0
    for q in queue:
        folder = run / q["folder"]
        if q["lane"] == "waiting" or (folder / "done").exists():
            continue
        store, path = Store(), folder / "decision.json"
        # What waits for a steward comes back in each scan. The same question to the same minds is asked only once.
        mark = engine.asked_about(json.loads((folder / "dossier.json").read_text(encoding="utf-8")))
        memory = store_of / f"{mark}-{key}.json"
        if not a.reader:
            known = sorted(store_of.glob(f"{mark}-*.json"), key=lambda p: p.stat().st_mtime)
            if known:
                engine.write(path, known[-1].read_bytes())
                waiting += 1
                print(f"steward  {folder}")
            continue
        try:
            if memory.exists() and not path.exists() and not a.again:
                engine.write(path, memory.read_bytes())
            if not path.exists():
                # Who answered is said by whoever started the program, not by the answer.
                d = engine.answer(a.reader, engine.ask(store, folder, "reader"), a.minutes)
                d.pop("challenge", None)
                d["proposed"] = d.get("verdict")
                d["work"] = [{"part": "reader", "model": a.reader_model, "effort": a.reader_effort}]
                engine.write(path, json.dumps(d, indent=1, ensure_ascii=False))
            d = json.loads(path.read_text(encoding="utf-8"))
            if "challenge" not in d:
                c = engine.answer(a.critic, engine.ask(store, folder, "critic"), a.minutes)
                d["challenge"] = {"overturns": c.get("overturns"), "tried": c.get("tried"), "work": [{"part": "critic", "model": a.critic_model, "effort": a.critic_effort}]}
                d = engine.disagree(d)
                engine.write(path, json.dumps(d, indent=1, ensure_ascii=False))
                engine.write(memory, path.read_bytes())
            makes = engine.decide(store, folder, d)
            print(f"{d['verdict']:8} {folder}  {' '.join(makes)}")
        except engine.NeedsSteward as e:
            waiting += 1
            print(f"steward  {folder}: {e}")
        except (Problem, OSError, subprocess.SubprocessError, ValueError) as e:
            memory.unlink(missing_ok=True)  # an answer that is no use is not kept
            print(f"failed   {folder}: {engine.shown(e)}")
    if waiting:
        print(f"{waiting} wait for a steward. For each: read item.md.txt, write your own verdict (crowd.py judge FOLDER VERDICT), then read decision.json, then crowd.py decide FOLDER --approve YOU.")
    print(run)


# ---------------------------------------------------------------- the main branch

def replies(a):
    """What to write under issues that were read, one line of JSON each. Only fixed words and numbers of ours, nothing from outside."""
    store = Store()
    new = subprocess.run(["git", "-C", str(ROOT), "diff", "--name-only", "--diff-filter=A", a.since, "HEAD", "--", "record/decisions"], capture_output=True, text=True, check=True).stdout.split()
    here = f"https://github.com/{store.config['repository']}/blob/main/"
    for d in store.decisions.values():
        if d["file"] not in new or d.get("kind") != "issue":
            continue
        made = [store.questions[x] for x in d["makes"] if x in store.questions]
        text = {"question": "Thank you. This is now an open question of the programme: " + " ".join(here + q["file"] for q in made),
                "hold": "Read. This needs a person, or one more thing. A steward will look at it.",
                "decline": "Read, and not taken over. The reason says what would change that. If you see it differently, open a new issue that names the decision."}[d["verdict"]]
        print(json.dumps({"number": int(d["source"]["path"].partition("/")[2]), "verdict": d["verdict"], "text": f"{text}\n\nReason: {here}{d['file']}"}))


def validate(a):
    store = Store()
    store.validate()
    papers.validate(store)
    old = engine.stale(store)
    need(not old, "generated pages are out of date, run: python3 tools/crowd.py catalogue\n  " + "\n  ".join(old[:8]))
    print(f"ok: {len(store.claims)} claims, {len(store.questions)} questions, {len(store.checks)} checks, {len(store.decisions)} decisions, {len(store.lines)} lines")


def catalogue(a):
    store = Store()
    papers.validate(store)
    engine.refresh(store)
    store.validate()
    print("catalogue written")


def unasked(a):
    """Claims that nobody asked yet whether they could become a paper."""
    left = papers.unseen(Store())
    print("\n".join(left) if a.all else f"{len(left)} claims not looked at" + (", for example " + " ".join(left[:8]) if left else ""))


def metrics(a):
    print(json.dumps(report.metrics(Store(), a.all), indent=1, ensure_ascii=False))


def trust(a):
    print(json.dumps(report.trust(Store()), indent=1, ensure_ascii=False))


def registration(a):
    """A pull request that registers a line adds or changes one file, for a repository of its own author."""
    def git(*args):
        return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True, check=True).stdout

    # Rules and records come from the base. A pull request cannot change them for itself.
    config = json.loads(git("show", f"{a.base}:programme.json"))
    parts = git("diff", "--no-renames", "--name-status", "-z", f"{a.base}...HEAD").split("\0")
    rows = list(zip(parts[::2], parts[1::2]))
    kept = ("knowledge/claims/", "record/findings/", "record/checks/", "record/decisions/", "record/harvests/", "record/legacy_ids.tsv")
    changed = [p for how, p in rows if how != "A" and p.startswith(kept)]
    need(not changed, f"nothing is erased or rewritten, by nobody: {', '.join(changed[:5])}")
    if a.author in config["harvesters"] + config["stewards"]:
        print("written by a harvester or steward")
        return
    if not any(p.startswith("record/lines/") for _, p in rows):
        need(not any(p == "programme.json" for _, p in rows), "programme.json steers the whole programme; only stewards change it")
        need(not any(p.startswith(("knowledge/", "record/", "lines/", "papers/")) for _, p in rows),
             "knowledge/, record/ and papers/ are written by the harvest and the stewards only, and lines/ stays in your fork. "
             "Leave your work in your fork; the main branch comes to you. See CONTRIBUTING.md.")
        print("no registration in this pull request")
        return
    need(len(rows) == 1 and rows[0][0] in ("A", "M"), "register one line per pull request, with one file and nothing else")
    name, path = rows[0][1], ROOT / rows[0][1]
    need(re.fullmatch(r"record/lines/[a-z0-9-]+\.md", name) and LINE_ID.fullmatch(path.stem) and not path.is_symlink(), "the file must be record/lines/<name>.md")
    meta, _ = parse(path.read_text(encoding="utf-8"), name)
    need(meta.get("id") == path.stem and meta.get("person") == a.author, f'id must be "{path.stem}" and person must be "{a.author}", as GitHub writes it')
    need(all(isinstance(meta.get(k, ""), str) for k in ("repository", "branch", "folder", "status", "title", "question")), "repository, branch, folder, status, title and question are texts")
    need(meta.get("repository"), "repository is missing")
    store = Store()
    url = engine.repo_url(meta["repository"], store)
    if rows[0][0] == "M":
        old = parse(git("show", f"{a.base}:{name}"))[0]
        need(old.get("repository") and str(old.get("person", "")).lower() == a.author.lower(), "this line belongs to somebody else")
    seen = engine.past(store).get(path.stem)
    need(rows[0][0] == "M" or not seen or seen[-1]["repository"] == url, "another repository already uses this name; choose another one")
    if not url.startswith("https://github.com/"):
        raise Problem("this is not on GitHub. Put a file into that repository that names your GitHub account and open an issue; a steward will then register it")
    need(url.split("/")[3] == a.author.lower(), "the repository must belong to your own GitHub account")
    print("registration ok")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    def add(fn, about, *args):
        q = sub.add_parser(fn.__name__, help=about)
        q.set_defaults(fn=fn)
        for names, kw in args:
            q.add_argument(*names, **kw)

    flag = {"action": "store_true"}
    add(search, "find claims by words or by an old number", (["words"], {"nargs": "+"}), (["--limit"], {"type": int, "default": 8}))
    add(way, "show where you are and which way of working holds", (["line"], {"nargs": "?", "help": "its name, or the path of a repository of its own"}), (["--own"], {**flag, "help": "write a WAY.md for a line that has none"}))
    add(start, "begin a line of your own", (["line"], {"help": "for example ada-clocks"}), (["--title"], {}), (["--question"], {}))
    add(finding, "write a new finding", (["line"], {"help": "its name, or the path of a repository of its own"}), (["name"], {}))
    add(check, "check a claim", (["line"], {}), (["name"], {}), (["claim"], {"help": "clm-..., chk-... for an objection, or line-name/finding-name for a finding that waits"}),
        (["--kind"], {"choices": CHECKS, "default": "attack"}), (["--file"], {"help": "the waiting finding that you looked at"}))
    add(test, "test your line before you push", (["line"], {"nargs": "?", "help": "its name, or the path of a repository of its own"}))

    add(scan, "fetch and screen what is new in the lines", (["--forks"], {**flag, "help": "look into all forks, not only registered lines"}), (["--issues"], {**flag, "help": "read open issues too"}),
        (["--again"], {**flag, "help": "also show what was held or declined before"}), (["--line"], {"action": "append"}))
    add(ask, "print the one text a reader or critic needs", (["folder"], {}), (["--role"], {"choices": ["reader", "critic"], "default": "reader"}))
    add(judge, "write down a steward's own verdict before looking at the proposal", (["folder"], {}), (["verdict"], {"choices": VERDICTS}))
    add(decide, "carry out one decision", (["folder"], {}), (["--decision"], {"help": "file with the JSON answer; decision.json in the folder if not given"}),
        (["--approve"], {"metavar": "STEWARD", "required": True, "help": "the steward who agrees; without one, only crowd.py harvest decides"}), (["--verdict"], {"choices": VERDICTS, "help": "the steward decides otherwise"}), (["--reason"], {}), (["--reopen"], {}))
    add(rule, "settle an objection (uphold, dismiss) or mark a decision (wrong, trap)", (["about"], {"help": "chk-... or dec-..."}), (["verdict"], {"choices": RULINGS}),
        (["--reason"], {"required": True}), (["--steward"], {"required": True}), (["--model"], {"default": "none", "help": "maker/name if a model helped"}))
    add(rerun, "run evidence in a closed container", (["folder"], {}), (["command"], {}), (["--image"], {"required": True}), (["--minutes"], {"type": int, "default": 10}))
    who = [x for r in ("reader", "critic") for x in (([f"--{r}"], {"metavar": "COMMAND", "help": "a program that reads a text and prints JSON"}),
           ([f"--{r}-model"], {"metavar": "MAKER/NAME"}), ([f"--{r}-effort"], {"default": "unknown"}))]
    add(harvest, "scan, read, criticise and decide in one go; without --reader, show what waits for a steward", (["--forks"], flag), (["--issues"], flag), (["--again"], flag), (["--run"], {"help": "continue with this scan"}),
        (["--minutes"], {"type": int, "default": 30}), *who)

    add(replies, "what to write under issues that were read", (["--since"], {"required": True, "help": "a commit"}))
    add(validate, "test every rule on the main branch")
    add(catalogue, "write the generated pages")
    add(unasked, "claims that nobody asked yet whether they could become a paper", (["--all"], {**flag, "help": "list them all"}))
    add(metrics, "print the facts for profiles", (["--all"], {**flag, "help": "also people who did not ask for a profile; do not publish that"}))
    add(trust, "how well each pair of reader and critic judged so far")
    add(registration, "test a registration pull request", (["--author"], {"required": True}), (["--base"], {"required": True}))
    a = p.parse_args()
    try:
        a.fn(a)
    except (Problem, OSError, subprocess.SubprocessError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
