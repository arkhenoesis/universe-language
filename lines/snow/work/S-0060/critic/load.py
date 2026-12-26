"""Reads the critic's files for the practice stations. Gives, per station: flow, flow code, turbidity (days that are there), presence, codes.
SAFE RULE: nothing here compares flow with lost days."""
import glob, numpy as np, datetime as dt, collections
E0 = dt.date(1990, 1, 1); N = (dt.date(2026, 9, 30) - E0).days + 1
DATES = [E0 + dt.timedelta(i) for i in range(N)]
CM = np.array([d.month - 1 for d in DATES]); YR = np.array([d.year for d in DATES]); WD = np.array([d.weekday() for d in DATES]); DOM = np.array([d.day for d in DATES])
def load(folder):
    S = {}
    for f in sorted(glob.glob(folder + "/*.rdb")):
        hd = None
        for l in open(f):
            if l[0] == "#": continue
            p = l.rstrip("\n").split("\t")
            if p[0] == "agency_cd": hd = p; continue
            if p[0] != "USGS" or not hd: continue
            s = S.get(p[1])
            if s is None:
                s = S[p[1]] = dict(q=np.full(N, np.nan), t=np.full(N, np.nan), w=np.full(N, np.nan), qc=[""] * N, tc=[""] * N, qtxt=[""] * N, ttxt=[""] * N, nser=set())
            i = (dt.date.fromisoformat(p[2]) - E0).days
            for j in range(3, len(hd), 2):
                if j >= len(p) or p[j] == "": continue
                k = hd[j].split("_")[1]; c = p[j + 1] if j + 1 < len(p) else ""
                try: v = float(p[j])
                except ValueError: v = None
                a, cc, tx = {"00060": ("q", "qc", "qtxt"), "63680": ("t", "tc", "ttxt"), "00010": ("w", None, None)}[k]
                if k == "63680": s["nser"].add(hd[j])
                if v is None:
                    if tx: s[tx][i] = p[j]
                elif np.isnan(s[a][i]):
                    s[a][i] = v
                    if cc: s[cc][i] = c
    return S
def gaps(has, lim=30):
    """0 there, 1 lost (gap of 1..lim days between two days that are there), 2 outside; list of (start, length)."""
    d = np.flatnonzero(has); o = np.zeros(N, int); g = []
    if len(d) == 0: return o + 2, g
    for a, b in zip(d[:-1], d[1:]):
        if b - a > 1: g.append((a + 1, b - a - 1)); o[a+1:b] = 1 if b - a - 1 <= lim else 2
    o[:d[0]] = 2; o[d[-1]+1:] = 2; return o, g
