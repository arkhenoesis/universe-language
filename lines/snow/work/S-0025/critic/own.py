"""S-0025 critic: own short check, not built on the worker's programs. Units 1e-2. Usage: python3 -I own.py
Printed dipoles only (arXiv 2509.16732 table 3, 2503.02470 table 1, 2408.16619 table 7), as on the claim's list."""
import os, sys, site
os.environ['OMP_NUM_THREADS'] = os.environ['OPENBLAS_NUM_THREADS'] = '4'
sys.path.append(site.getusersitepackages())
import numpy as np
from scipy.stats import norm, chi2
from scipy.special import erf
rng = np.random.default_rng(2025)
rad = np.radians
def unit(a, d): a, d = rad(a), rad(d); return np.array([np.cos(d)*np.cos(a), np.cos(d)*np.sin(a), np.sin(d)])
S = unit(167.94, -6.94)
NAMES = ['NVSS', 'RACSlow', 'RACSmid', 'VLASS', 'LoTSS', 'CatWISE', 'MALS']
FREE = {'NVSS':(1.54,.36,148.1,13.5,-9.5,15.8,.435), 'RACSlow':(1.80,.29,191.1,10.8,6.,14.2,.454),
        'CatWISE':(1.51,.16,141,5,-6,6,.72), 'MALS':(.67,.30,176,30,20,36,.40)}
LINE = {'LoTSS':(1.39,.44,.405), 'RACSmid':(1.15,.33,.443), 'VLASS':(.55,.32,.456)}

# ---- part 1: correlation of two dipole estimates, from overlap of masks and of source lists
# cov(d_a, d_b) = A^-1 [ sum over common cells of n_ab w w^T ] B^-1, w = (1, x, y, z). Own grid: equal-area bands.
st = 400; sd = (np.arange(st)+.5)/st*2-1; ra = (np.arange(2*st)+.5)/(2*st)*360
SD, RA = [m.ravel() for m in np.meshgrid(sd, ra, indexing='ij')]; DE = np.degrees(np.arcsin(SD)); P = unit(RA, DE)
pole = unit(192.859, 27.128); B = np.degrees(np.arcsin(pole@P)); g = np.abs(B) > 10
MASK = {'NVSS':g&(DE > -39), 'VLASS':g&(DE > -40), 'RACSlow':g&(DE > -78)&(DE < 28), 'RACSmid':g&(DE > -78)&(DE < 28)}
W4 = np.vstack([np.ones(len(DE)), P])
def rho_line(a, b, f, fixed=False):
    """correlation along S; f = common sources / geometric mean of the two densities"""
    q = lambda m: (np.vstack([np.ones(m.sum()), S@P[:, m]]) if fixed else W4[:, m])
    e = np.array([0, 1.]) if fixed else np.r_[0, S]
    ma, mb = MASK[a], MASK[b]; m = ma&mb
    A, Bb, X = q(ma)@q(ma).T, q(mb)@q(mb).T, q(m)@q(m).T
    va, vb = np.linalg.solve(A, e), np.linalg.solve(Bb, e)
    return f*(va@X@vb)/np.sqrt((va@A@va)*(vb@Bb@vb)), m.sum()/np.sqrt(ma.sum()*mb.sum())
CUT = {'NVSS':(1400,20), 'RACSlow':(887.5,20), 'RACSmid':(1367.5,20), 'VLASS':(3000,10)}
def overlap(slope, spread, x=.9, err=.05, n=1500000):
    s = 1.5*(1-rng.random(n))**(-1/x); al = rng.normal(slope, spread, n); on = {}
    for c, (nu, cut) in CUT.items(): on[c] = s*(nu/1400)**al*np.exp(rng.normal(0, err, n)) > cut
    k = list(CUT); return {(a, b): (on[a]&on[b]).sum()/np.sqrt(on[a].sum()*on[b].sum()) for i, a in enumerate(k) for b in k[i+1:]}, on['RACSlow'].sum()/on['NVSS'].sum(), on['VLASS'].sum()/on['NVSS'].sum()

# ---- part 2: the fit
def rows(names):
    """y, block roots L (row block x 3 unit normals), M"""
    y, L, M, own = [], [], [], []
    for c in names:
        if c in FREE:
            D, s, a, sa, d, sde, ex = FREE[c]; n = unit(a, d); A, Dd = rad(a), rad(d)
            ea = np.array([-np.sin(A), np.cos(A), 0]); ed = np.array([-np.sin(Dd)*np.cos(A), -np.sin(Dd)*np.sin(A), np.cos(Dd)])
            C = s*s*np.outer(n, n)+(D*rad(sa)*np.cos(Dd))**2*np.outer(ea, ea)+(D*rad(sde))**2*np.outer(ed, ed)
            w, U = np.linalg.eigh(C); y += list(D*n-ex*S); L.append((U*np.sqrt(w))@U.T); M.append(np.eye(3)); own += [c]*3
        else: D, s, ex = LINE[c]; y.append(D-ex); L.append(s*S[None]); M.append(S[None]); own.append(c)
    return np.array(y), L, np.vstack(M), own
RADIO = ['NVSS', 'RACSlow', 'RACSmid', 'VLASS']
def corr(names, r):
    """7 x 7 correlation: r is one number for the four radio surveys, or a dict of pairs"""
    R = np.eye(len(names))
    for i, a in enumerate(names):
        for j, b in enumerate(names):
            if i != j and a in RADIO and b in RADIO: R[i, j] = r if np.isscalar(r) else r[tuple(sorted((a, b)))]
    return R
def make(names, r, scatter='own'):
    y, L, M, own = rows(names); R = corr(names, r); sl = np.cumsum([0]+[len(l) for l in L]); n = len(y); C = np.zeros((n, n)); T = np.zeros((n, n))
    for i in range(len(names)):
        for j in range(len(names)):
            a, b = slice(sl[i], sl[i+1]), slice(sl[j], sl[j+1]); C[a, b] = R[i, j]*L[i]@L[j].T
            t = 1. if i == j else 0.
            if scatter == 'radio half shared' and i != j and names[i] in RADIO and names[j] in RADIO: t = .5
            if scatter == 'only radio' and names[i] not in RADIO+['LoTSS']: t = 0.
            T[a, b] = t*M[sl[i]:sl[i+1]]@M[sl[j]:sl[j+1]].T
    return y, C, M, T
GR = np.arange(0, 2.41, .03)
def machine(C, M, T):
    K = np.array([np.linalg.inv(C+t*t*T) for t in GR]); ld = np.array([np.linalg.slogdet(C+t*t*T)[1] for t in GR])
    F = np.linalg.inv(M.T@K@M); G = F@M.T@K; Q = K-K@M@G; return K, ld, F, G, Q
def lr(Y, m):
    K, ld, F, G, Q = m
    q0 = np.array([np.sum((Y@k)*Y, 1) for k in K]).T+ld; q1 = np.array([np.sum((Y@k)*Y, 1) for k in Q]).T+ld
    return q0.min(1)-q1.min(1), q0.argmin(1), q1.argmin(1), q0, q1
def go(tag, names, r, scatter='own', B=6000, quiet=False):
    y, C, M, T = make(names, r, scatter); m = machine(C, M, T); z, i0, i1, q0, q1 = lr(y[None], m); i0, i1 = i0[0], i1[0]
    R = m[3][i1]@y; h = R/np.linalg.norm(R); s = np.sqrt(h@m[2][i1]@h); ps = []
    for t in (.3, GR[i0], 1.3*GR[i0]):
        w, U = np.linalg.eigh(C+t*t*T); Y = rng.normal(size=(B, len(y)))@(U*np.sqrt(np.clip(w, 0, None))).T
        ps.append((np.sum(lr(Y, m)[0] >= z[0])+1)/(B+1))
    c2 = q1[0, 0]-m[1][0]; dof = len(y)-3
    print('%-44s |R| %.2f +- %.2f tau %.2f (none shared %.2f) chi2 %5.1f/%d min -2lnL %.1f chance %s = %.1f to %.1f errors' % (tag, np.linalg.norm(R), s, GR[i1], GR[i0], c2, dof, q1[0, i1], ' '.join('%.3f' % p for p in ps), norm.isf(max(ps)/2), norm.isf(min(ps)/2)))
    return m, i1, h, names, M
def weights(res):
    m, i1, h, names, M = res; sizes = [3 if c in FREE else 1 for c in names]; e = np.cumsum([0]+sizes)
    for t, lab in ((0, 'no scatter'), (i1, 'fitted scatter')):
        w = [(h@m[3][t][:, e[i]:e[i+1]]@M[e[i]:e[i+1]]@h) for i in range(len(names))]
        print('    weights,', lab, ' '.join('%s %+.2f' % (n, x) for n, x in zip(names, w)))

if __name__ == '__main__':
    print('== 1. common part f of the source lists at the real cuts (model), by assumed spectral slope and spread')
    for sl_, sp in ((-.75, .20), (-.85, .20), (-.95, .24), (-.75, .35)):
        o, r1, r2 = overlap(sl_, sp); print('  slope %.2f spread %.2f | RACS-low/NVSS counts %.2f (printed 1.43) VLASS/NVSS %.2f (printed 1.05) |' % (sl_, sp, r1, r2), ' '.join('%s-%s %.2f' % (a, b, v) for (a, b), v in o.items()))
        if (sl_, sp) == (-.85, .20): F0 = o
    print('== correlation along the motion: free fit, fixed direction, share of common sky'); RH = {}
    for (a, b), f in F0.items():
        r, sky = rho_line(a, b, f); rf = rho_line(a, b, f, True)[0]; RH[tuple(sorted((a, b)))] = r; print('  %-8s %-8s f %.2f free %.2f fixed %.2f common sky %.2f (naive f x sky %.2f)' % (a, b, f, r, rf, sky, f*sky))
    print('== 2. main number'); weights(go('independent', NAMES, 0.)); weights(go('own correlation matrix', NAMES, RH))
    print('== one correlation for the four radio surveys')
    for r in (.1, .2, .3, .4, .5, .6, .7, .8): res = go('correlation %.1f' % r, NAMES, r)
    weights(res)
    print('== scatter models')
    for r, l in ((0., 'independent'), (RH, 'own matrix')):
        for sc in ('radio half shared', 'only radio'): go(l+', scatter: '+sc, NAMES, r, sc)
    print('== leave one out')
    for c in NAMES:
        k = [n for n in NAMES if n != c]; go('without '+c+', independent', k, 0.); go('without '+c+', own matrix', k, RH)
    print('== one bright radio survey only')
    for c in RADIO: go('only '+c+' with LoTSS CatWISE MALS', [c, 'LoTSS', 'CatWISE', 'MALS'], 0.)
