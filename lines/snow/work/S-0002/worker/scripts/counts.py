"""S-0002 (d): an honest test of Q > 0 from N joint shots along each of three axes. Invented worlds, fixed seed."""
import numpy as np
from statistics import NormalDist
rng = np.random.default_rng(99)
def pure_edge(v):       # n two-state parts, v[0] = sum of the others: pure whole, Q = 0 exactly; strongly correlated shots
    n = len(v); p = np.zeros(2**n, complex); p[0] = np.sqrt(1-v[0])
    for j in range(1, n): p[(1 << (n-1)) | (1 << (n-1-j))] = np.sqrt(v[j])
    return np.outer(p, p.conj())
def product(v):
    r = np.eye(1)
    for x in v: r = np.kron(r, np.diag([1-x, x]))
    return r.astype(complex)
P = [np.array([[0,1],[1,0]]), np.array([[0,-1j],[1j,0]]), np.diag([1.,-1])]
def tables(rho, n, turn):
    """outcome probabilities of the three settings; each part looks along its own turned axes"""
    out = []; U = [np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0] if turn else np.eye(2) for _ in range(n)]
    for a in range(3):
        V = np.eye(1)
        for u in U: V = np.kron(V, np.linalg.eigh(P[a])[1][:, ::-1].conj().T @ u)
        out.append(np.clip(np.einsum('ij,jk,ik->i', V, rho, V.conj()).real, 0, None))
    return [p/p.sum() for p in out]
def test(tab, n, N, level=.05):
    signs = 1-2*((np.arange(2**n)[:, None] >> np.arange(n-1, -1, -1)) & 1)
    half = [[rng.multinomial(N//2, p) for p in tab] for _ in (0, 1)]
    r = np.array([[c @ signs/(N//2) for c in h] for h in half])                 # half, axis, part
    full = r.mean(0); size = np.linalg.norm(full, axis=0); plug = (1-np.minimum(size, 1))/2
    z = NormalDist().inv_cdf(1-level/n); hit = hitn = False; k = int(np.argmax(plug)); best = None
    T = 0; var = 0
    for h in (0, 1):                                                          # directions of the others from the other half
        m = r[1-h]/np.maximum(np.linalg.norm(r[1-h], axis=0), 1e-12); m = m.copy(); m[:, k] = full[:, k]/max(size[k], 1e-12)
        T += .5*((1-r[h][:, k] @ m[:, k])/2 - sum((1-r[h][:, j] @ m[:, j])/2 for j in range(n) if j != k))
        for a in range(3):
            w = m[a]/2; w = np.where(np.arange(n) == k, -w, w); y = signs @ w; c = half[h][a]; M = c.sum(); mu = c @ y/M
            var += .25*((c @ (y-mu)**2 + 2*np.abs(y).max()**2)/M)/M              # two extra worst shots keep the error honest near purity
    naive = 2*plug.max()-plug.sum()
    return T, np.sqrt(var), T > z*np.sqrt(var), naive > 0
print('False alarms at the edge Q = 0 (aim: at most 0.05). 2000 runs each. columns: naive "Q-hat > 0" | test | mean T')
for n, name, v in [(2,'nearly pure',(.01,.01)), (3,'nearly pure',(.02,.01,.01)), (5,'nearly pure',(.04,.01,.01,.01,.01)), (5,'one busy partner',(.2,.2,0,0,0)),
                   (3,'middle',(.3,.2,.1)), (2,'fully mixed',(.5,.5)), (3,'fully mixed k',(.5,.3,.2)), (5,'all pure',(0,0,0,0,0))]:
    for kind, f in (('pure whole', pure_edge), ('independent', product)):
        for N in (100, 1000, 10000):
            a = []
            for w in range(20):
                tab = tables(f(v), n, True); a += [test(tab, n, N) for _ in range(100)]
            a = np.array(a, float); print(f'  n={n} {name:17s} {kind:12s} N={N:6d}  {a[:,3].mean():.3f} | {a[:,2].mean():.3f} | {a[:,0].mean():+.4f}')
print('Power: chance to see Q > 0')
for v in [(.05,.005,.005), (.1,.01,.01,.01,.01), (.3,.1,.1), (.5,.2,.2)]:
    print('  ', v, 'Q', round(2*max(v)-sum(v), 3), {N: float(np.mean([test(tables(product(v), len(v), True), len(v), N)[2] for _ in range(400)]).__round__(2)) for N in (100, 300, 1000, 3000, 10000)})
print('Faults, N = 10000, true whole pure and unlinked, v = 0 (3 parts):')
for e in (.001, .003, .01, .03):
    print('   readout flips of part 1 only, rate', e, 'alarm', np.mean([test(tables(product((e, 0, 0)), 3, False), 3, 10000)[2] for _ in range(400)]).round(3),
          '| the same rate in all parts', np.mean([test(tables(product((e, e, e)), 3, False), 3, 10000)[2] for _ in range(400)]).round(3))
for ang in (.05, .1, .2, .4):                                                 # part 1 turns by ang between settings, always pure
    def drift():
        t = []
        for a in range(3):
            th = np.pi/4 + ang*(a-1); s = np.array([np.cos(th/2), np.sin(th/2)*np.exp(1j*np.pi/4)]); q = np.kron(np.outer(s, s.conj()), np.diag([1,0,0,0])); t.append(tables(q, 3, False)[a])
        return t
    r = [float(np.dot(p, [1]*4+[-1]*4)) for p in drift()]
    print('   part 1 turns by', ang, 'between settings: apparent v', round((1-np.linalg.norm(r))/2, 4), 'alarm', np.mean([test(drift(), 3, 10000)[2] for _ in range(400)]).round(3))
