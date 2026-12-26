"""S-0059, a plain second way to the gaps; shares no code with run.py. Mean of each weekday, then one wave through the seven means.
python3 plain.py FOLDER practice|new"""
import sys, math, datetime
from collections import defaultdict
D, mode = sys.argv[1:3]; ONE = datetime.timedelta(1); d8 = datetime.date.fromisoformat
lo, hi = (d8("1986-10-01"), d8("2007-09-30")) if mode == "practice" else (d8("2007-10-01"), d8("2026-09-30"))
flow = defaultdict(dict)
for l in open(D+"/critic/flow.rdb"):
    c = l.split("\t")
    if c[0] == "USGS" and len(c) > 3 and c[3].strip():
        try: flow[c[1]][d8(c[2])] = float(c[3])
        except ValueError: pass
def pairs(name):
    return {d8(a): float(b) for a, b in (l.split() for l in open(name) if len(l.split()) == 2)}
bad = set()
for s, top, before, after in (("09380000", 25000, 3, 7), ("09402000", 300, 1, 2), ("09403850", 300, 1, 2)):
    for t, v in flow[s].items():
        if v > top: bad |= {t+k*ONE for k in range(-before, after+1)}
def rest(x):
    """log minus the mean of the seven days round it, wild days out"""
    x = {t: math.log(v) for t, v in x.items() if v > 0 and lo <= t <= hi}; o = {}
    for t in x:
        w = [x.get(t+k*ONE) for k in range(-3, 4)]
        if None not in w: o[t] = x[t]-sum(w)/7
    a = sorted(abs(v) for v in o.values()); m = 5*1.4826*a[len(a)//2]; return {t: v for t, v in o.items() if abs(v) <= m}
def wave(x, days):
    """cosine and sine part through the seven weekday means"""
    p = [[] for _ in range(7)]
    for t in days: p[t.weekday()].append(x.get(t, 0))
    m = [sum(v)/len(v) for v in p]; return [2/7*sum(m[k]*f(2*math.pi*k/7) for k in range(7)) for f in (math.cos, math.sin)]
peak = lambda w: math.atan2(w[1], w[0])*7/2/math.pi
lees = rest(pairs(D+("/canyon/09380000.00095" if mode == "practice" else "/salt_practice/09380000.c")))
for mile, s in ((87, "09402500"), (166, "09404120"), (226, "09404200")):
    if mode == "practice" and mile == 166: continue
    q = rest(flow[s] if mile != 166 else pairs(f"{D}/canyon_new/{s}.flow")); c = rest(pairs(f"{D}/canyon/{s}.00095" if mode == "practice" else f"{D}/canyon_new/{s}.salt")); o = []
    for out in (False, True):
        days = [t for t in q if t in c and not (out and (t in bad or d8("2010-10-01") <= t <= d8("2011-09-30")))]
        a, b, l = wave(q, days), wave(c, days), wave(lees, days); turn = 2*math.pi*mile/47/7
        e = [b[0]-.87*(l[0]*math.cos(turn)-l[1]*math.sin(turn)), b[1]-.87*(l[1]*math.cos(turn)+l[0]*math.sin(turn))]
        for w in (b, e): o.append((peak(w)-peak(a)-3.5+3.5) % 7-3.5)
        o.append(len(days))
    print("mile %d: all days, mark in %.2f, out %.2f (%d days) | days out as locked, mark in %.2f, out %.2f (%d days)" % (mile, *o))
