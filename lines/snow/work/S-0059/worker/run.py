"""S-0059: where does the salt clock meet the flow clock? Rules: ../critic/plan_attack.md, sections 5 and 7.
python3 run.py FOLDER practice | falseflow | count | salt | trial OUT
FOLDER holds the data; new salt and flow are read from FOLDER/canyon_new/<site>.flow and .salt (lines: day value).
'trial OUT' writes the critic's computer river ("springs") as such files into OUT, to test the program with a known answer."""
import sys, os, warnings, datetime as dt, numpy as np
warnings.filterwarnings("ignore")
O = dt.date(1986, 9, 29).toordinal(); N = dt.date(2026, 9, 30).toordinal()-O+1        # day 0 is a Monday
day = lambda s: dt.date.fromisoformat(s).toordinal()-O
NEW = day("2007-10-01")                                                              # a Monday too
SITE = {0: "09380000", 61: "09383100", 87: "09402500", 166: "09404120", 226: "09404200"}
MARK, SPEED, SE = .87, 47., {87: .08, 166: .12, 226: .11}

def read(*names):
    x = np.full(N, np.nan)
    for f in names:
        for l in open(f):
            p = l.split()
            if len(p) == 2 and 0 <= day(p[0]) < N and float(p[1]) > 0: x[day(p[0])] = float(p[1])
    return x
def table(folder):
    F = {}
    for l in open(f"{folder}/critic/flow.rdb"):
        p = l.rstrip("\n").split("\t")
        if p[0] == "USGS":
            try: F.setdefault(p[1], np.full(N, np.nan))[day(p[2])] = float(p[3])
            except ValueError: pass
    return F
def spread(b, before, after):
    w = b.copy()
    for k in range(1, after+1): w[k:] |= b[:-k]
    for k in range(1, before+1): w[:-k] |= b[k:]
    return w
def usable(F, flood=300, high=True):
    n = lambda s: np.nan_to_num(F[s]); ok = np.ones(N, bool)
    if high: ok &= ~spread(n(SITE[0]) > 25000, 3, 7)
    if flood: ok &= ~spread((n("09402000") > flood) | (n("09403850") > flood), 1, 2)
    ok[day("2010-10-01"):day("2011-10-01")] = False
    return ok
def swing(x, P=7):
    x = np.where(x > 0, np.log(x), np.nan); w = np.ones(P) if P % 2 else np.r_[.5, np.ones(P-1), .5]
    y = x-np.convolve(x, w/w.sum(), "same"); y[:P] = y[-P:] = np.nan
    y[np.abs(y) > 5*1.4826*np.nanmedian(np.abs(y))] = np.nan
    return y
def waves(series, ok, L=28, P=7):
    """series: list; the first ones must all be there, the last one ('loose') may miss. One wave per block, nan where too few days"""
    k = ok.copy()
    for y in series[:-1]: k &= np.isfinite(y)
    n = len(k)//L; e = np.exp(-2j*np.pi*np.arange(len(k))/P); cut = lambda z: z[:n*L].reshape(n, L).sum(1)
    d = cut(1.*k); good = d > .6*L
    return [np.where(good, 2*cut(np.where(k, np.nan_to_num(y), 0)*e)/np.maximum(d, 1), np.nan) for y in series], d
clock = lambda z, P=7: -np.angle(z)*P/2/np.pi
def size(w, i):
    """height of the mean wave and its error"""
    a = np.nanmean(w); b = np.nanmean(w[i], 1); return abs(a), np.sqrt((np.abs(b-a)**2).mean()/2)
def crossing(W, tau, miles, se):
    """W: flow clock {mile: draws}, tau: salt clock {mile: draws}; miles: the gauges with salt; weighted straight line, then the last mile where it is not later than the flow clock"""
    x = np.array(miles, float); w = 1/np.array(se)**2; T = np.stack([tau[m] for m in miles], 1); xm = (w*x).sum()/w.sum(); tm = (T*w).sum(1)/w.sum()
    sl = (w*(x-xm)*(T-tm[:, None])).sum(1)/(w*(x-xm)**2).sum(); fm = sorted(W); X = np.arange(-150., max(miles)+.5, .5); out = np.empty(len(T))
    for j in range(len(T)):
        f = np.interp(X, [-150, 0]+fm, [-150*W[fm[0]][j]/fm[0], 0]+[W[m][j] for m in fm]); d = np.where(tm[j]+sl[j]*(X-xm)-f <= 0)[0]; out[j] = X[d[-1]] if len(d) else -150
    return out, 1/sl
def analyse(Q, C, C0, ok, L=28, way="weekday", mark=True, B=2000, seed=1):
    """Q, C: flow and salt by mile (Q[0] = Lees Ferry). Returns a dict; entry 0 of every array is the value itself, the rest are the draws"""
    y0, z0 = swing(Q[0]), swing(C0); R = {}; n = len(ok)//L; i = np.vstack([np.arange(n), np.random.default_rng(seed).integers(0, n, (B, n))]); W, tau, G = {}, {}, {}
    for m in sorted(set(Q)-{0}):
        q = swing(Q[m])
        if m in C:
            (wq, wc, w0, wz), d = waves([q, swing(C[m]), y0, z0], ok, L); c = wc-mark*MARK*wz*np.exp(-2j*np.pi*m/SPEED/7)
            p = np.nansum(c[i]*np.conj(wq[i]), 1) if way == "all" else np.nanmean(c[i], 1)*np.conj(np.nanmean(wq[i], 1)); G[m] = clock(-p)
            R[m] = dict(n=int(np.isfinite(wc).sum()), days=int(d.sum()), flow=size(wq, i[1:]), raw=size(wc, i[1:]), salt=size(c, i[1:]))
        else: (wq, w0, _), d = waves([q, y0, z0], ok, L)
        W[m] = clock(np.nansum(wq[i]*np.conj(w0[i]), 1))
        if m in G: tau[m] = W[m]+G[m]
    ms = [m for m in sorted(G) if m > 80]; R["W"], R["G"], R["ms"] = W, G, ms
    if len(ms) > 1:
        R["x0"], R["speed"] = crossing(W, tau, ms, [SE[m] for m in ms])
        w = np.array([1/SE[m]**2 for m in ms]); x = np.array(ms, float); g = np.stack([G[m] for m in ms], 1); xm = (w*x).sum()/w.sum(); gm = (g*w).sum(1)/w.sum(); R["line"] = xm-gm/((w*(x-xm)*(g-gm[:, None])).sum(1)/(w*(x-xm)**2).sum())
    return R
def half(v): return np.subtract(*np.nanquantile(v[1:], (.84, .16)))/2
def turn(g): return np.nanstd((g[1:]-g[0]+3.5) % 7-3.5)
def say(nm, R):
    o = [f"{nm:34s}| gaps " + ", ".join(f"mile {m}: {R['G'][m][0]:.2f} +- {turn(R['G'][m]):.2f} (n {R[m]['n']})" for m in R["ms"])]
    for k in ("x0", "speed", "line"):
        v = R[k]; o.append(f"{k} {v[0]:.0f} ({np.quantile(v[1:], .16):.0f}..{np.quantile(v[1:], .84):.0f})")
    print(" | ".join(o), flush=True)
def fake(y, ok, P):
    (w, _), d = waves([swing(y, P), swing(y, P)], ok, {6: 30, 7: 28, 8: 32}[P], P); n = len(w); a, s = size(w, np.random.default_rng(1).integers(0, n, (2000, n))); return a, s, int(np.isfinite(w).sum())
def word(R):
    x, s = R["x0"][0], half(R["x0"]); g = R["G"][226]-R["G"][87]
    if g[0] < 2*np.std(g[1:]): return "no ruler"
    if 40 <= x <= 82 and x-1.65*s > 25: return "points to the springs"
    if x < 25 and x+1.65*s < 40: return "points far above the springs"
    return "cannot tell"

def practice(D):
    F = table(D); Q = {m: np.where(np.arange(N) < NEW, F[SITE[m]], np.nan) for m in (0, 87, 226)}
    C = {m: read(f"{D}/canyon/{SITE[m]}.00095") for m in (87, 226)}; C0 = read(f"{D}/canyon/{SITE[0]}.00095")
    for v in (*C.values(), C0): v[NEW:] = np.nan
    a = analyse(Q, C, C0, np.ones(N, bool), mark=False); say("all days, dam's mark left in", a); b = analyse(Q, C, C0, usable(F)); say("locked rules (two gauges)", b)
    ok = [abs(a["G"][87][0]-.27) <= .05, abs(a["G"][226][0]-2.27) <= .05, abs(b["x0"][0]-64) <= 3]
    print("wanted: gaps 0.27 and 2.27 within 0.05, x0 64 within 3:", *("yes" if v else "NO" for v in ok))
def new(D, salt=True):
    F = table(D); p = f"{D}/canyon_new/"; miss = [f for m in (61, 87, 166, 226) for f in ([f"{SITE[m]}.salt"] if salt else [])+([f"{SITE[m]}.flow"] if m in (61, 166) else []) if not os.path.exists(p+f)]
    if miss: sys.exit("not on disk, nothing done: "+", ".join(miss))
    Q = {m: read(p+SITE[m]+".flow") if os.path.exists(p+SITE[m]+".flow") else F[SITE[m]] for m in SITE}
    C = {m: read(p+SITE[m]+".salt") for m in (61, 87, 166, 226)} if salt else {}; C0 = read(f"{D}/salt_practice/{SITE[0]}.c"); s = slice(NEW, N)
    return F, {m: v[s] for m, v in Q.items()}, {m: v[s] for m, v in C.items()}, C0[s]
def falseflow(D):
    F = table(D); ok = usable(F)[NEW:]; print("usable days", int(ok.sum()), "of", len(ok)); print("mile | week of 6, 7, 8 days: wave in flow (errors), blocks")
    for m in SITE:
        f = f"{D}/canyon_new/{SITE[m]}.flow"; y = read(f) if os.path.exists(f) else F.get(SITE[m]) if m not in (61, 166) else None
        if y is None: print(f"{m:4d} | no flow of the new years on disk"); continue
        print(f"{m:4d} |", "; ".join("%d: %.4f (%.1f), %d" % (P, a, a/s, n) for P in (6, 7, 8) for a, s, n in [fake(y[NEW:], ok, P)]))
    Q = {m: F[SITE[m]][NEW:] for m in (0, 87, 226)}
    for m, v in analyse(Q, {}, np.ones(N-NEW), ok)["W"].items(): print(f"flow clock at mile {m}, all usable days: {v[0]:.2f} +- {v[1:].std():.2f} days after Lees Ferry")
def count(D):
    yr = np.array([(d := dt.date.fromordinal(O+i)).year+(d.month > 9) for i in range(N)])
    for m in (61, 87, 166, 226): x = np.isfinite(read(f"{D}/canyon_new/{SITE[m]}.salt")); print(m, x[NEW:].sum(), " ".join(f"{a}:{x[yr == a].sum()}" for a in range(2008, 2027)))
def saltrun(D):
    F, Q, C, C0 = new(D); ok = usable(F)[NEW:]; R = analyse(Q, C, C0, ok); bad = []
    for m in (87, 226):
        a, s = R[m]["salt"]; a1, s1 = R[m]["raw"]; print(f"mile {m}: blocks {R[m]['n']}, salt wave {a:.4f} ({a/s:.1f} errors), mark left in {a1:.4f} ({a1/s1:.1f})"); bad += [f"salt wave at {m}"]*(a < 4*s)+[f"blocks at {m}"]*(R[m]["n"] < 60)
        for P in (6, 8):
            for nm, y in (("flow", Q[m]), ("salt", C[m])):
                a, s, n = fake(y, ok & np.isfinite(C[m]), P); print(f"   week of {P}, {nm}: {a:.4f} ({a/s:.1f})"); bad += [f"false week {P} {nm} {m}"]*(a > 3*s)
    print("WORTHLESS: "+", ".join(bad) if bad else "not worthless"); say("locked rules", R); print("WORD:", "worthless" if bad else word(R), "| error of x0 %.0f" % half(R["x0"]))
    for m in (61, 87): print(f"salt wave at mile {m}: {R[m]['salt'][0]:.4f} +- {R[m]['salt'][1]:.4f}")
    print("flow clock", {m: round(float(v[0]), 2) for m, v in R["W"].items()}); print("\nsecond numbers, no verdict")
    for nm, o, k in (("all changes", ok, dict(way="all")), ("flood border 100", usable(F, 100)[NEW:], {}), ("flood border none", usable(F, 0)[NEW:], {}), ("blocks of 8 weeks", ok, dict(L=56)), ("dam's mark left in", ok, dict(mark=False))): say(nm, analyse(Q, C, C0, o, **k))
def trial(D, out):
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../critic")); sys.argv = ["x", D]; import worlds as w
    q, c, i = w.r.sim(("2007-10-01", "2026-09-30"), **w.W["springs"]); os.makedirs(f"{out}/canyon_new", exist_ok=True)
    for k in ("critic", "salt_practice"): os.path.exists(f"{out}/{k}") or os.symlink(os.path.abspath(f"{D}/{k}"), f"{out}/{k}")
    for g, m in enumerate((61, 87, 166, 226)):
        for nm, v in (("flow", q[:, g]*1000), ("salt", c[:, g])): open(f"{out}/canyon_new/{SITE[m]}.{nm}", "w").writelines(f"{dt.date.fromordinal(O+i+t)} {x:.3f}\n" for t, x in enumerate(v))
if __name__ == "__main__":
    {"practice": practice, "falseflow": falseflow, "count": count, "salt": saltrun, "trial": trial}[sys.argv[2]](sys.argv[1], *sys.argv[3:])
