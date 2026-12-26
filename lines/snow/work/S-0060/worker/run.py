"""S-0060, the one program. Rules: critic/plan_attack.md, section 8.
  run.py check  PRACTICE_RDB PRACTICE_LIST TEST_LIST     flow moved by whole years only; my functions beside the critic's
  run.py open   RDB LIST TYPES PRACTICE_LIST STAGE       STAGE: count | R | B | MW | checks | look
LIST: lines "station state basin-number". TYPES: folder with site lists (tidal, canal, ditch are left out), or "-".

Readings settled before any test station was asked for (the plan leaves them open):
 a. Window day: turbidity there, or in a gap of 1 to 30 days between two days with turbidity. Longer gaps are outside.
 b. Flood day: floor(5 % of n) largest flows, at least 1, among the n window days with flow of station and month; ties: earlier day first;
    months with n < 40 have no flood day, their days count as other days (the critic's engine).
 c. Window days without flow are in neither class. Days before the first and after the last value are outside.
 d. Several series: the first column that has a number (the critic's loader); flow: daily mean (00003) before median. -999999 is no number.
 e. R and B: counts summed over stations. M, W: sum over stations of the share of mud (water) on lost days / sum of the shares of days lost.
 f. Mud: exp(straight line in log flow + yearly wave), fitted on days there, not above the station's largest value, times flow; zero at flow <= 0.
 g. Interval: 2.5 and 97.5 % of 2,000 draws of basins, seed 60.
 h. "Crosses 1" for a check: its interval holds 1, or it lies on the other side of 1 than R.
 i. Largest basin: the one with most stations; the one with most lost days is told too. Ten largest: most lost days. Winter: without December to February.
"""
import sys, glob, os, datetime as dt, collections, numpy as np
E0 = dt.date(1990, 1, 1); E1 = dt.date(2025, 9, 30); N = (E1 - E0).days + 1
DATES = [E0 + dt.timedelta(i) for i in range(N)]; MON = np.array([d.month - 1 for d in DATES]); WAVE = 2 * np.pi * np.arange(N) / 365.25

def read(folder):
    S = {}; bad = collections.Counter()
    for f in sorted(glob.glob(folder + "/*.rdb")):
        hd = None
        for l in open(f, errors="replace"):
            if l[0] == "#": continue
            p = l.rstrip("\n").split("\t")
            if p[0] == "agency_cd": hd = p; cols = sorted((j for j in range(3, len(hd)) if not hd[j].endswith("_cd")), key=lambda j: (hd[j].split("_")[1] == "00060" and not hd[j].endswith("00003"), j)); continue
            if p[0] != "USGS" or hd is None: continue
            if p[1] not in S: S[p[1]] = dict(q=np.full(N, np.nan), t=np.full(N, np.nan), w=np.full(N, np.nan), e=np.zeros(N, bool))
            s = S[p[1]]
            i = (dt.date.fromisoformat(p[2]) - E0).days
            if not 0 <= i < N: continue
            for j in cols:
                if j >= len(p) or p[j] == "": continue
                k = hd[j].split("_")[1]
                try: v = float(p[j])
                except ValueError: bad[(k, p[j])] += 1; continue
                if v <= -999990: bad[(k, "-999999")] += 1; continue
                a = {"00060": "q", "63680": "t", "00010": "w"}[k]
                if np.isnan(s[a][i]):
                    s[a][i] = v
                    if a == "q": s["e"][i] = j + 1 < len(p) and "e" in p[j + 1].lower()
    return S, bad

def window(has, lim=30):
    """0 there, 1 lost, 2 outside; and the lengths of all gaps"""
    d = np.flatnonzero(has); o = np.full(len(has), 2); o[d] = 0; n = np.diff(d) - 1
    for a, k in zip(d[:-1][n > 0], n[n > 0]):
        if k <= lim: o[a + 1:a + 1 + k] = 1
    return o, n[n > 0]
def ranks(q, use, mon):
    """place of each used day from the top in its month (0 = largest) and the size of the month"""
    r = np.full(len(q), -1); n = np.zeros(len(q), int)
    for m in range(12):
        i = np.flatnonzero(use & (mon == m)); k = np.argsort(-q[i], kind="stable"); r[i[k]] = np.arange(len(i)); n[i] = len(i)
    return r, n
def flood(q, use, mon, f=.05):
    r, n = ranks(q, use, mon); return use & (n >= 40) & (r < np.maximum(1, np.floor(f * n + 1e-9)))
def cR(use, F, L): return [(use & F & L).sum(), (use & F).sum(), (use & ~F & L).sum(), (use & ~F).sum()]
def cB(use, F, L):
    near = F.copy()
    for j in (1, 2, 3): near[j:] |= F[:-j]
    risk = np.zeros(len(use), bool); risk[1:] = use[1:] & use[:-1] & ~L[:-1]; return cR(risk, near, L)
def mudrule(q, t, wave):
    ok = (t > 0) & (q > 0); lq = np.log(np.where(q > 0, q, np.nan)); A = np.c_[np.ones(len(q)), lq, np.cos(wave), np.sin(wave)]
    if ok.sum() < 100: return None
    return np.linalg.lstsq(A[ok], np.log(t[ok]), rcond=None)[0], np.log(t[ok]).max()
def mud(q, c, top, wave): 
    lq = np.log(np.where(q > 0, q, np.nan)); return np.nan_to_num(np.exp(np.minimum(np.c_[np.ones(len(q)), lq, np.cos(wave), np.sin(wave)] @ c, top)) * np.clip(q, 0, None))
def share(x, use, L): return x[use & L].sum() / x[use].sum()
def ratio(t): return (t[..., 0] / t[..., 1]) / (t[..., 2] / t[..., 3])
def rst(t): return ((t[:, 0] + .5) / (t[:, 1] + 1)) / ((t[:, 2] + .5) / (t[:, 3] + 1))
def boot(t, bas, fun, n=2000, seed=60):
    u, ix = np.unique(bas, return_inverse=True); T = np.zeros((len(u), t.shape[1])); np.add.at(T, ix, t)
    w = np.random.default_rng(seed).multinomial(len(u), np.ones(len(u)) / len(u), n); return np.percentile(fun(w @ T), [2.5, 97.5])
def bootmed(v, bas, n=2000, seed=60):
    u = np.unique(bas); g = [v[bas == b] for b in u]; rng = np.random.default_rng(seed); return np.percentile([np.median(np.concatenate([g[i] for i in rng.integers(len(u), size=len(u))])) for _ in range(n)], [2.5, 97.5])
def word(lo, hi):
    if lo > 1.25: return "more"
    if lo > 1: return "a little more" if hi <= 1.5 else "more, size open"
    if hi < .8: return "less"
    if hi < 1: return "a little less"
    return "alike" if lo >= .8 and hi <= 1.25 else "cannot tell"

def check(folder, plist, tlist):
    """Flow moved by whole years. The critic's engine makes the moved flow; every number is made by both programs and compared."""
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../critic")); sys.argv = ["", folder, plist, tlist]
    import eng, contextlib, io
    P = eng.prep(nmax=12); s27 = list(P); lost = win = g = 0
    for s in s27: o, n = window(~np.isnan(eng.S0[s]["t"])); lost += (o == 1).sum(); win += (o < 2).sum(); g += (n <= 30).sum()
    print(f"practice stations {len(P)}; lost {100*lost/win:.2f} % (critic 10.05); gaps {g} (critic 3160)")
    wv = 2 * np.pi * np.arange(eng.N) / 365.25; diff = 0; C = {}
    for s in P:
        x = eng.S0[s]; c, top = mudrule(x["q"], x["t"], wv)
        for k, w in P[s].items():
            L = eng.lostmask(w, "none", 0, None); F = flood(w["q"], w["use"], eng.CM); diff += (F != w["F"]["month"]).sum()
            a = cR(w["use"], F, L); diff += tuple(a) != tuple(eng.cnt(w, L)); q0 = np.clip(np.nan_to_num(w["q"]), 0, None)
            C[(s, k)] = a + cB(w["use"], F, L) + [share(mud(w["q"], c, top, wv), w["use"], L), share(q0, w["use"], L), (w["use"] & L).sum() / w["use"].sum()]
    print("flood days or counts that differ from the critic's engine:", diff)
    for nm, seed, W in (("as worlds.py, truth 1", 100, 80), ("as mudnoise.py, truth 1", 12, 80), ("own seed", 60, 300)):
        rng = np.random.default_rng(seed); V = []; cov = np.zeros(3); wd = []
        for _ in range(W):
            D = eng.draw(P, rng, True); b = np.array([d[0] for d in D]); t = np.array([C[(s, k)] for _, s, k in D], float); T = t.sum(0); V.append([ratio(T[:4]), ratio(T[4:8]), T[8] / T[10], T[9] / T[10]])
            iv = [boot(t[:, :4], b, ratio, 400), boot(t[:, 4:8], b, ratio, 400), boot(t[:, 8:], b, lambda z: z[:, 0] / z[:, 2], 400)]; cov += [lo <= 1 <= hi for lo, hi in iv]
        print(nm, "| mean", dict(zip("RBMW", np.mean(V, 0).round(3).tolist())), "sd", np.std(V, 0).round(3).tolist(), "| 1 inside the interval (R, B, M)", (cov / W).round(2).tolist())
    print("critic: R 1.04 sd 0.075 (noise.py: 1.011, 0.069); B 1.05 sd 0.073; M 1.04 sd 0.087; W 1.06 sd 0.062; true 1 inside 0.91")

def openup(folder, lst, types, plist, stage):
    B4 = {l.split()[0]: l.split()[2] for l in open(lst)}; ty = {}
    if types != "-":
        for f in glob.glob(types + "/*.rdb"):
            for l in open(f, errors="ignore"):
                p = l.split("\t")
                if len(p) > 12: ty[p[1]] = p[3]
        B4 = {s: h for s, h in B4.items() if ty[s] == "ST"}
    S, bad = read(folder); p8 = {l.split()[2][:8] for l in open(plist)}
    few = [(s, int((~np.isnan(S[s]["t"])).sum())) for s in B4 if s in S and (~np.isnan(S[s]["t"])).sum() < 1000]; none = [s for s in B4 if s not in S]
    ids = [s for s in B4 if s in S and (~np.isnan(S[s]["t"])).sum() >= 1000]; bas = np.array([B4[s][:4] for s in ids])
    X = {}
    for s in ids: o, n = window(~np.isnan(S[s]["t"])); X[s] = dict(o=o, n=n, L=o == 1, win=o < 2)
    if stage == "count":
        lost = np.array([X[s]["L"].sum() for s in ids]); win = np.array([X[s]["win"].sum() for s in ids]); qn = {s: np.isnan(S[s]["q"]) for s in ids}
        ml = np.array([(X[s]["L"] & qn[s]).sum() for s in ids]); mt = np.array([(X[s]["win"] & ~X[s]["L"] & qn[s]).sum() for s in ids]); nb = len(set(bas)); part = ml.sum() / lost.sum(); n = np.concatenate([X[s]["n"] for s in ids])
        print("on the list", len(B4), "| no data", none, "| under 1000 days", few); print("STATIONS", len(ids), "BASINS", nb, "largest", collections.Counter(bas.tolist()).most_common(3))
        print(f"window days {win.sum()} lost {lost.sum()} = {100*lost.sum()/win.sum():.2f} %; gaps 1-30 days {(n<=30).sum()}, longer {(n>30).sum()} with {n[n>30].sum()} days; stations without a lost day {(lost==0).sum()}")
        print(f"FLOW MISSING on lost days {ml.sum()} = {100*part:.2f} %; on days there {mt.sum()} = {100*mt.sum()/(win-lost).sum():.2f} %"); k = np.argsort(-ml)[:8]; print("most missing flow on lost days:", [(ids[i], int(ml[i]), int(lost[i])) for i in k])
        e = [sum((m & S[s]["e"]).sum() for s in ids for m in [X[s][w] if w == "L" else X[s]["win"] & ~X[s]["L"]]) for w in ("L", "t")]; print(f"flow marked estimated: lost {100*e[0]/lost.sum():.2f} %, there {100*e[1]/(win-lost).sum():.2f} %")
        print("no number, by text:", bad.most_common(12)); print("share of lost days in the ten largest", round(np.sort(lost)[-10:].sum() / lost.sum(), 3))
        print("WORTHLESS" if len(ids) < 150 or nb < 30 or part > .05 else "not worthless", "by the rule (150 stations, 30 basins, 5 %)"); return
    def counts(fun, lim=30, noe=False, nowinter=False, sub=None):
        out = []
        for s in ids:
            x = S[s]; q = np.where(x["e"], np.nan, x["q"]) if noe else x["q"]; o = X[s]["o"] if lim == 30 else window(~np.isnan(x["t"]), lim)[0]
            use = (o < 2) & ~np.isnan(q); L = o == 1
            if nowinter: use &= ~np.isin(MON, (11, 0, 1))
            F = flood(q, use, MON)
            if sub == "there": L = L & ~np.isnan(x["w"])
            if sub == "both": L = L & np.isnan(x["w"])
            out.append(fun(use, F, L))
        return np.array(out, float)
    def tell(nm, t, b=None):
        b = bas if b is None else b; lo, hi = boot(t, b, ratio); r = ratio(t.sum(0)); print(f"{nm}: {r:.3f} [{lo:.3f}, {hi:.3f}] stations {len(t)}", flush=True); return r, lo, hi
    if stage == "R":
        t = counts(cR); r, lo, hi = tell("R", t); T = t.sum(0); print("WORD:", word(lo, hi)); print("flood days lost, flood days, other days lost, other days:", T.astype(int).tolist(), f"| lost on flood days {100*T[0]/T[1]:.2f} %, on other days {100*T[2]/T[3]:.2f} %"); return
    if stage == "B":
        t = counts(cB); r, lo, hi = tell("B", t); T = t.sum(0); print("B", "holds 1" if lo <= 1 <= hi else "wholly above 1" if lo > 1 else "wholly below 1", "| begin near a flood, days at risk near, begin elsewhere, days at risk elsewhere:", T.astype(int).tolist()); return
    if stage == "MW":
        rows, b, off = [], [], []
        for s, h in zip(ids, bas):
            q, t = S[s]["q"], S[s]["t"]; use = X[s]["win"] & ~np.isnan(q); c = mudrule(q, t, WAVE)
            if c is None: off.append(s); continue
            rows.append([share(mud(q, *c, WAVE), use, X[s]["L"]), share(np.clip(np.nan_to_num(q), 0, None), use, X[s]["L"]), (use & X[s]["L"]).sum() / use.sum()]); b.append(h)
        t = np.array(rows); b = np.array(b); print("stations", len(t), "left out (no line possible)", off); m = t.mean(0); print(f"mean share over stations: days lost {100*m[2]:.2f} %, water {100*m[1]:.2f} %, mud by rule {100*m[0]:.2f} %")
        for nm, j, er in (("M", 0, .05), ("W", 1, 0)):
            f = lambda z: z[..., j] / z[..., 2]; v = f(t.sum(0)); lo, hi = boot(t, b, f); sd = (hi - lo) / 3.92; tot = np.hypot(sd, er); print(f"{nm}: {v:.3f} [{lo:.3f}, {hi:.3f}] by basins (sd {sd:.3f})" + (f"; with the rule's 0.05 added: sd {tot:.3f}, {v-1.96*tot:.2f} to {v+1.96*tot:.2f}" if er else ""))
        return
    if stage == "checks":
        t = counts(cR); r0 = ratio(t.sum(0)); K = []; lost = t[:, 0] + t[:, 2]; v = rst(t); lo, hi = bootmed(v, bas); print(f"median station: {np.median(v):.3f} [{lo:.3f}, {hi:.3f}]"); K.append(("median", np.median(v), lo, hi))
        def go(nm, t, b=None): K.append((nm, *tell(nm, t, b)))
        k = np.argsort(-lost)[10:]; go("without the ten largest", t[k], bas[k]); C = collections.Counter(bas); big = C.most_common(1)[0][0]; k = bas != big; go(f"without the largest basin {big} ({C[big]} stations)", t[k], bas[k])
        bl = max(C, key=lambda h: lost[bas == h].sum()); k = bas != bl; go(f"without the basin with most lost days {bl} ({C[bl]} stations)", t[k], bas[k])
        go("days with estimated flow left out", counts(cR, noe=True)); go("without December to February", counts(cR, nowinter=True)); go("gaps to 7 days", counts(cR, lim=7)); go("gaps to 90 days", counts(cR, lim=90))
        k = np.array([B4[s][:8] not in p8 for s in ids]); nm = f"without the {(~k).sum()} stations in a small basin of practice"; go(nm, t[k], bas[k]) if k.any() else print(nm + ": none left")
        print("CROSS 1:", [n for n, r, lo, hi in K if lo <= 1 <= hi or (r - 1) * (r0 - 1) < 0] or "none"); return
    if stage == "look":
        t = counts(cR); l = t[:, 0] + t[:, 2]; raw = ratio(np.where(l[:, None] > 0, t, np.nan)); print(f"stations with R above 1: {(raw>1).sum()}, below 1: {(raw<1).sum()}, no lost day with flow: {(l==0).sum()}; no flood day lost: {((t[:,0]==0)&(l>0)).sum()}; quarter points of R {np.round(np.nanpercentile(raw,[5,25,50,75,95]),2).tolist()}")
        names = ("lowest half", "50 to 80", "80 to 95", "95 to 99", "top 1 %"); cl = np.zeros((len(ids), 5, 4)); tp = np.zeros((2, 2)); tt = np.zeros(2)
        for i, s in enumerate(ids):
            q = S[s]["q"]; use = X[s]["win"] & ~np.isnan(q); L = X[s]["L"]; r, n = ranks(q, use, MON); u = use & (n >= 40); z = np.where(u, (r + .5) / np.maximum(n, 1), 9); F = flood(q, use, MON); w = ~np.isnan(S[s]["w"]); low = u & (z > .5)
            for j, (a, b) in enumerate(((.5, 1), (.2, .5), (.05, .2), (.01, .05), (0, .01))): m = u & (z > a) & (z <= b); cl[i, j] = (m & L).sum(), m.sum(), (low & L).sum(), low.sum()
            for j, m in enumerate((F, use & ~F)): tp[j] += (m & L & w).sum(), (m & L).sum()
            tt += (use & ~L & w).sum(), (use & ~L).sum()
        for j, nm in enumerate(names): c = cl[:, j].sum(0); lo, hi = boot(cl[:, j], bas, ratio); print(f"class {nm}: days {int(c[1])}, lost {100*c[0]/c[1]:.2f} %, over the lowest half {ratio(c):.2f} [{lo:.2f}, {hi:.2f}]")
        print(f"temperature there: on lost flood days {100*tp[0,0]/tp[0,1]:.1f} %, on lost other days {100*tp[1,0]/tp[1,1]:.1f} %, all lost {100*tp[:,0].sum()/tp[:,1].sum():.1f} %, on days with turbidity {100*tt[0]/tt[1]:.1f} %")
        tell("R, turbidity lost and temperature there", counts(cR, sub="there")); tell("R, both lost", counts(cR, sub="both")); return
if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "check": check(*a[1:4])
    else: openup(*a[1:5], a[5])
