"""S-0023, main worker. Can a far planet hide in the fitted mass of the ring beyond Neptune? INVENTED data only.
Small pushes on a Kepler orbit of Saturn (and Jupiter); ranges from the Earth; first order in all pushes.
Planet: M Earth masses at d au, tide M/d^3 in direction n. Ring: circles at 39.4, 44, 47.5 au, one third of the mass each, in the ecliptic.
Orbit elements and the size and dates of the noise are written from memory (assumption), not taken from a data file."""
import numpy as np
from scipy.integrate import solve_ivp
G = 2.9591220828e-4; ME = 3.0034896e-6 * G; AU = 1.495978707e11; rad = np.radians; yr = 365.25
def kep(a, e, i, O, w, L, t):                       # w = longitude of perihelion, L at J2000, t in days
    n = np.sqrt(G / a**3); M = rad(L - w) + n * t; E = M
    for _ in range(9): E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    x, y = a * (np.cos(E) - e), a * np.sqrt(1 - e * e) * np.sin(E); o = rad(w - O); O, i = rad(O), rad(i)
    X, Y = x * np.cos(o) - y * np.sin(o), x * np.sin(o) + y * np.cos(o)
    return np.array([X * np.cos(O) - Y * np.sin(O) * np.cos(i), X * np.sin(O) + Y * np.cos(O) * np.cos(i), Y * np.sin(i)])
SAT = (9.5371, .0539, 2.486, 113.66, 92.60, 49.95); JUP = (5.2029, .0484, 1.304, 100.47, 14.73, 34.40); EAR = (1.0, .0167, 0., 0., 102.94, 100.46)
ph = np.linspace(0, 2 * np.pi, 240, endpoint=False)
P = np.concatenate([R * np.c_[np.cos(ph), np.sin(ph), 0 * ph] for R in (39.4, 44., 47.5)])
def ring(r): D = P - r; return (D / (np.sum(D * D, 1)**1.5)[:, None]).mean(0) * ME          # per Earth mass
def tide(k, l): return lambda r: ME * np.eye(3)[k] * r[l] if k == l else ME * (np.eye(3)[k] * r[l] + np.eye(3)[l] * r[k])
def respond(orb, forces, t0, ts):
    """partials of the position: six start values, then one for each force"""
    m = 6 + len(forces)
    def f(t, y):
        Y = y.reshape(m, 6); r = kep(*orb, t); d = np.linalg.norm(r); A = G * (3 * np.outer(r, r) / d**5 - np.eye(3) / d**3)
        out = np.zeros_like(Y); out[:, :3] = Y[:, 3:]; out[:, 3:] = Y[:, :3] @ A
        for j, F in enumerate(forces): out[6 + j, 3:] += F(r)
        return out.ravel()
    y0 = np.zeros((m, 6)); y0[:6] = np.eye(6)
    return solve_ivp(f, (t0, ts[-1] + 1), y0.ravel(), t_eval=ts, rtol=1e-9, atol=1e-18, max_step=60).y.reshape(m, 6, -1)[:, :3]
forces = [ring] + [tide(0, 0), tide(1, 1), tide(2, 2), tide(0, 1), tide(0, 2), tide(1, 2)]
def ranges(orb, t0, ts):
    Q = respond(orb, forces, t0, ts); u = kep(*orb, ts) - kep(*EAR, ts); u /= np.linalg.norm(u, axis=0)
    return np.einsum("jkt,kt->jt", Q, u).T * AU      # metres; columns: 6 start values, ring, 6 tide parts
D = lambda y: (y - 2000) * yr
s1 = np.sort(np.r_[np.linspace(D(2004.5), D(2014.3), 150)]); s2 = np.linspace(D(2006.2), D(2016.6), 10); s3 = np.linspace(D(2017.35), D(2017.7), 9)
ts = np.r_[s1, s2, s3]; o = np.argsort(ts); ts = ts[o]; sg = np.r_[0 * s1 + 25., 0 * s2 + 6., 0 * s3 + 3.][o]
S = ranges(SAT, D(2004.4), ts) / sg[:, None]
tj = np.linspace(D(2016.65), D(2019.9), 20); J = ranges(JUP, D(2016.6), tj) / 15.
def vec(lon, lat, M, d): n = np.array([np.cos(rad(lat)) * np.cos(rad(lon)), np.cos(rad(lat)) * np.sin(rad(lon)), np.sin(rad(lat))]); T = M / d**3 * (3 * np.outer(n, n) - np.eye(3)); return np.array([T[0, 0], T[1, 1], T[2, 2], T[0, 1], T[0, 2], T[1, 2]])
def study(name, blocks):
    n = sum(len(b) for b in blocks); k = 6 * len(blocks); X = np.zeros((n, k + 7)); a = 0
    for q, b in enumerate(blocks): X[a:a + len(b), 6 * q:6 * q + 6] = b[:, :6]; X[a:a + len(b), k:] = b[:, 6:]; a += len(b)
    X[:, :k] /= np.linalg.norm(X[:, :k], axis=0); Q, _ = np.linalg.qr(X[:, :k]); Z = X[:, k:] - Q @ (Q.T @ X[:, k:])
    g = Z[:, 0]; sr = 1 / np.linalg.norm(g); print(f"\n{name}: error of the ring mass {sr:.5f} Earth masses")
    print("planet 6 Earth masses at 500 au | shift of the ring mass (min, max over longitude) | sigma seen without ring free | with ring free (min, median, max)")
    for lat in (0, 20, 40):
        r = np.array([(lambda s: (g @ s * sr**2, np.linalg.norm(s), np.linalg.norm(s - g * (g @ s) * sr**2)))(Z[:, 1:] @ vec(l, lat, 6, 500.)) for l in range(0, 360, 5)])
        i = np.argmax(np.abs(r[:, 0])); print(f"  latitude {lat:2d}: {r[:,0].min():+.4f}, {r[:,0].max():+.4f} at longitude {5*np.argmax(r[:,0])} | {r[:,1].min():.1f}, {np.median(r[:,1]):.1f}, {r[:,1].max():.1f} | {r[:,2].min():.1f}, {np.median(r[:,2]):.1f}, {r[:,2].max():.1f}")
    best = max(((lambda s: (g @ s * sr**2 / max(np.linalg.norm(s - g * (g @ s) * sr**2), 1e-9), l, lat, g @ s * sr**2, np.linalg.norm(s - g * (g @ s) * sr**2)))(Z[:, 1:] @ vec(l, lat, 6, 500.)) for l in range(0, 360, 3) for lat in range(-60, 61, 5)))
    print(f"  best hiding place: longitude {best[1]}, latitude {best[2]}: ring mass shift {best[3]:+.4f}, {best[4]:.2f} sigma left; hidden ring mass at two sigma left: {2*best[0]:+.4f}")
    for need in (.041,): f = need / best[3]; print(f"  to make {need} Earth masses of ring there: {6*f:.0f} Earth masses at 500 au, {6*f*(300/500)**3:.1f} at 300 au; it would leave {best[4]*f:.1f} sigma")
study("Saturn alone", [S]); study("Saturn and Jupiter", [S, J])
Sx = S.copy(); keep = sg > 5; study("Saturn without the last three-metre points", [S[keep]])
