"""S-0038: draw five core pages, seed 381. Usage: draw.py --repo R --records F [--n 5]
Prints ids only. F is the folder with the founding records; it is only read."""
import argparse, glob, hashlib, json, os, random, re
a = argparse.ArgumentParser(); [a.add_argument(x, required=True) for x in ("--repo", "--records")]
a.add_argument("--n", type=int, default=5); a = a.parse_args()
C = {}
for p in glob.glob(os.path.join(a.repo, "knowledge/claims/*/*.md")):
    head = open(p, encoding="utf-8").read().split("---", 2)[1]
    f = lambda k: json.loads((re.search(rf"^{k}: (.*)$", head, re.M) or [0, "null"])[1])
    s = f("source") or {}; r = os.path.join(a.records, s.get("path") or "")
    good = os.path.isfile(r) and hashlib.sha256(open(r, "rb").read()).hexdigest() == s.get("sha256")
    C[f("id")] = dict(core=f("core"), corrects=f("corrects") or [], good=good)
listed = set(re.findall(r"^\| (clm-\w+)", open(os.path.join(a.repo, "lines/snow/work/S-0020/repairs.md"), encoding="utf-8").read(), re.M))
fixed = {x for c in C.values() for x in ([c["corrects"]] if isinstance(c["corrects"], str) else c["corrects"])}
core = {k for k, c in C.items() if c["core"]}
pool = sorted(k for k in core if C[k]["good"] and k not in listed and k not in fixed)
print("pages", len(C), "| core", len(core), "| core on the list", len(core & listed), "| core corrected", len(core & fixed),
      "| core without record", sorted(k for k in core if not C[k]["good"]), "| pool", len(pool))
for i, k in enumerate(random.Random(381).sample(pool, a.n), 1): print(i, k)
