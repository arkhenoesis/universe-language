#!/usr/bin/env python3
"""Critic of S-0020: can a control be told from a core page without reading? Numbers only, no text is shown.
tells.py REPO RECORDS"""
import collections, os, random, re, statistics as st, sys
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../worker/draw.py")).read().split("p = argparse")[0]
ns = {}; exec(src, ns)
c = ns["load"](sys.argv[1], sys.argv[2]); core = ns["pool"](c)[1]
sets = [ns["bases"](c, s) for s in range(200)]; ba = [i for s in sets for i in s]
for name, g in (("core, to be counted", core), ("bases, 200 seeds", ba)):
    w = sorted(ns["words"](c[i]) for i in g); z = [c[i]["size"] for i in g]
    print(f"{name}: words middle {st.median(w):.0f}, range {w[0]}-{w[-1]}; record bytes middle {st.median(z):.0f}, over 20000: {100*sum(x>20000 for x in z)/len(z):.0f}%; "
          f"with an assumption line: {100*sum(bool(c[i]['assumes']) for i in g)/len(g):.0f}%")
    t = collections.Counter(c[i]["type"] for i in g); print("   kinds:", {k: f"{100*v/len(g):.0f}%" for k, v in t.most_common()})
f = collections.Counter(c[i]["path"] for i in core); print("core pages that share a record with another core page:", sum(v for v in f.values() if v > 1), "of", len(core))
