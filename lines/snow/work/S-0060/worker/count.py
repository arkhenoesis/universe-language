"""How many stations fit? From site lists only (no values). Args: folder of lists, folder of practice stations."""
import sys, glob, os, collections
S = collections.defaultdict(dict); T = {}
for f in glob.glob(sys.argv[1] + "/*.rdb"):
    for l in open(f, errors="ignore"):
        p = l.rstrip("\n").split("\t")
        if len(p) < 24 or p[12] != "dv": continue
        k = (p[13], p[14]); S[p[1]][k] = max(S[p[1]].get(k, 0), int(p[23] or 0)); T[p[1]] = os.path.basename(f)[:2]
b = lambda s, q: max(S[s].get((q, x), 0) for x in ("00003", "00008"))
base = [s for s in S if S[s].get(("00060", "00003"), 0) > 3000 and b(s, "00010") >= 1000]
seen = {os.path.basename(x)[:-2] for x in glob.glob(sys.argv[2] + "/*.q")}
for q, n in (("63680", "turbidity"), ("00300", "oxygen"), ("00095", "salt")):
    g = [s for s in base if b(s, q) >= 1000]
    print(n, len(g), "not opened:", len(set(g) - seen), "days:", sum(b(s, q) for s in g), collections.Counter(T[s] for s in g).most_common())
