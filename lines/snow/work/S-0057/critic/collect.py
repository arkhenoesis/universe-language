"""Mean of the chance runs. usage: python3 -I collect.py FILES"""
import sys, re
D, H = {}, {}
for p in sys.argv[1:]:
    for l in open(p):
        if "worlds;" in l: h = l.split("; middle")[0]; H.setdefault(h, []).append(l.split("middle ratio")[1].strip()); continue
        m = re.match(r"\s+(.*?)\s+says T>A ([\d.]+)\s+says A>T ([\d.]+)\s+either ([\d.]+)\s+own sd ([\d.]+)", l)
        if m: D.setdefault(h, {}).setdefault(m[1], []).append([float(x) for x in m.groups()[1:]])
for h in D:
    print(h, "x", len(sys.argv) - 1, "| middle ratio, true sd:", H[h])
    for k, v in D[h].items(): print("   %-34s T>A %.3f  A>T %.3f  either %.3f  own sd %.3f" % (k, *[sum(c) / len(c) for c in zip(*v)]))
