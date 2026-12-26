"""Counts of gaps and codes at the practice stations. Flow codes are counted by gap, never the size of flow. Args: folder"""
import sys, collections; from load import *
S = load(sys.argv[1]); C = collections.Counter
print("stations", len(S)); L = []; qt = {k: C() for k in ("lost", "there")}; tx = C(); tcode = C(); wd = C(); dom = C(); mo = C(); mom = C(); one = C(); rows = []; both = C(); shortwin = 0
for s, x in S.items():
    has = ~np.isnan(x["t"])
    if has.sum() < 1000: print("falls out (<1000 days):", s, has.sum()); continue
    o, g = gaps(has); hw = ~np.isnan(x["w"]); lost = np.flatnonzero(o == 1); L += [(s, a, n) for a, n in g]
    for i in np.flatnonzero(o < 2):
        k = "lost" if o[i] == 1 else "there"; c = "no flow value" if np.isnan(x["q"][i]) else ("e" if "e" in x["qc"][i].lower() else "plain")
        qt[k][c] += 1; mom[CM[i]] += 1
        if x["ttxt"][i]: tx[(k, x["ttxt"][i])] += 1
        if k == "there": tcode[x["tc"][i]] += 1
        else: both["temperature there" if hw[i] else "temperature lost too"] += 1; mo[CM[i]] += 1
    for a, n in g:
        if n <= 30: wd[WD[a]] += 1; dom[DATES[a].strftime("%m-%d")] += 1
        if n == 1: one[WD[a]] += 1
    rows.append((len(lost), (o < 2).sum(), s, sum(n for _, n in g if n > 30), len(x["nser"])))
n = np.array([l for _, _, l in L]); print("gaps", len(n), "1-30:", (n <= 30).sum())
for a, b in ((1, 1), (2, 3), (4, 7), (8, 14), (15, 30), (31, 90), (91, 200), (201, 99999)): m = (n >= a) & (n <= b); print(f"length {a}-{b}: gaps {m.sum()} days {n[m].sum()}")
for k in qt: t = sum(qt[k].values()); print("flow on", k, "days", t, {c: f"{v} = {100*v/t:.2f}%" for c, v in qt[k].items()})
print("text in place of turbidity", tx.most_common(8)); print("turbidity codes", tcode.most_common(8)); print("lost turbidity days:", both)
print("start by weekday Mon..Sun", [wd[i] for i in range(7)], "one-day gaps", [one[i] for i in range(7)])
print("commonest start dates", dom.most_common(6)); print("lost % by month", [round(100 * mo[m] / mom[m], 1) for m in range(12)])
rows.sort(reverse=True); T = sum(r[0] for r in rows); print("share of lost days in the 5 worst stations", round(sum(r[0] for r in rows[:5]) / T, 2), "stations with >1 turbidity series", sum(r[4] > 1 for r in rows))
