"""S-0025: seven dipoles that share sources. Units 1e-2, equatorial. Usage: python3 -I shared.py
All inputs are numbers printed in papers or in the founding log; no catalogue is read."""
import os, sys, site
os.environ['OMP_NUM_THREADS'] = os.environ['OPENBLAS_NUM_THREADS'] = '4'
sys.path.append(site.getusersitepackages())
import numpy as np
from scipy.stats import chi2, norm

def u(ra, de):
    ra, de = np.radians(ra), np.radians(de)
    return np.array([np.cos(de)*np.cos(ra), np.cos(de)*np.sin(ra), np.sin(de)])
S = u(167.94, -6.94)
G = np.array([[-0.0548755604,-0.8734370902,-0.4838350155],[0.4941094279,-0.4448296300,0.7469822445],[-0.8676661490,-0.1980763734,0.4559837762]])
def gal(v):
    g = G@v; return np.degrees(np.arctan2(g[1], g[0])) % 360, np.degrees(np.arcsin(np.clip(g[2]/np.linalg.norm(g, axis=0), -1, 1)))
def gvec(l, b): return G.T@u(l, b)

VEC = ['NVSS','RACS-low','CatWISE','MALS']; PRO = ['LoTSS-DR2','RACS-mid','VLASS']; ALL = VEC+PRO
V = {'NVSS':(1.54,.36,148.1,13.5,-9.5,15.8,.435),'RACS-low':(1.80,.29,191.1,10.8,6.0,14.2,.454),
     'CatWISE':(1.51,.16,141,5,-6,6,.72),'MALS':(.67,.30,176,30,20,36,.40)}
P = {'LoTSS-DR2':(1.39,.44,.405),'RACS-mid':(1.15,.33,.443),'VLASS':(.55,.32,.456)}
# sources per cell of 3.357 square degrees, from arXiv 2509.16732, tables 1 and 3
DENS = {'NVSS':263125/8364,'RACS-low':330540/7347,'LoTSS-DR2':376658/1267,'RACS-mid':237069/7365,'VLASS':275516/8369}

# ---------- sky and masks
N = 100000; q = np.arange(N)+.5; z = 1-2*q/N; ph = np.pi*(1+5**.5)*q
X = np.array([np.sqrt(1-z*z)*np.cos(ph), np.sqrt(1-z*z)*np.sin(ph), z])
L_, B_ = gal(X); DE = np.degrees(np.arcsin(X[2])); RA = np.degrees(np.arctan2(X[1], X[0])) % 360
hi = np.abs(B_) > 10
MASK = {'NVSS':hi&(DE>-39),'VLASS':hi&(DE>-40),'RACS-low':hi&(DE>-78)&(DE<28),'RACS-mid':hi&(DE>-78)&(DE<28),
        'CatWISE':np.abs(B_)>30,'MALS':hi&(DE<30),
        'LoTSS-DR2':hi&(((RA>120)&(RA<255)&(DE>30)&(DE<65))|(((RA>345)|(RA<35))&(DE>18)&(DE<34)))}
def design(c, pts): return np.vstack([np.ones(pts.shape[1]), pts]) if c in VEC else np.vstack([np.ones(pts.shape[1]), S@pts])

def leak(c):
    """What a fit with the direction held on S reads from a true dipole vector d: g.d"""
    v = X[:, MASK[c]]; D = design(c, v); return np.linalg.solve(D@D.T, D@v.T)[1]

def noise_cov(a, b, dens_ab, da, db):
    """counting-noise covariance of the dipoles of a and b, per common source density (per cell)"""
    m = MASK[a]&MASK[b]; va, vb, vm = X[:, MASK[a]], X[:, MASK[b]], X[:, m]
    A, Bm = design(a, va), design(b, vb); cell = 12288/N
    I = design(a, vm)@design(b, vm).T*dens_ab*cell
    C = np.linalg.inv(A@A.T*da*cell)@I@np.linalg.inv(Bm@Bm.T*db*cell); return C[1:, 1:]*1e4

# ---------- how many sources are common: one source list, own slope for each source
def common(seed=1, n=4000000, x=.9, a=(-.85, .20), err=.05):
    r = np.random.default_rng(seed); s14 = 2.*(1-r.random(n))**(-1/x); al = r.normal(*a, n)     # mJy at 1.4 GHz
    f = {'NVSS':(1400,20),'RACS-low':(887.5,20),'RACS-mid':(1367.5,20),'VLASS':(3000,10)}
    on = {c: s14*(nu/1400)**al*np.exp(r.normal(0, err, n)) > cut for c, (nu, cut) in f.items()}
    k = {c: on[c].sum() for c in on}
    return {(a, b): (on[a]&on[b]).sum()/np.sqrt(k[a]*k[b]) for a in on for b in on if a < b}, {c: k[c]/k['NVSS'] for c in k}
FC, REL = common()
MATCH = {'NVSS':1,'RACS-low':.97,'RACS-mid':.99,'VLASS':.81}                                      # printed match rates, table 4
def f_common(a, b, scale):
    if a == b: return 1.
    if 'CatWISE' in (a, b) or 'MALS' in (a, b): return 0.
    if 'LoTSS-DR2' in (a, b):                                                                       # nearly all bright sources are in the deep list
        o = b if a == 'LoTSS-DR2' else a; return min(1, scale)*.9*np.sqrt(DENS[o]/DENS['LoTSS-DR2'])
    k = FC[tuple(sorted((a, b)))]; return min(k, scale*k*min(MATCH[a], MATCH[b]))

def root(C, p): w, U = np.linalg.eigh(C); return (U*w**p)@U.T
def published():
    y = []; blocks = []
    for c in ALL:
        if c in VEC:
            D, sD, ra, sra, de, sde, ex = V[c]; n = u(ra, de); r, d = np.radians([ra, de])
            er = np.array([-np.sin(r), np.cos(r), 0]); ed = np.array([-np.sin(d)*np.cos(r), -np.sin(d)*np.sin(r), np.cos(d)])
            y += list(D*n-ex*S); blocks.append(sD**2*np.outer(n, n)+(D*np.radians(sra)*np.cos(d))**2*np.outer(er, er)+(D*np.radians(sde))**2*np.outer(ed, ed))
        else: D, s, ex = P[c]; y.append(D-ex); blocks.append(np.array([[s*s]]))
    return np.array(y), blocks
SL = {}; k = 0
for c in ALL: SL[c] = slice(k, k+(3 if c in VEC else 1)); k = SL[c].stop
Y0, BL = published()

def setup(scale, true_projection, tau_vec=True):
    """C: errors with shared sources; M: what each row reads from a shared vector; T: shape of the survey scatter"""
    n = len(Y0); C = np.zeros((n, n)); M = np.zeros((n, 3)); T = np.zeros((n, n))
    for a, Ca in zip(ALL, BL):
        C[SL[a], SL[a]] = Ca; g = np.eye(3) if a in VEC else (leak(a) if true_projection else S)[None]
        M[SL[a]] = g; T[SL[a], SL[a]] = np.eye(3) if a in VEC else (g@g.T if tau_vec else 1.)
    if scale:
        for i, a in enumerate(ALL):
            for j, b in enumerate(ALL):
                f = f_common(a, b, scale) if i < j else 0
                if f:
                    Pa, Pb = noise_cov(a, a, DENS[a], DENS[a], DENS[a]), noise_cov(b, b, DENS[b], DENS[b], DENS[b])
                    Pab = noise_cov(a, b, f*np.sqrt(DENS[a]*DENS[b]), DENS[a], DENS[b])
                    K = root(BL[i], .5)@root(Pa, -.5)@Pab@root(Pb, -.5)@root(BL[j], .5); C[SL[a], SL[b]] = K; C[SL[b], SL[a]] = K.T
    return C, M, T

TG = np.arange(0, 2.01, .02)
class Fit:
    def __init__(s, C, M, T):
        s.C, s.M, s.T = C, M, T; s.K = np.array([np.linalg.inv(C+t*t*T) for t in TG]); s.ld = np.array([np.linalg.slogdet(k)[1] for k in s.K])
        s.F = np.linalg.inv(M.T@s.K@M); s.Q = s.K-s.K@M@s.F@M.T@s.K
    def many(s, Ys):
        q0 = np.einsum('bi,tij,bj->bt', Ys, s.K, Ys, optimize=True)-s.ld; q1 = np.einsum('bi,tij,bj->bt', Ys, s.Q, Ys, optimize=True)-s.ld
        i = q1.argmin(1); return q0.min(1)-q1.min(1), q1[:, 0]-q1.min(1), i, q0.argmin(1), q1
    def one(s, y):
        lr, lt, i, i0, q1 = s.many(y[None]); i = i[0]; R = s.F[i]@s.M.T@s.K[i]@y; m = np.linalg.norm(R); h = R/m
        return dict(R=R, m=m, s=np.sqrt(h@s.F[i]@h), tau=TG[i], lr=lr[0], lt=lt[0], p=.5*chi2.sf(lt[0], 1) if lt[0] > 0 else .5,
                    tau0=TG[i0[0]], c0=q1[0, 0]+s.ld[0], R0=s.F[0]@s.M.T@s.K[0]@y)

def run(name, y, C, M, T, B=4000):
    F = Fit(C, M, T); o = F.one(y); n = len(y); r = np.random.default_rng(1480); l, b = gal(o['R']); out = []
    for t in (.3, o['tau0'], 1.3*o['tau0']):
        Z = F.many(r.multivariate_normal(np.zeros(n), C+t*t*T, B))[0]; out.append(((Z >= o['lr']).sum()+1)/(B+1))
    Z = F.many(r.multivariate_normal(M@o['R0'], C, B))[1]; pt = ((Z >= o['lt']).sum()+1)/(B+1)
    away = np.degrees(np.arccos(o['R']@S/o['m']))
    print('%-46s |R| %.2f +- %.2f tau %.2f | gal (%3.0f,%3.0f) %2.0f deg off | scatter: chi2 %.1f p %.4f simulated %.4f | nothing shared: chance %.4f %.4f %.4f (%.1f to %.1f)' % (
        name, o['m'], o['s'], o['tau'], l, b, away, o['c0'], o['p'], pt, *out, norm.isf(max(out)/2), norm.isf(min(out)/2))); return o

def tests():
    print('== tests')
    for c in MASK:
        if c in DENS: print('  mask %-10s %5.0f cells; paper %5d' % (c, MASK[c].mean()*12288, {'NVSS':8364,'RACS-low':7347,'LoTSS-DR2':1267,'RACS-mid':7365,'VLASS':8369}[c]))
    old = dict(MASK); full = np.ones(N, bool); MASK['NVSS'] = MASK['RACS-low'] = MASK['LoTSS-DR2'] = full
    A = noise_cov('NVSS','NVSS',30,30,30); print('  full sky, equal sources: correlation %.6f; error %.4f, by hand sqrt(3/N) = %.4f' % ((noise_cov('NVSS','RACS-low',30,30,30)/A)[0,0], A[0,0]**.5, 100*np.sqrt(3/(30*12288))))
    print('  full sky, fixed direction: reads', np.round(leak('LoTSS-DR2'), 4), 'direction of motion', np.round(S, 4)); MASK.update(old)
    r = np.random.default_rng(7); ca, cb = MASK['NVSS'], MASK['RACS-mid']; f = .6; d = 2.; est = []                     # invented skies, 2 sources per point density
    Aa = np.linalg.inv(design('NVSS', X[:, ca])@design('NVSS', X[:, ca]).T*d); Ab = np.linalg.inv(design('RACS-mid', X[:, cb])@design('RACS-mid', X[:, cb]).T*d)
    for _ in range(1500):
        com = r.poisson(f*d, N); na = com+r.poisson((1-f)*d, N); nb = com+r.poisson((1-f)*d, N)
        est.append(np.r_[(Aa@design('NVSS', X[:, ca])@na[ca])[1:], (Ab@design('RACS-mid', X[:, cb])@nb[cb])[1:]])
    E_ = np.array(est); rho = np.corrcoef(E_.T)[:3, 3]; cell = 12288/N; dc = d/cell
    Pa, Pb, Pab = noise_cov('NVSS','NVSS',dc,dc,dc), noise_cov('RACS-mid','RACS-mid',dc,dc,dc), noise_cov('NVSS','RACS-mid',f*dc,dc,dc)
    print('  invented skies, 60 percent common: correlation', np.round(rho, 3), 'formula', np.round(Pab[:, 0]/np.sqrt(np.diag(Pa)*Pb[0,0]), 3))
    dv = .03*u(200, 60); v = X[:, MASK['LoTSS-DR2']]; D = design('LoTSS-DR2', v); w = 1+dv@v
    print('  planted dipole of 3e-2 towards (200, 60): fixed-direction fit in LoTSS mask reads %.3fe-2, formula %.3fe-2, plain projection %.3fe-2' % ((lambda t: 100*t[1]/1)(np.linalg.solve(D@D.T, D@w)), 100*leak('LoTSS-DR2')@dv, 100*S@dv))

if __name__ == '__main__':
    tests()
    print('== common sources'); print('  density relative to NVSS, model:', {c: round(float(v), 2) for c, v in REL.items()}, ' printed:', {c: round(DENS[c]/DENS['NVSS'], 2) for c in REL})
    for i, a in enumerate(ALL):
        for b in ALL[i+1:]:
            f = f_common(a, b, 1)
            if f: print('  %-9s %-9s common part %.2f (half to high: %.2f to %.2f)' % (a, b, f, f_common(a, b, .5), f_common(a, b, 9)))
    print('== what the fixed-direction rows read: along the motion (must be 1) and sideways')
    for c in PRO: g = leak(c); side = g-(g@S)*S; print('  %-10s along %.3f sideways %.2f towards gal (%.0f, %.0f)' % ((c, g@S, np.linalg.norm(side))+gal(side)))
    C, M, T = setup(1, True); D = np.sqrt(np.diag(C)); R = C/np.outer(D, D)
    print('== correlation of errors along the direction of motion, best estimate')
    W = np.zeros((7, len(Y0)))
    for i, c in enumerate(ALL): W[i, SL[c]] = S if c in VEC else 1
    K = W@C@W.T; K = K/np.sqrt(np.outer(np.diag(K), np.diag(K))); print('   ', ALL); print(np.round(K, 2)); print('  smallest eigenvalue of C: %.4f' % np.linalg.eigvalsh(C)[0])
    print('== fits. Last three numbers: scatter 0.3, best, 1.3 x best')
    L = np.concatenate([.322*gvec(264,19), .455*gvec(286,9), .122*gvec(324,-5), .373*gvec(295,-1), [-.170, .320, .268]])
    sh = np.repeat([.067, .061, .032, .075], 3)/np.sqrt(3); Cs = np.diag(np.r_[sh, .147, .032, .035]**2)
    for tag, y, add in (('nothing subtracted', Y0, 0), ('nearby structure subtracted', Y0-L, Cs+.16*np.outer(L, L))):
        print('--', tag)
        for name, sc, tp, tv in (('founding: independent, plain projection', 0, False, True), ('true projection only', 0, True, True), ('shared sources only', 1, False, True),
                                 ('BOTH, best estimate', 1, True, True), ('both, half the overlap', .5, True, True), ('both, high overlap', 9, True, True), ('both, scatter not scaled by sideways part', 1, True, False)):
            C, M, T = setup(sc, tp, tv); run(name, y, C+add, M, T)
