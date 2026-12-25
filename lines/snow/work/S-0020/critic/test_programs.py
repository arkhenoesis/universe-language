#!/usr/bin/env python3
"""Critic of S-0020: try draw.py and check_quotes.py on an invented repository. Everything is invented and removed at the end."""
import hashlib, json, os, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(here, "..", "worker")
src = open(os.path.join(W, "draw.py")).read()
grab = {}
exec(src[src.index("SEEN_CORE"):src.index("READERS")], grab)
SC, SO, RB = grab["SEEN_CORE"], grab["SEEN_OTHER"], grab["READ_BEFORE"]
run = lambda *a: subprocess.run([sys.executable, "-I", *a], capture_output=True, text=True)

with tempfile.TemporaryDirectory(dir=here) as T:
    repo, rec, out = (os.path.join(T, x) for x in ("repo", "rec", "out"))
    os.makedirs(f"{repo}/knowledge/claims/t"); os.makedirs(f"{repo}/knowledge/assumptions"); os.makedirs(rec)
    ids = [(i, True) for i in SC] + [(i, False) for i in SO + RB]
    ids += [(f"clm-core{n:04d}", True) for n in range(65)] + [(f"clm-othr{n:04d}", False) for n in range(60)]
    for n, (i, core) in enumerate(ids):
        text = f"# Record {n}\n\nThe lamp {n} is **not** bright when it is cold. The rule holds only if the door {n} is shut.\nIt’s 3 − 1 = 2 here.\n"
        open(f"{rec}/r{n}.md", "w").write(text)
        head = dict(id=i, core=core, type="measurement" if n % 3 == 0 else "argument", legacy=f"X-{n}", assumes=[],
                    source={"path": f"r{n}.md", "sha256": hashlib.sha256(text.encode()).hexdigest()})
        open(f"{repo}/knowledge/claims/t/{i}.md", "w").write("---\n" + "".join(f"{k}: {json.dumps(v)}\n" for k, v in head.items())
            + f"---\n\n# Lamp {n}\n\n## Statement\n\nThe lamp {n} is bright.\n\n## Scope\n\nOne lamp in a room" + " with a door" * (n % 9) + ".\n")
    base = [l.split()[1] for l in run(f"{W}/draw.py", "bases", "--repo", repo, "--records", rec, "--seed", "5").stdout.splitlines()]
    form = lambda s: {"title": "Lamp", "statement": s, "scope": "One lamp in a room."}
    num = lambda i: [x for x, _ in ids].index(i)
    ctl = {i: {"kind": "calculated" if k == 0 else "condition", "false_conclusion": "x", "record_quote": f"The rule holds only if the door {num(i)} is shut.",
               "repaired": form("The lamp is bright, by a calculation."), "cut": form("The lamp is bright, as measured.")} for k, i in enumerate(base[:12])}
    json.dump(ctl, open(f"{T}/c.json", "w"))
    r = run(f"{W}/draw.py", "packets", "--repo", repo, "--records", rec, "--seed", "5", "--controls", f"{T}/c.json", "--out", out)
    print("packets:", r.stdout.strip() or r.stderr[-300:])
    key = json.load(open(f"{out}/key/key.json"))
    pages = {n: open(f"{out}/readers/reader{n[0]}/{n}-page.txt").read() for n in key}
    recs = {n: open(f"{out}/readers/reader{n[0]}/{n}-record.txt").read() for n in key}
    print("claim number or the words core, cut, repaired in a page:", sum(any(w in p for w in ("clm-", "core", "cut", "repaired")) for p in pages.values()))
    print("both forms of one claim at one reader:", sum(key[a]["claim"] == key[b]["claim"] and a[0] == b[0] for a in key for b in key if a < b))
    print("key readable two folders up from a reader's files:", os.path.isfile(f"{out}/readers/reader1/../../key/key.json"))
    twice = [n for n in key if sum(recs[m] == recs[n] for m in key) > 1]
    print("items whose record turns up twice:", len(twice), " sorts:", sorted({key[n]["sort"] for n in twice}), " (a judge who sees all can sort controls by this)")
    k0 = base[0]; print("KIND line of the control 'as measured' whose claim is", [l for n, p in pages.items() if key[n] == {"claim": k0, "sort": "cut"} for l in p.splitlines() if l.startswith("KIND")])
    r2 = run(f"{W}/draw.py", "packets", "--repo", repo, "--records", rec, "--seed", "5", "--controls", f"{T}/c.json", "--out", out + "2")
    print("same seed and controls give the same key:", open(f"{out}/key/key.json").read() == open(f"{out}2/key/key.json").read())

    n1 = sorted(key)[0]; no = recs[n1].split("Record ")[1].split("\n")[0]; P = pages[n1].split("STATEMENT: ")[1].split("\n")[0]
    tests = [("true quote", P, f"The rule holds only if the door {no} is shut.", True),
             ("invented record quote", P, "The rule never holds on a Monday.", False),
             ("invented page quote", "The lamp is always green.", f"The rule holds only if the door {no} is shut.", False),
             ("condition cut off the end", P, "The rule holds", False),
             ("negation cut off", P, "bright when it is cold.", False),
             ("middle left out, no mark", P, "The rule holds only if the door is shut.", False),
             ("two words", "bright.", "is shut", False),
             ("heading, not a sentence", "One lamp", f"Record {no}", False),
             ("plain ' and - for the typeset signs", P, "It's 3 - 1 = 2 here.", True)]
    os.makedirs(f"{out}/answers")
    for n in key: json.dump({"hits": []}, open(f"{out}/answers/{n}.json", "w"))
    json.dump({"hits": [{"page_quote": p, "record_quote": q} for _, p, q, _ in tests]}, open(f"{out}/answers/{n1}.json", "w"))
    r = run(f"{W}/check_quotes.py", out, "5"); print(r.stdout.strip() or r.stderr[-300:])
    kept = {h["hit"] for h in json.load(open(f"{out}/judge.json"))}
    for k, (name, _, _, want) in enumerate(tests, 1):
        got = f"{n1}/{k}" in kept
        print(f"   {name:38s} passed: {got!s:5s} should pass: {want!s:5s} {'' if got == want else '<-- WRONG'}")
