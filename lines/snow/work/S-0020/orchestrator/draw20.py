"""S-0020, smaller version: draw 20 of the 65 core pages (seed 20) and lay page and record side by side, outside the repository.
Usage: draw20.py --repo R --records F --out OUT   (uses load() and the lists of the worker's draw.py)"""
import argparse, hashlib, os, random
# the worker's draw.py runs as soon as it is imported, so take only its lists and its function load()
text = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../worker/draw.py")).read(); W = {}
exec(text[:text.index("\ndef pool(")], W)
a = argparse.ArgumentParser(); [a.add_argument(x, required=True) for x in ("--repo", "--records", "--out")]
a.add_argument("--first", type=int, default=1); a.add_argument("--last", type=int, default=20); a = a.parse_args()
C = W["load"](a.repo, a.records)
pool = sorted(k for k, c in C.items() if c["core"] and c["good"] and c["size"] < 1e6 and k not in W["SEEN_CORE"])
order = random.Random(20).sample(pool, len(pool)); os.makedirs(a.out, exist_ok=True); h = hashlib.sha256()
for i, k in list(enumerate(order, 1))[a.first - 1:a.last]:
    c = C[k]; page = f"TITLE: {c['title']}\nKIND: {c['type']}\n\nSTATEMENT: {c['statement']}\n\nSCOPE: {c['scope']}\n\nASSUMES: {c['assumes']}\n\n(This claim is part {c['legacy']} of the record.)\n"
    rec = open(c["file"], "rb").read(); open(f"{a.out}/{i:02d}-page.txt", "w").write(page); open(f"{a.out}/{i:02d}-record.txt", "wb").write(rec); h.update(page.encode() + rec)
    print(f"{i:02d} {k} | record {len(rec)} bytes")
print("pages in the pool", len(pool), "| bytes together", sum(C[k]["size"] for k in order[a.first - 1:a.last]), "| sha256 of all packets", h.hexdigest())
