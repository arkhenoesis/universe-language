"""Second number. Fake gaps (real lengths, real count) are laid on days that ARE there, so the true mud (turbidity x flow) of those days is known.
Mud on 'lost' days is then guessed by a rule: log turbidity = curve in log flow + season, fitted on the days left. Args: folder"""
import sys; from load import *
rng = np.random.default_rng(3); S = load(sys.argv[1]); yr = 2 * np.pi * np.arange(N) / 365.25
def X(q, i): z = np.log(q[i]); return np.c_[np.ones(len(i)), z, z**2, np.cos(yr[i]), np.sin(yr[i])]
def X1(q, i): return X(q, i)[:, [0, 1, 3, 4]]
def rule(q, t, fit, to, F):
    A = F(q, fit); y = np.log(t[fit]); mu, sd = A.mean(0), A.std(0) + 1e-9; mu[0], sd[0] = 0, 1; c = np.linalg.lstsq((A - mu) / sd, y, rcond=None)[0]
    r = y - (A - mu) / sd @ c; m = np.clip((F(q, to) - mu) / sd @ c, None, y.max()); return np.exp(m) * np.exp(r).mean(), 1 - r.var() / y.var()
G = {}
for s, x in S.items():
    ok = (x["t"] > 0) & (x["q"] > 0)
    if (~np.isnan(x["t"])).sum() < 1000: continue
    G[s] = (x["q"], x["t"], np.flatnonzero(ok), np.array([n for _, n in gaps(~np.isnan(x["t"]))[1] if n <= 30]))
allr2 = [rule(q, t, i, i, X)[1] for q, t, i, _ in G.values()]; print("stations", len(G), "share of the scatter of log turbidity the rule explains: min/median/max", np.round([min(allr2), np.median(allr2), max(allr2)], 2))
top5 = []
for q, t, i, _ in G.values(): L = q[i] * t[i]; k = np.argsort(-q[i])[:len(i) // 20]; top5.append((L[k].sum() / L.sum(), q[i][k].sum() / q[i].sum()))
print("share of mud / of water on the top 5 % days of flow, median station", np.round(np.median(top5, 0), 2))
for name, p, how in (("no link", 0, 0), ("R about 1.5", .06, 0), ("R about 2", .115, 0), ("R about 3", .235, 0), ("muddiest 1 % of days", .09, 1)):
    rows = []; fac = []
    for rep in range(12):
        one = []
        for s, (q, t, i, ln) in G.items():
            here = np.zeros(N, bool); here[i] = True; key = (t if how else q)[i]; hot = i[np.argsort(-key)[:len(i) // (100 if how else 20)]]
            a = np.where(rng.random(len(ln)) < p, rng.choice(hot, len(ln)), rng.choice(i, len(ln))); z = np.zeros(N + 31, int); np.add.at(z, a, 1); np.add.at(z, a + ln, -1)
            L = (np.cumsum(z)[:N] > 0) & here; lo = np.flatnonzero(L); st = np.flatnonzero(here & ~L)
            if len(lo) < 5: continue
            m = q * t; tot = m[i].sum(); left = m[st].sum(); g2, _ = rule(q, t, st, lo, X); g1, _ = rule(q, t, st, lo, X1); line = np.interp(lo, st, t[st])
            tr = m[lo].sum() / tot; e2 = (g2 * q[lo]).sum(); e1 = (g1 * q[lo]).sum(); eL = (line * q[lo]).sum(); d = len(lo) / len(i); w = q[lo].sum() / q[i].sum()
            h1, _ = rule(q, t, st, i, X1); h2, _ = rule(q, t, st, i, X); inl = L[i]; b1 = (h1 * q[i])[inl].sum() / (h1 * q[i]).sum(); b2 = (h2 * q[i])[inl].sum() / (h2 * q[i]).sum()
            one.append((d, w, tr, e1 / (e1 + left), e2 / (e2 + left), left / tot - 1, left / (1 - d) / tot - 1, (left + eL) / tot - 1, (left + e1) / tot - 1, (left + e2) / tot - 1, b1, b2))
        one = np.array(one); rows.append(one); fac.append([one[:, j].sum() / one[:, 0].sum() for j in (1, 2, 3, 4, 10, 11)])
    r = np.concatenate(rows); fac = np.array(fac); q90 = lambda v: f"{100*np.median(v):+.1f} ({100*np.percentile(v,5):+.0f} to {100*np.percentile(v,95):+.0f})"
    print(f"\n{name}: share lost, all stations: days {100*r[:,0].mean():.1f} water {100*r[:,1].mean():.1f} mud true {100*r[:,2].mean():.1f} mud by rule, straight {100*r[:,3].mean():.1f}, curved {100*r[:,4].mean():.1f}")
    print(" factor over days: water %.2f; mud true %.2f; rule straight %.2f; curved %.2f" % tuple(fac.mean(0)[:4]), "| error of rule factor (rule - truth), sd over 12 draws: straight %.2f curved %.2f" % ((fac[:, 2] - fac[:, 1]).std(), (fac[:, 3] - fac[:, 1]).std()), "bias %.2f %.2f" % ((fac[:, 2] - fac[:, 1]).mean(), (fac[:, 3] - fac[:, 1]).mean()))
    print(" rule on both sides (lost days and all days): straight %.2f curved %.2f, sd of the error %.2f %.2f" % (fac[:, 4].mean(), fac[:, 5].mean(), (fac[:, 4] - fac[:, 1]).std(), (fac[:, 5] - fac[:, 1]).std()))
    for j, n in ((5, "leave out"), (6, "scale up by days"), (7, "line between neighbours"), (8, "rule, straight"), (9, "rule, curved")): print("   error of the mud total, percent, median station (5 to 95 %):", n, q90(r[:, j]))
