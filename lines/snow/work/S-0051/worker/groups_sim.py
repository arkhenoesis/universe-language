"""S-0051 repair: groups of 3+ and 4+ meteors. INVENTED data only; no measured meteor is read.

One invented year: a network of 1000 cameras (explicit places and fields of view), clouds,
sporadic meteors, 40 weak and 8 strong showers with a rise and fall through the night,
measuring errors, double entries. Then: chance groups (true order against jittered clocks),
planted groups like the printed ones, planted real breakups.
usage: groups_sim.py SEED
"""
import numpy as np, sys, json
F4 = np.float32
SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 1
rng = np.random.default_rng(1000+SEED)
N_YEAR = 960_000
NCAM = (600, 280, 120); SIZE = (2600., 3600., 1800.); H = 95.0          # km
# strong showers: day of peak, width in days, meteors in the year, dispersion deg, speed km/s
SHOW = {"GEM": (347, 1.6, 50000, .45, 34.), "PER": (223, 3.0, 52000, .9, 59.), "ORI": (294, 4.0, 18000, .9, 66.),
        "QUA": (3, .4, 5000, .7, 41.), "LYR": (112, 1.2, 4000, .8, 47.), "SDA": (210, 6., 16000, 1.1, 41.),
        "TAU": (310, 15., 16000, 2., 28.), "LEO": (321, 3., 5000, .8, 70.)}
SETS = {"tight":  dict(T=10.0, ang=2.0, dv=2.0, D=400.),       # from known clusters + network errors
        "narrow": dict(T=5.0,  ang=1.5, dv=1.5, D=200.),
        "printed": dict(T=10.4, ang=4.5, dv=2.7, D=9000.)}      # widest values of the printed table
PRINTED = [(4,6.048),(4,10.368),(4,6.912),(5,8.),(4,.864),(5,1.728),(4,2.592),(4,.864),(7,7.776),(4,8.),(5,.864),(4,8.),(6,4.32),(4,6.912),(4,.864),(4,.864)]
MAIN = np.array([.33,.999,.83,.94,.5,.49,.98,.58,.998,.67])     # share of the main body, ten known clusters
R_POP = 2.3; MAGLIM = 4.6; FAINT = 5.5

def unit(n):
    x = rng.normal(size=(n, 3)); return x/np.linalg.norm(x, axis=1)[:, None]
def tilt(d, sig_deg):
    s = np.radians(sig_deg); s = s[:, None] if np.ndim(s) else s
    e = d + rng.normal(size=d.shape)*s; return e/np.linalg.norm(e, axis=1)[:, None]

# ---------------- network
class Net: pass
nets = []; cam0 = 0
for r, (nc, L) in enumerate(zip(NCAM, SIZE)):
    q = Net(); k = max(3, nc//50); c = rng.uniform(.15*L, .85*L, (k, 2)); w = rng.dirichlet(np.ones(k)*1.5)
    j = rng.choice(k, nc, p=w); q.pos = c[j]+rng.normal(0, 130, (nc, 2)); same = rng.random(nc) < .3     # 30 percent stand beside another camera
    for a in np.nonzero(same)[0][1:]: q.pos[a] = q.pos[rng.integers(0, a)]
    q.site = np.unique(np.round(q.pos, 3), axis=0, return_inverse=True)[1].ravel()+cam0; cam0 += nc
    az = rng.uniform(-np.pi, np.pi, nc); g = 20.; x = np.arange(-300, L+300, g)+g/2
    X, Y = np.meshgrid(x, x); cell = np.c_[X.ravel(), Y.ravel()]
    dx = cell[:, None]-q.pos[None]; d = np.hypot(dx[..., 0], dx[..., 1]); a = np.arctan2(dx[..., 1], dx[..., 0])-az
    see = (np.abs((a+np.pi) % (2*np.pi)-np.pi) < np.radians(44)) & (d > 35) & (d < 280)
    see &= rng.random(see.shape) < .95
    ok = np.array([len(np.unique(q.site[s])) >= 2 for s in see]); q.map = np.full(len(cell), -1); q.map[ok] = np.arange(ok.sum())
    see = see[ok]; d = d[ok]; m = see.sum(1).max(); q.cell = cell[ok]; q.nx = len(x)
    q.cam = np.full((len(see), m), -1, np.int32); q.off = np.zeros((len(see), m), F4)
    for i, s in enumerate(see):
        z = np.nonzero(s)[0]; q.cam[i, :len(z)] = z; q.off[i, :len(z)] = 5*np.log10(np.hypot(d[i, z], H)/100)
    q.w = (q.pos//400).astype(int).clip(0, 9); q.wc = q.w[:, 0]*10+q.w[:, 1]
    base = rng.random((366, 100)); q.open = (.6*base[:, None]+.4*rng.random((366, 13, 100))) > .5
    q.x0 = x[0]-g/2; q.g = g; nets.append(q)

def look(r, xy, mag, night, hour):
    """which stations record a meteor; returns up to 8 station numbers (-1 = none), number of stations"""
    q = nets[r]; ij = np.floor((xy-q.x0)/q.g).astype(int); inside = ((ij >= 0) & (ij < q.nx)).all(1); ij = ij.clip(0, q.nx-1)
    c = np.where(inside, q.map[ij[:, 1]*q.nx+ij[:, 0]], -1); cam = np.where(c[:, None] >= 0, q.cam[c], -1)
    op = q.open[night[:, None], hour.astype(int).clip(0, 12)[:, None], q.wc[cam]]
    p = 1/(1+np.exp((mag[:, None]+q.off[c]-MAGLIM)/.25))
    hit = (cam >= 0) & op & (rng.random(cam.shape) < p)
    s = np.where(hit, q.site[cam], -1); s = -np.sort(-s, axis=1)
    s[:, 1:][s[:, 1:] == s[:, :-1]] = -1; s = -np.sort(-s, axis=1); n = (s >= 0).sum(1)
    s = s[:, :8] if s.shape[1] >= 8 else np.pad(s, ((0, 0), (0, 8-s.shape[1])), constant_values=-1)
    return s.astype(np.int32), n
def mags(n): return FAINT+np.log(1-rng.random(n))/np.log(R_POP)
def where(r, n):
    q = nets[r]; return q.cell[rng.integers(0, len(q.cell), n)]+rng.uniform(-q.g/2, q.g/2, (n, 2))
def measure(d, v):
    n = len(v); bad = rng.random(n) < .2
    return tilt(d, np.where(bad, 1.2, .38)).astype(F4), (v+rng.normal(size=n)*np.where(bad, 1.2, .25)).astype(F4)

# ---------------- one year of meteors, region by region
share_r = np.array([.62, .26, .12])
sun = np.arange(365); src = unit(6); weakc = unit(40); weakv = rng.uniform(18, 68, 40); strong = {k: u for k, u in zip(SHOW, unit(len(SHOW)))}
n_strong = sum(s[2] for s in SHOW.values())
def sky(n_sp, n_wk):
    """directions, speeds, nights, code (0 sporadic, 1 weak shower, 2.. strong)"""
    k = rng.choice(6, n_sp); d = [tilt(src[k], 16.)]; v = [np.clip(rng.normal(np.array([28, 28, 60, 60, 35, 20])[k], 6), 12, 72)]
    act = 1+.35*np.sin((sun-150)/365*2*np.pi); nt = [rng.choice(365, n_sp, p=act/act.sum())]; c = [np.zeros(n_sp, int)]
    j = rng.integers(0, 40, n_wk); d.append(tilt(weakc[j], 1.5)); v.append(weakv[j]+rng.normal(0, .8, n_wk)); nt.append((j*9+rng.integers(0, 14, n_wk)) % 365); c.append(np.ones(n_wk, int))
    return d, v, nt, c
cat = []
for r in range(3):
    M = N_YEAR*share_r[r]; todo = {"bg": M*(1-n_strong/N_YEAR)}; todo.update({k: SHOW[k][2]*share_r[r] for k in SHOW})
    for name, want in todo.items():
        got = 0; out = []; eff = .25
        while got < want:
            n = int(min((want-got)/eff*1.03+200, 400000))
            if name == "bg":
                nw = int(n*.15); d, v, nt, c = sky(n-nw, nw); d = np.concatenate(d); v = np.concatenate(v); nt = np.concatenate(nt); c = np.concatenate(c); hour = rng.uniform(0, 11, n)
            else:
                pk, wd, _, disp, sp = SHOW[name]; d = tilt(np.repeat(strong[name][None], n, 0), disp); v = sp+rng.normal(0, .4, n)
                nt = np.round(pk+rng.laplace(0, wd, n)).astype(int) % 365; c = np.full(n, 2+list(SHOW).index(name)); hour = 11*rng.beta(2.2, 1.6, n)
            xy = where(r, n); mg = mags(n); s, ns = look(r, xy, mg, nt, hour); k = ns >= 2; eff = max(k.mean(), .01)
            got += k.sum(); out.append((nt[k]*86400.+hour[k]*3600+r*2e8, xy[k], d[k], v[k], c[k], s[k], ns[k], mg[k]))
        o = [np.concatenate(a)[:int(want)] for a in zip(*out)]; cat.append(o)
cat = [np.concatenate(a) for a in zip(*cat)]
t, xy, d, v, code, st, ns, mg = cat; dm, vm = measure(d, v); xy = xy+rng.normal(0, .5, xy.shape)
course = rng.uniform(0, 2*np.pi, len(t)); xy = np.c_[xy, course]
night = (t % 2e8//86400).astype(int)
peak = np.zeros(len(t), bool)
for i, k in enumerate(SHOW): 
    w = {"GEM": 3, "PER": 3, "ORI": 0, "QUA": 1}.get(k, 0)
    if w: peak |= (code == i+2) & (np.abs((night-SHOW[k][0]+182) % 365-182) <= w)
strat = np.where(peak, 2, np.where(code > 0, 1, 0))             # 0 outside showers, 1 showers, 2 peak nights of GEM PER QUA

def double(rate):
    """the same meteor entered twice (or three times) by disjoint sets of stations"""
    i = np.nonzero((ns >= 4) & (rng.random(len(t)) < rate))[0]; i = np.r_[i, i[(ns[i] >= 6) & (rng.random(len(i)) < .3)]]
    n = len(i); off = np.where(rng.random(n) < .85, rng.normal(0, .15, n), rng.uniform(-6, 6, n))
    e = rng.normal(size=(n, 2))*np.where(rng.random(n) < .85, 3., 15.)[:, None]
    a, b = measure(d[i], v[i]); return i, t[i]+off, xy[i]+np.c_[e, np.zeros(n)], a, b, np.full((n, 8), -2)-np.arange(n)[:, None]*10-np.arange(8)

# ---------------- finding groups
def shared(a, b): return ((a[..., :, None] == b[..., None, :]) & (a[..., :, None] >= 0)).any((-1, -2))
def dist(a, b): return np.hypot(a[..., 0]-b[..., 0], a[..., 1]-b[..., 1])      # third column: course of the track
def guard(xa, xb, sa, sb, dt, on=True):
    """True if surely two meteors: 30 km apart, or a common station saw both more than 2 s apart;
    and the second does not begin on the track of the first (within 10 km, 60 km along, 3 s)"""
    r = dist(xa, xb)
    if not on: return np.ones(len(r), bool)
    dx = xb-xa; c, q = np.cos(xa[:, 2]), np.sin(xa[:, 2]); al = np.abs(dx[:, 0]*c+dx[:, 1]*q); cr = np.abs(dx[:, 0]*q-dx[:, 1]*c)
    return ((r > 30) | (shared(sa, sb) & (r > 5) & (np.abs(dt) > 2))) & ~((cr < 10) & (al < 60) & (np.abs(dt) < 3))
def find(t, xy, d, v, st, T, ang, dv, D, on=True):
    """groups: an anchor and all that follow within T, close in direction, speed, place. returns (anchor, size)"""
    o = np.argsort(t); t, xy, d, v, st = t[o], xy[o], d[o], v[o], st[o]; hi = np.searchsorted(t, t+T); ca = np.cos(np.radians(ang)); I = []; J = []
    base = np.arange(len(t)); k = 1; act = base
    while True:
        act = act[act+k < hi[act]]
        if not len(act): break
        j = act+k; q = np.abs(v[act]-v[j]) < dv; i = act[q]; j = j[q]
        q = dist(xy[i], xy[j]) < D; i, j = i[q], j[q]; q = (d[i]*d[j]).sum(1) > ca; I.append(i[q]); J.append(j[q]); k += 1
    if not I: return np.zeros(0, int), np.zeros(0, int)
    I = np.concatenate(I); J = np.concatenate(J); g = guard(xy[I], xy[J], st[I], st[J], t[I]-t[J], on); I, J = I[g], J[g]
    s = np.lexsort((J, I)); I, J = I[s], J[s]; A, first, cnt = np.unique(I, return_index=True, return_counts=True)
    used = {}; res = []        # a second group that shares a member is the same event: keep the larger size
    for a, f, c in zip(A[cnt >= 2], first[cnt >= 2], cnt[cnt >= 2]):
        if a in used: continue
        mem = [a]
        for j in J[f:f+c]:
            m = np.array(mem[1:], int)
            if len(m) == 0 or guard(xy[m], np.repeat(xy[j][None], len(m), 0), st[m], np.repeat(st[j][None], len(m), 0), t[m]-t[j], on).all(): mem.append(j)
        if len(mem) < 3: continue
        old = next((used[m] for m in mem if m in used), None)
        if old is None: old = len(res); res.append([o[a], len(mem)])
        else: res[old][1] = max(res[old][1], len(mem))
        for m in mem: used.setdefault(m, old)
    return np.array([x[0] for x in res], int), np.array([x[1] for x in res], int)
def tab(a, s, strat): return [[int(((strat[a] == h) & (s >= m)).sum()) for m in (3, 4)] for h in range(3)]

out = {"n": [int((strat == h).sum()) for h in range(3)], "stations_median": float(np.median(ns)), "four_or_more": float((ns >= 4).mean())}
NJ = 12
for name, w in SETS.items():
    out[name] = {"true": tab(*find(t, xy, dm, vm, st, **w), strat)}
    if name == "printed" and SEED > 1: continue
    m = 3 if name == "printed" else NJ
    J = np.zeros((3, 2))
    for _ in range(m): J += np.array(tab(*find(t+rng.uniform(-60, 60, len(t)), xy, dm, vm, st, **w), strat))
    out[name]["jitter"] = (J/m).round(3).tolist()
# pairs, for the pilot: chance pairs of the same direction, 30 to 200 km apart, by gap in time
def pairs(t):
    o = np.argsort(t); T, X, Dd, V = t[o], xy[o], dm[o], vm[o]; n = 0; act = np.arange(len(T)); k = 1; hi = np.searchsorted(T, T+10)
    while len(act := act[act+k < hi[act]]):
        j = act+k; q = np.abs(V[act]-V[j]) < 2; i, j = act[q], j[q]; q = (Dd[i]*Dd[j]).sum(1) > np.cos(np.radians(2)); i, j = i[q], j[q]
        d0 = dist(X[i], X[j]); n += ((d0 > 30) & (d0 < 200)).sum(); k += 1
    return int(n)
out["chance pairs 30-200 km, 10 s"] = pairs(t)
def split(rate):
    """one meteor cut in two pieces: same stations, begin 5 to 40 km further on, up to 1.5 s later"""
    i = np.nonzero(rng.random(len(t)) < rate)[0]; i = np.r_[i, i[rng.random(len(i)) < .2]]; L = rng.uniform(5, 40, len(i)); a = course[i]
    c, e = measure(d[i], v[i]); return i, t[i]+L/v[i], xy[i]+np.c_[L*np.cos(a), L*np.sin(a), 0*a], c, e, st[i]
# double entries and cut meteors
for rate in (.01, .05):
    i, a, b, c, e, s2 = [np.concatenate(z) for z in zip(double(rate), split(rate))]; T = np.r_[t, a]; X = np.r_[xy, b]; Dd = np.r_[dm, c]; V = np.r_[vm, e]; S = np.r_[st, s2]; H2 = np.r_[strat, strat[i]]
    for on in (False, True): out["double %.2f guard %s" % (rate, on)] = tab(*find(T, X, Dd, V, S, **SETS["tight"], on=on), H2)
    out["double entries added %.2f" % rate] = len(i)

# ---------------- planted groups like the printed ones: share found
def groups_eval(gid, t, xy, d, v, st, w, loss):
    """each group alone; loss = chance that a close follower (common station) is lost or spoiled"""
    n3 = n4 = 0; o = np.lexsort((t, gid)); gid, t, xy, d, v, st = gid[o], t[o], xy[o], d[o], v[o], st[o]; G, f, c = np.unique(gid, return_index=True, return_counts=True)
    size = np.zeros(len(G), int)
    for q, (a, m) in enumerate(zip(f, c)):
        if m < 3: continue
        ix = np.arange(a, a+m)
        if loss:
            keep = [ix[0]]
            for j in ix[1:]:
                near = any(dist(xy[j], xy[k]) < 200 for k in keep)
                if not (near and rng.random() < loss): keep.append(j)
            ix = np.array(keep)
        best = 0
        for s, a0 in enumerate(ix):
            r = ix[s+1:]; r = r[(t[r]-t[a0] <= w["T"]) & (np.abs(v[r]-v[a0]) < w["dv"]) & (d[r]@d[a0] > np.cos(np.radians(w["ang"]))) & (dist(xy[r], xy[a0]) < w["D"])]
            mem = [a0]
            for j in r:
                m2 = np.array(mem); 
                if guard(xy[m2], np.repeat(xy[j][None], len(m2), 0), st[m2], np.repeat(st[j][None], len(m2), 0), t[m2]-t[j]).all(): mem.append(j)
            best = max(best, len(mem))
        size[q] = best
    return size
Q = 3000; gid = []; tt = []; pos = []; S = []
for g in range(Q):
    n, span = PRINTED[rng.integers(16)]; R = 10**rng.uniform(np.log10(15), np.log10(700))      # widest distance, from the volumes of known clusters
    p = unit(n)[:, :2]*rng.random(n)[:, None]**.5; wd = max(np.hypot(*(a-b)) for a in p for b in p); p = p/wd*R
    x = np.r_[0, rng.random(n-2), 1]*span; same = rng.random(n) < .6
    s = np.where(same[:, None], np.array([7]), -5-np.arange(n)[:, None]*3-rng.integers(100, 10**6)); S.append(np.c_[s, np.full((n, 7), -1)]); gid += [g]*n; tt += list(x); pos.append(p)
gid = np.array(gid); tt = np.array(tt); pos = np.concatenate(pos); S = np.concatenate(S); pos = np.c_[pos, rng.uniform(0, 2*np.pi, Q)[gid]]; u = unit(Q)[gid]; sp = rng.uniform(20, 68, Q)[gid]
a, b = measure(u, sp)
for name in ("tight", "narrow"):
    for loss in (0, .3, .6):
        z = groups_eval(gid, tt, pos, a, b, S, SETS[name], loss); out["found printed-like %s loss %.1f" % (name, loss)] = [round(float((z >= m).mean()), 3) for m in (3, 4)]

# end to end: 300 groups put into the year among the sporadic meteors; how many more groups outside showers?
k = np.nonzero(gid < 300)[0]; host = np.nonzero(strat == 0)[0][rng.integers(0, (strat == 0).sum(), 300)][gid[k]]
a, b = measure(d[host], v[host]); S2 = np.where(S[k] > 0, S[k]+10**7+gid[k][:, None], S[k])
z = tab(*find(np.r_[t, t[host]+1800+tt[k]], np.r_[xy, xy[host]*[1, 1, 0]+pos[k]], np.r_[dm, a], np.r_[vm, b], np.r_[st, S2], **SETS["tight"]), np.r_[strat, np.zeros(len(k), int)])
out["end to end: share of 300 planted groups found (3+, 4+)"] = [round((z[0][m]-out["tight"]["true"][0][m])/300, 3) for m in (0, 1)]

# ---------------- real breakups: how many days back can we see?
DAYS = 20.; Q = 120000; NF = 25
def breakups(kind):
    rows = {3: 0., 4: 0.}; one = 0.; info = []
    for r in range(3):
        n = int(Q*share_r[r]); x0 = where(r, n); M = mags(n); nt = rng.integers(0, 365, n); hr = rng.uniform(0, 11, n)
        one += (look(r, x0, M, nt, hr)[1] >= 2).sum(); age = rng.uniform(0, DAYS, n)*86400
        f = np.zeros((n, NF))
        if kind == "chips":
            F = MAIN[rng.integers(0, 10, n)]; z = (rng.random((n, NF-1)))**(-1/.9); f[:, 0] = F; f[:, 1:] = z/z.sum(1)[:, None]*(1-F)[:, None]
        else: f[:, :4] = .25
        with np.errstate(divide="ignore"): mf = M[:, None]-2.5*np.log10(f)
        mass = .1*10**(-.4*np.where(np.isfinite(mf), mf, 30)); acc = 2.5e-6*(.0025/mass)**(1/3)           # push of sunlight, m/s2
        w = 10**rng.uniform(-1.5, 0, n); anti = unit(n); anti[:, 2] = np.abs(anti[:, 2])+.2; anti /= np.linalg.norm(anti, axis=1)[:, None]
        sp = rng.uniform(20, 68, n); el = np.arcsin(np.sqrt(rng.uniform(.06, 1, n))); az = rng.uniform(0, 2*np.pi, n)
        vel = np.c_[np.cos(el)*np.cos(az), np.cos(el)*np.sin(az), -np.sin(el)]
        eject = rng.normal(size=(n, NF, 3)); eject /= np.linalg.norm(eject, axis=2)[..., None]; eject *= (w[:, None]*np.minimum(1, (f/.02+1e-9)**(-1/6)))[..., None]
        sep = (eject*age[:, None, None]+.5*acc[..., None]*(age**2)[:, None, None]*anti[:, None])/1e3                     # km
        dt = -sep[..., 2]/(sp*vel[:, 2])[:, None]; pl = sep[..., :2]+(vel[:, None, :2]*sp[:, None, None])*dt[..., None]
        ref = pl[:, :1]; ref0 = dt[:, :1]; dt = dt-ref0; pl = pl-ref
        ii, jj = np.nonzero((mf < FAINT) & (np.abs(dt) < 30) & (np.hypot(pl[..., 0], pl[..., 1]) < 900))
        s, m = look(r, x0[ii]+pl[ii, jj], mf[ii, jj], nt[ii], hr[ii]); k = m >= 2; ii, jj, s = ii[k], jj[k], s[k]
        a, b = measure(vel[ii], sp[ii]); z = groups_eval(ii, dt[ii, jj], np.c_[x0[ii]+pl[ii, jj], az[ii]], a, b, s, SETS["tight"], 0); G = np.unique(ii)
        for m in (3, 4): rows[m] += (z >= m).sum()
        info += [(age[g]/86400, w[g], M[g], np.unique(jj[ii == g]).size) for g, q in zip(G, z) if q >= 3]
    I = np.array(info); q = lambda c: [round(float(x), 2) for x in np.percentile(I[:, c], (10, 50, 90))]
    return {"lookback_days_3": DAYS*rows[3]/one, "lookback_days_4": DAYS*rows[4]/one, "seen": len(I), "age_days": q(0), "parting_m_s": q(1), "parent_mag": q(2), "of_all_parents": rows[3]/Q}
for kind in ("chips", "four equal"): out["breakup "+kind] = breakups(kind)
print(json.dumps(out, indent=1))
