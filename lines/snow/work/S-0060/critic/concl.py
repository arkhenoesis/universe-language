"""S-0060, attack on the conclusion: R and B under doubts, B without a link, the arrow. Args: npz of concl_load.py"""
import sys, numpy as np, datetime as T
Z = np.load(sys.argv[1]); D0 = T.date(1990, 1, 1).toordinal(); N = T.date(2025, 9, 30).toordinal() - D0 + 1
DT = [T.date.fromordinal(D0 + i) for i in range(N)]; MON = np.array([d.month - 1 for d in DT]); YR = np.array([d.year for d in DT]); IX = {d: i for i, d in enumerate(DT)}
def moved(k):
    return np.array([IX.get(T.date(d.year + k, d.month, min(d.day, 28) if d.month == 2 else d.day), -1) for d in DT])
def state(has, lim=30):
    d = np.flatnonzero(has); o = np.full(N, 2, 'i1'); ln = np.zeros(N, int); g = np.diff(d) - 1; o[d] = 0; G = []
    for a, k in zip(d[:-1][g > 0], g[g > 0]):
        if k <= lim: o[a + 1:a + 1 + k] = 1; ln[a + 1:a + 1 + k] = k
        G.append((a + 1, k))
    return o, ln, G
def flood(q, use, f=.05):
    F = np.zeros(N, bool); B = np.zeros(N, bool)
    for m in range(12):
        i = np.flatnonzero(use & (MON == m)); B[i] = len(i) >= 40
        if len(i) >= 40: F[i[np.argsort(-q[i], kind='stable')[:int(f * len(i) + 1e-9)]]] = True
    return F, B
def near(F):
    n = F.copy()
    for j in (1, 2, 3): n[j:] |= F[:-j]
    return n
def tab(use, F, L): return [(use & F & L).sum(), (use & F).sum(), (use & ~F & L).sum(), (use & ~F).sum()]
def mh(use, F, L, key):
    n = key.max() + 1; c = lambda m: np.bincount(key[m], minlength=n).astype(float); a, n1, b, n0 = c(use & F & L), c(use & F), c(use & ~F & L), c(use & ~F); t = np.maximum(n1 + n0, 1); return [(a * n0 / t).sum(), 1, (b * n1 / t).sum(), 1]
fr = lambda t: (t[..., 0] / t[..., 1]) / (t[..., 2] / t[..., 3]); fm = lambda t: t[..., 0] / t[..., 2]
def draws(bas, n=2000, seed=11): u, ix = np.unique(bas, return_inverse=True); return u, ix, np.random.default_rng(seed).multinomial(len(u), np.ones(len(u)) / len(u), n)
def ci(t, bas, f, null=None):
    t = np.asarray(t, float); u, ix, w = draws(bas); A = np.zeros((len(u), t.shape[1])); np.add.at(A, ix, t); v, s = f(t.sum(0)), f(w @ A)
    if null is not None:                                   # null: list of tables, one for each move; the same basins are drawn
        z = 0; zs = 0
        for x in null: X = np.zeros_like(A); np.add.at(X, ix, np.asarray(x, float)); z += np.log(f(X.sum(0))) / len(null); zs = zs + np.log(f(w @ X)) / len(null)
        v, s = v / np.exp(z), s / np.exp(zs)
    lo, hi = np.percentile(s, [2.5, 97.5]); return f"{v:.3f} ({lo:.2f} to {hi:.2f})"
if __name__ == '__main__':
    S = []
    for i in range(len(Z['ids'])):
        T_ = Z[f'T{i}']; t = np.full(N, np.nan)
        for x in T_: t = np.where(np.isnan(t), x, t)
        if (~np.isnan(t)).sum() >= 1000: S.append(dict(id=str(Z['ids'][i]), b=str(Z['bas'][i]), q=Z[f'q{i}'].astype(float), t=t, T=T_, k=[str(x) for x in Z[f'k{i}']], w=Z[f'w{i}'], x=Z[f'x{i}'], c=Z[f'c{i}'], e=Z[f'e{i}']))
    bas = np.array([s['b'] for s in S]); print("stations", len(S), "basins", len(set(bas)))
    MV = [moved(k) for k in (-6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5, 6)]
    for s in S: s['o'], s['ln'], s['G'] = state(~np.isnan(s['t'])); s['L'] = s['o'] == 1; s['use'] = (s['o'] < 2) & ~np.isnan(s['q']); s['F'], s['big'] = flood(s['q'], s['use'])
    print("\n1. R under doubts"); base = np.array([tab(s['use'], s['F'], s['L']) for s in S], float); print("R", ci(base, bas, fr)); one = np.array([len(s['T']) == 1 for s in S]); mean = np.array([set(s['k']) == {'00003'} for s in S]); med = np.array([set(s['k']) == {'00008'} for s in S])
    for n, k in (("one series only", one), ("several series", ~one), ("only daily means", mean), ("only daily medians", med), ("both kinds", ~mean & ~med)): print(n, k.sum(), "stations", ci(base[k], bas[k], fr))
    R = []
    for s in S:                                            # lost = the longest series lacks a number
        j = np.argmax([(~np.isnan(x)).sum() for x in s['T']]); o, _, _ = state(~np.isnan(s['T'][j])); u = (o < 2) & ~np.isnan(s['q']); R.append(tab(u, flood(s['q'], u)[0], o == 1))
    print("the longest series alone", ci(R, bas, fr)); print("days where the numbers differ between two series of a station, share with both:", round(np.mean([np.mean((~np.isnan(s['T'])).sum(0)[(~np.isnan(s['T'])).any(0)] > 1) for s in S if len(s['T']) > 1]), 3))
    for n, f in (("lost days with a word (Dis, Ice, Eqp) taken out", lambda s: ~(s['L'] & s['x'])), ("1990 to 2012", lambda s: YR < 2013), ("2013 to 2025", lambda s: YR > 2012), ("months under 40 days taken out", lambda s: s['big'])): print(n, ci([tab(s['use'] & f(s), s['F'], s['L']) for s in S], bas, fr))
    al = np.array([all((s['use'] & (MON == m)).sum() >= 40 for m in range(12)) for s in S]); print("stations with all 12 months", al.sum(), ci(base[al], bas[al], fr), "| others", ci(base[~al], bas[~al], fr))
    for a, b in ((1, 1), (2, 3), (4, 7), (8, 14), (15, 30)): m = [(s['ln'] >= a) & (s['ln'] <= b) for s in S]; print(f"gaps of {a} to {b} days: {sum((s['use']&x).sum() for s,x in zip(S,m))} lost days, R", ci([tab(s['use'] & (~s['L'] | x), s['F'], s['L']) for s, x in zip(S, m)], bas, fr))
    print("inside station and month (Mantel-Haenszel)", ci([mh(s['use'], s['F'], s['L'], MON) for s in S], bas, fm)); print("inside station, month and year", ci([mh(s['use'], s['F'], s['L'], MON + 12 * (YR - 1990)) for s in S], bas, fm))
    print("\n2. B"); K = {'raw': (lambda u, F, L: tab(u, F, L), fr), 'inside station': (lambda u, F, L: mh(u, F, L, MON * 0), fm), 'inside station, month': (lambda u, F, L: mh(u, F, L, MON), fm), 'inside station, month, year': (lambda u, F, L: mh(u, F, L, MON + 12 * (YR - 1990)), fm)}
    def risk(s, use): r = np.zeros(N, bool); r[1:] = use[1:] & use[:-1] & ~s['L'][:-1]; return r
    real = {k: [] for k in K}; nul = {k: [[] for _ in MV] for k in K}; Rn = [[] for _ in MV]; ns = []
    for s in S:
        r = risk(s, s['use']); nf = near(s['F']); ns.append(((r & nf).sum(), r.sum(), (r & s['L']).sum()))
        for k, (g, _) in K.items(): real[k].append(g(r, nf, s['L']))
        for j, m in enumerate(MV):
            q = np.where(m >= 0, s['q'][m], np.nan); u = (s['o'] < 2) & ~np.isnan(q); F, _ = flood(q, u); r = risk(s, u); nf = near(F); Rn[j].append(tab(u, F, s['L']))
            for k, (g, _) in K.items(): nul[k][j].append(g(r, nf, s['L']))
    for k, (_, f) in K.items():
        v = [f(np.array(x, float).sum(0)) for x in nul[k]]; print(f"{k}: B {ci(real[k], bas, f)} | flow moved: mean {np.mean(v):.3f} sd {np.std(v):.3f} | B over moved {ci(real[k], bas, f, nul[k])}")
    print("R over moved", ci(base, bas, fr, Rn)); ns = np.array([n for n in ns if n[1] > 0], float); x, y = ns[:, 0] / ns[:, 1], ns[:, 2] / ns[:, 1]; print("share of days near a flood, stations 5, 50, 95 %:", np.percentile(x, [5, 50, 95]).round(3), "| gaps begun per 100 days, low and high third of that share:", [round(100 * ns[k, 2].sum() / ns[k, 1].sum(), 2) for k in (x < np.quantile(x, 1 / 3), x > np.quantile(x, 2 / 3))])
    print("\n3. Lost days, and gaps, by days since the last flood day (inside running stretches)"); a = np.zeros((12, 4)); LG = np.zeros((2, 2)); 
    for s in S:
        c = 99; since = np.zeros(N, int); u, F, L = s['use'], s['F'], s['L']
        for i in range(N): c = 0 if F[i] else min(c + 1, 99); since[i] = c
        k = np.minimum(since, 11); r = risk(s, u); 
        for j in range(12): a[j] += (u & L & (k == j)).sum(), (u & (k == j)).sum(), (r & L & (k == j)).sum(), (r & (k == j)).sum()
        d = np.array([(i, n) for i, n in s['G']]); nf = near(F)
    print("day 0..10, later: lost %", (100 * a[:, 0] / a[:, 1]).round(1).tolist()); print("                  begins %", (100 * a[:, 2] / a[:, 3]).round(1).tolist())
    len_ = [[], []]; lb = []
    for s in S:                                            # flood by the critic's rule on the day before the gap or up to 3 before that (flow known), short and long gaps
        q = s['q']; nf = near(s['F']); t = np.zeros(4)
        for i, n in s['G']:
            if s['use'][i - 1] and n <= 30 and s['use'][i]: len_[int(nf[i])].append(n)
        long = np.zeros(N, bool); [long.__setitem__(i - 1, True) for i, n in s['G'] if n > 30]; z = s['use'] & (s['o'] == 0); nl = near(s['F']); lb.append(tab(z, nl, long))
    print("mean length of a gap begun near a flood, elsewhere:", [round(np.mean(x), 2) for x in len_], "median", [np.median(x) for x in len_])
    print("gaps over 30 days: last day before them near a flood, over elsewhere", ci(lb, bas, fr), "count", int(np.array(lb)[:, [0, 2]].sum())); g = np.array([n for s in S for _, n in s['G']]); wd = sum((s['o'] < 2).sum() for s in S); print(f"days in gaps of 1-30: {g[g<=30].sum()}; over 30: {g[g>30].sum()}; of all days between first and last value {100*g.sum()/(wd+g[g>30].sum()):.1f} % are empty; mean of stations {100*np.mean([sum(n for _,n in s['G'])/((s['o']<2).sum()+sum(n for _,n in s['G'] if n>30)) for s in S]):.1f} %")
    print("\n4. Arrow: first lost day against last lost day, gaps of 2 to 30 days (and 4 to 30)")
    def arrow(s, q, lo):
        u = (s['o'] < 2) & ~np.isnan(q); F, _ = flood(q, u); lq = np.log(np.where(q > 0, q, np.nan)); G = [(i, i + n - 1) for i, n in s['G'] if lo <= n <= 30 and u[i] and u[i + n - 1]]
        if not G: return [0, 0, 0, 0, 0, 0]
        a, b = np.array(G).T; d = lq[a] - lq[b]; ok = ~np.isnan(d); return [len(G), F[a].sum(), F[b].sum(), d[ok].sum(), (d[ok] > 0).sum(), (d[ok] < 0).sum()]
    for lo in (2, 4):
        t = np.array([arrow(s, s['q'], lo) for s in S], float); m = np.array([[arrow(s, np.where(k >= 0, s['q'][k], np.nan), lo) for s in S] for k in MV], float); T1 = t.sum(0); M1 = m.sum(1)
        f = lambda x: x[..., 1] / x[..., 2]; h = lambda x: np.exp(x[..., 3] / x[..., 0]); g = lambda x: x[..., 4] / (x[..., 4] + x[..., 5])
        print(f"gaps {int(T1[0])}: flood on first day {100*T1[1]/T1[0]:.1f} %, on last {100*T1[2]/T1[0]:.1f} %; ratio {ci(t, bas, f)}, moved {f(M1).mean():.2f} sd {f(M1).std():.2f} | flow first over last {ci(t, bas, h)}, moved {h(M1).mean():.3f} sd {h(M1).std():.3f} | first higher in {ci(t, bas, g)}, moved {g(M1).mean():.3f} sd {g(M1).std():.3f}")
