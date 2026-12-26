"""How the 305 fitting stations cluster: from site lists only. Args: lists, practice list, out file (test list)"""
import sys, glob, os, collections
S = collections.defaultdict(dict); I = {}
for f in glob.glob(sys.argv[1] + "/*.rdb"):
    for l in open(f, errors="ignore"):
        p = l.rstrip("\n").split("\t")
        if len(p) < 24 or p[12] != "dv": continue
        k = (p[13], p[14]); S[p[1]][k] = max(S[p[1]].get(k, 0), int(p[23] or 0)); I[p[1]] = (p[11], os.path.basename(f)[:2], p[3], p[0], p[2])
b = lambda s, q: max(S[s].get((q, x), 0) for x in ("00003", "00008"))
g = sorted(s for s in S if S[s].get(("00060", "00003"), 0) > 3000 and b(s, "00010") >= 1000 and b(s, "63680") >= 1000)
seen = set(open(sys.argv[2]).read().split()); C = collections.Counter
for nm, G in (("all", g), ("practice", [s for s in g if s in seen]), ("test", [s for s in g if s not in seen])):
    print(nm, len(G), {f"HUC{n}": len({I[s][0][:n] for s in G}) for n in (2, 4, 6, 8)}, "largest HUC4", C(I[s][0][:4] for s in G).most_common(5), "types", C(I[s][2] for s in G), "agency", C(I[s][3] for s in G), "states", len({I[s][1] for s in G}))
t = [s for s in g if s not in seen]; pb = {I[s][0][:4] for s in seen if s in I}; p8 = {I[s][0][:8] for s in seen if s in I}
print("test stations in a HUC4 of a practice station:", sum(I[s][0][:4] in pb for s in t), "in the same HUC8:", sum(I[s][0][:8] in p8 for s in t), "below-dam or canal words in the name:", sum(any(w in I[s][4].upper() for w in ("DAM", "CANAL", "BLW LAKE", "TAILWATER", "RESERVOIR")) for s in t))
open(sys.argv[3], "w").write("".join(f"{s} {I[s][1]} {I[s][0]}\n" for s in t))
open(sys.argv[4], "w").write("".join(f"{s} {I[s][1]} {I[s][0]}\n" for s in sorted(seen)))
