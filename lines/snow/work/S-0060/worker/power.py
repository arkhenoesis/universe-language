"""Noise and power for S-0060. Flow and presence of the sensor value are ONLY compared after the flow
was moved by 1 or more whole years, so the true answer is never computed or printed.
R = share of flood days that are lost / share of other days that are lost.
Flood day: top 5 % of flow of its station and calendar month. Lost: gaps of 1 to 30 days between two present days.
Args: folder."""
import sys, os, glob, numpy as np, datetime as dt
rng = np.random.default_rng(60); D = sys.argv[1]; E0 = dt.date(1990, 1, 1)
N = (dt.date(2026, 9, 30) - E0).days + 1
day = lambda s: (dt.date.fromisoformat(s) - E0).days
mon = np.array([(E0 + dt.timedelta(i)).year * 12 + (E0 + dt.timedelta(i)).month - 1 for i in range(N)]); cm = mon % 12
def gaps(has):
    d = np.flatnonzero(has); o = np.zeros(N, int); g = []
    for a, b in zip(d[:-1], d[1:]):
        if b - a > 1: g.append((a + 1, b - a - 1)); o[a+1:b] = 1 if b - a - 1 <= 30 else 2
    o[:d[0]] = 2; o[d[-1]+1:] = 2; return o, g
st = []
for f in sorted(glob.glob(D + "/*.q")):
    s = os.path.basename(f)[:-2]; q = np.full(N, np.nan)
    for l in open(f): a, x = l.split(); q[day(a)] = float(x)
    P = {}
    for p in ("63680", "00010"):
        h = np.zeros(N, bool)
        for l in open(f"{D}/{s}.{p}.has"): h[day(l.strip())] = True
        if h.sum() >= 1000: P[p] = gaps(h)
    if len(P) == 2: st.append((s, q, P))
def flood(q, use):
    o = np.zeros(N, bool)
    for m in range(12):
        i = np.flatnonzero(use & (cm == m) & ~np.isnan(q))
        if len(i) >= 40: o[i[np.argsort(-q[i] + 1e-9 * rng.random(len(i)))[:max(1, int(.05 * len(i)))]]] = True
    return o
def shifted(q, k): return np.roll(q, int(round(k * 365.25)))
def count(o, q):
    use = (o < 2) & ~np.isnan(q); F = flood(q, use); L = o == 1
    return (F & L).sum(), F.sum(), (~F & L & use).sum(), (~F & use).sum(), F
def ratio(t):
    t = np.array(t, float); a = t.sum(0); return (a[0] / a[1]) / (a[2] / a[3])
print("stations with both:", len(st))
for p in ("63680", "00010"):
    w = [P[p][0] for _, _, P in st]; g = np.concatenate([[n for _, n in P[p][1]] for _, _, P in st])
    lost = [(o == 1).sum() / (o < 2).sum() for o in w]
    print(p, "days in window", sum((o < 2).sum() for o in w), "lost share all", round(sum((o == 1).sum() for o in w) / sum((o < 2).sum() for o in w), 4),
          "by station min/median/max", np.round([min(lost), np.median(lost), max(lost)], 4), "gaps 1-30 d:", (g <= 30).sum(), "median length", np.median(g[g <= 30]), "longer gaps", (g > 30).sum())
def world(p, true, boot=True):
    t = []
    for s, q, P in st:
        o = P[p][0]; k = rng.integers(1, 20) * rng.choice([-1, 1]); qq = shifted(q, k)
        if true > 1:  # plant: some gaps are moved so that they begin on a flood day
            use = (o < 2) & ~np.isnan(qq); F = np.flatnonzero(flood(qq, use)); L0 = (o == 1).sum(); o = o.copy()
            if len(F) and L0:
                g = [x for x in P[p][1] if x[1] <= 30]; share = PL[true]
                for a, n in g:
                    if rng.random() < share:
                        b = rng.choice(F)
                        if (o[b:b+n] < 2).all() and b + n < N: o[a:a+n] = 0; o[b:b+n] = 1
        t.append(count(o, qq)[:4])
    t = np.array(t, float); r = ratio(t)
    b = [ratio(t[rng.integers(0, len(t), len(t))]) for _ in range(200)] if boot else [r]
    return r, *np.percentile(b, [2.5, 97.5])
PL = {1: 0, 1.5: .06, 2: .12, 3: .25}
for p in ("63680", "00010"):
    for T in PL:
        x = np.array([world(p, T) for _ in range(120)])
        print(p, "moved share", PL[T], "R mean", round(x[:, 0].mean(), 2), "middle 95%", np.round(np.percentile(x[:, 0], [2.5, 97.5]), 2),
              "interval above 1:", round((x[:, 1] > 1).mean(), 2), "above 1.25:", round((x[:, 1] > 1.25).mean(), 2), "below 1.25:", round((x[:, 2] < 1.25).mean(), 2), "below 1:", round((x[:, 2] < 1).mean(), 2), flush=True)
