"""Own solver for thin sheets: P2 finite elements, piecewise constant sigma, point contacts on the rim."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
from scipy.optimize import brentq

# ---------- coarse meshes ----------
def orient(P, T):
    a, b, c = P[T[:,0]], P[T[:,1]], P[T[:,2]]
    s = (b-a)[:,0]*(c-a)[:,1]-(b-a)[:,1]*(c-a)[:,0]
    T = T.copy(); f = s < 0; T[f] = T[f][:, [0,2,1]]
    return T
def rect(nx, ny, w=1., h=1., keep=lambda x, y: True, alt=True):
    P = np.array([(w*i/nx, h*j/ny) for j in range(ny+1) for i in range(nx+1)])
    T = []
    for j in range(ny):
        for i in range(nx):
            if not keep((i+.5)/nx, (j+.5)/ny): continue
            a = j*(nx+1)+i; b, c, d = a+1, a+nx+2, a+nx+1
            T += [(a,b,c),(a,c,d)] if (not alt or (i+j)%2 == 0) else [(a,b,d),(b,c,d)]
    T = np.array(T); u = np.unique(T); m = -np.ones(len(P), int); m[u] = np.arange(len(u))
    return P[u], orient(P[u], m[T])
def disc(nr, k0=6):
    P = [(0., 0.)]
    for r in range(1, nr+1):
        t = 2*np.pi*np.arange(k0*r)/(k0*r); P += list(zip(r/nr*np.cos(t), r/nr*np.sin(t)))
    T = [];  off = lambda r: 0 if r == 0 else 1+k0*r*(r-1)//2
    for r in range(1, nr+1):
        for s in range(k0):
            for i in range(r):
                o = lambda q: off(r)+(s*r+q)%(k0*r)
                n = lambda q: 0 if r == 1 else off(r-1)+(s*(r-1)+q)%(k0*(r-1))
                T.append((o(i), o(i+1), n(i)))
                if i < r-1: T.append((n(i), o(i+1), n(i+1)))
    P = np.array(P); return P, orient(P, np.array(T))
def triangle(n, V=((0,0),(1,0),(.5,3**.5/2))):
    V = np.array(V, float); ix = {}; P = []
    for j in range(n+1):
        for i in range(n+1-j):
            ix[i,j] = len(P); P.append(V[0]+(V[1]-V[0])*i/n+(V[2]-V[0])*j/n)
    T = []
    for j in range(n):
        for i in range(n-j):
            T.append((ix[i,j], ix[i+1,j], ix[i,j+1]))
            if i+j < n-1: T.append((ix[i+1,j], ix[i+1,j+1], ix[i,j+1]))
    P = np.array(P); return P, orient(P, np.array(T))
def node(P, x, y): 
    d = np.hypot(P[:,0]-x, P[:,1]-y); i = int(d.argmin()); assert d[i] < 1e-9, (x, y, d[i]); return i
def rim_nodes(P, T):
    """rim corners in counterclockwise order"""
    E = {}
    for t in T:
        for a, b in ((t[0],t[1]),(t[1],t[2]),(t[2],t[0])): E[(a,b)] = 1
    nx = {a: b for a, b in E if (b,a) not in E}
    s = min(nx); out = [s]
    while nx[out[-1]] != s: out.append(nx[out[-1]])
    assert len(out) == len(nx), 'the sheet has a hole'
    return np.array(out)

# ---------- refinement ----------
def edges(T):
    E = np.sort(np.stack([T[:,[1,2]], T[:,[2,0]], T[:,[0,1]]], 1).reshape(-1,2), 1)
    N = T.max()+1; key = E[:,0]*N+E[:,1]
    u, inv = np.unique(key, return_inverse=True)
    return np.stack([u//N, u%N], 1), inv.reshape(-1,3)       # edge k lies opposite corner k
def bisect(P, T, par, mark):
    E, te = edges(T)
    L = np.hypot(*(P[E[:,0]]-P[E[:,1]]).T); L = L*(1+1e-9*np.arange(len(E))/len(E))
    k = L[te].argmax(1); T = np.take_along_axis(T, (k[:,None]+np.arange(3))%3, 1)
    te = np.take_along_axis(te, (k[:,None]+np.arange(3))%3, 1)  # longest edge is now opposite corner 0
    m = np.zeros(len(E), bool); m[te[mark,0]] = True
    while True:
        need = m[te].any(1) & ~m[te[:,0]]
        if not need.any(): break
        m[te[need,0]] = True
    new = -np.ones(len(E), int); new[m] = len(P)+np.arange(m.sum())
    P2 = np.vstack([P, .5*(P[E[m,0]]+P[E[m,1]])])
    M = new[te]; s = M[:,0] >= 0; out = [T[~s]]; op = [par[~s]]
    a, b, c = T.T
    for side, (p, q, r) in ((2,(a,b,None)),(1,(c,a,None))):
        # child holding the edge 'side': corners (mid0, p, q)
        x = s & (M[:,side] < 0); out.append(np.stack([M[x,0], p[x], q[x]],1)); op.append(par[x])
        y = s & (M[:,side] >= 0); e = M[y,side]
        out += [np.stack([M[y,0], p[y], e],1), np.stack([M[y,0], e, q[y]],1)]; op += [par[y], par[y]]
    return P2, np.vstack(out), np.concatenate(op)
def red(P, T, par):
    E, te = edges(T); m = te+len(P); P2 = np.vstack([P, .5*(P[E[:,0]]+P[E[:,1]])])
    a, b, c = T.T; x, y, z = m.T
    return P2, np.vstack([np.stack(q,1) for q in ((a,z,y),(z,b,x),(y,x,c),(x,y,z))]), np.tile(par, 4)
def grade(P, T, special, hmax, slope=.5, hmin=1e-3):
    par = np.arange(len(T)); S = P[np.asarray(special)]
    for _ in range(80):
        X = P[T]; L = np.max([np.hypot(*(X[:,i]-X[:,j]).T) for i, j in ((0,1),(1,2),(2,0))], 0)
        d = np.min([np.hypot(*(X-s).transpose(2,0,1)).min(1) for s in S], 0)
        mk = L > np.minimum(hmax, np.maximum(hmin, slope*d))
        if not mk.any(): break
        P, T, par = bisect(P, T, par, mk)
    return P, T, par

# ---------- P2 elements ----------
_q = np.array([[.5,.5,0],[0,.5,.5],[.5,0,.5]]); _D = np.zeros((3,6,3))
for q, l in enumerate(_q):
    for i in range(3):
        _D[q,i,i] = 4*l[i]-1
        j, k = (i+1)%3, (i+2)%3; _D[q,3+i,j] = 4*l[k]; _D[q,3+i,k] = 4*l[j]
_C = np.einsum('qia,qjb->ijab', _D, _D)/3
def dissect(P, T, dof, n):
    """elimination order by nested geometric cuts"""
    X = P[T].mean(1); D = max(1, int(np.log2(len(T)/4))); code = np.zeros(len(T), int)
    for d in range(D):
        o = np.argsort(code, kind='stable'); g = code[o]; st = np.r_[0, np.flatnonzero(np.diff(g))+1]
        w = [np.maximum.reduceat(X[o,k], st)-np.minimum.reduceat(X[o,k], st) for k in (0,1)]
        ln = np.diff(np.r_[st, len(g)]); ax = np.repeat(w[1] > w[0], ln)
        c = np.where(ax, X[o,1], X[o,0]); q = np.lexsort((c, g)); pos = np.arange(len(g))-np.repeat(st, ln)
        up = np.zeros(len(g), int); up[q] = pos >= np.repeat((ln+1)//2, ln); code[o] = 2*g+up
    lo = np.full(n, 1 << 60); hi = np.full(n, -1); c6 = np.repeat(code, 6)
    np.minimum.at(lo, dof.ravel(), c6); np.maximum.at(hi, dof.ravel(), c6)
    x = lo ^ hi; k = np.zeros(n, int)
    while (x > 0).any(): k[x > 0] += 1; x >>= 1
    return np.lexsort((k, ((lo >> k) << k) | ((1 << k)-1)))
class Mesh:
    def __init__(s, P, T, par, contacts):
        s.P, s.T, s.par, s.c = P, T, par, list(contacts)
        E, te = edges(T); s.te = te; s.dof = np.hstack([T, te+len(P)]); s.n = len(P)+len(E)
        X = P[T]; e = X[:,[2,0,1]]-X[:,[1,2,0]]
        A = .5*(e[:,0,0]*e[:,1,1]-e[:,0,1]*e[:,1,0]); assert (A > 0).all()
        s.A = A; s.grad = np.stack([-e[:,:,1], e[:,:,0]], 2)/(2*A)[:,None,None]
        s.Ke = np.einsum('ijab,tab->tij', _C, np.einsum('tax,tbx,t->tab', s.grad, s.grad, A))
        s.I = np.repeat(s.dof, 6, 1).ravel(); s.J = np.tile(s.dof, (1,6)).ravel()
        o = dissect(P, T, s.dof, s.n); s.keep = o[o != s.c[3]]
    def K(s, sig):
        return sp.csc_matrix(((s.Ke*sig[s.par][:,None,None]).ravel(), (s.I, s.J)), shape=(s.n, s.n))
    def lu(s, sig):
        keep = s.keep; K = s.K(sig)[keep][:,keep]
        F = sla.splu(K, permc_spec='NATURAL', diag_pivot_thresh=0., options=dict(SymmetricMode=True))
        def solve(b):
            u = np.zeros(b.shape); u[keep] = F.solve(b[keep])
            for _ in range(3): u[keep] += F.solve((b-s.apply(sig, u))[keep])   # removes round-off of the matrix
            return u
        return solve
    def apply(s, sig, u):
        """K u from local differences of u, so that a constant voltage gives exactly no current"""
        d = u[s.dof]; y = np.einsum('tij,tjk->tik', s.Ke*sig[s.par][:,None,None], d-d[:,:1])
        return np.stack([np.bincount(s.dof.ravel(), y[:,:,k].ravel(), s.n) for k in range(u.shape[1])], 1)
    def fields(s, sig):
        """columns: currents 1->2, 2->3, 4->3, 1->4"""
        b = np.zeros((s.n,4)); c = s.c
        for k, (i, j) in enumerate(((0,1),(1,2),(3,2),(0,3))): b[c[i],k] = 1; b[c[j],k] = -1
        solve = s.lu(sig); return solve(b), solve
    def R(s, U):
        c = s.c; return U[c[3],0]-U[c[2],0], U[c[0],1]-U[c[3],1]
    def cellsum(s, a, b, ncell):
        """integral of grad a . grad b over each coarse cell"""
        return np.bincount(s.par, np.einsum('ti,tij,tj->t', a[s.dof], s.Ke, b[s.dof]), ncell)

def vfrom(Ra, Rb):
    f = lambda t: np.logaddexp(-np.pi*np.exp(t)*Ra, -np.pi*np.exp(t)*Rb)
    lo, hi = -40., 40.; t = brentq(f, lo, hi, xtol=1e-15, rtol=1e-15, maxiter=500); v = np.exp(t)
    for _ in range(3):
        a, b = np.exp(-np.pi*v*Ra), np.exp(-np.pi*v*Rb)
        g = -np.expm1(-np.pi*v*Ra)-b if Ra < Rb else -np.expm1(-np.pi*v*Rb)-a   # accurate 1-a-b
        v -= g/(np.pi*(Ra*a+Rb*b))          # g grows with v
    return v
class Sheet:
    def __init__(s, P, T, contacts, hmax=.1, slope=.5, hmin=1e-3, extra=()):
        s.P0, s.T0 = P, T; s.nc = len(T); s.cen = P[T].mean(1); s.c = list(contacts)
        rim = list(rim_nodes(P, T)); pos = [rim.index(i) for i in contacts]
        assert sum((pos[(k+1)%4]-pos[k])%len(rim) for k in range(4)) in (len(rim), 3*len(rim)), 'contact order'
        g = grade(P, T, list(contacts)+list(extra), hmax, slope, hmin)
        s.meshes = [Mesh(*g, contacts)]; s.X = P[T]
        X = s.X; s.area = .5*abs((X[:,1,0]-X[:,0,0])*(X[:,2,1]-X[:,0,1])-(X[:,1,1]-X[:,0,1])*(X[:,2,0]-X[:,0,0]))
    def mesh(s, l):
        while len(s.meshes) <= l:
            m = s.meshes[-1]; s.meshes.append(Mesh(*red(m.P, m.T, m.par), m.c))
        return s.meshes[l]
    def RR(s, sig, l=0):
        m = s.mesh(l); return m.R(m.fields(sig)[0])
    def v(s, sig, l=0): return vfrom(*s.RR(sig, l))
    def vgrad(s, sig, l=0):
        m = s.mesh(l); U, _ = m.fields(sig); Ra, Rb = m.R(U); v = vfrom(Ra, Rb)
        a, b = np.exp(-np.pi*v*Ra), np.exp(-np.pi*v*Rb)
        dRa = -m.cellsum(U[:,0], U[:,2], s.nc); dRb = -m.cellsum(U[:,1], U[:,3], s.nc)
        return v, -v*(a*dRa+b*dRb)/(a*Ra+b*Rb), (Ra, Rb, dRa, dRb)
    def series(s, f, l=0):
        """sigma = 1 + e f: returns v0, A, B of v = v0 + A e + B e^2, by exact differentiation"""
        m = s.mesh(l); one = np.ones(s.nc); U, solve = m.fields(one); Ra, Rb = m.R(U)
        v = vfrom(Ra, Rb); K1 = m.K(f); W = K1@U; Y = solve(-W)       # first change of the fields
        d1 = np.array([-U[:,0]@W[:,2], -U[:,1]@W[:,3]]); d2 = np.array([-Y[:,0]@W[:,2], -Y[:,1]@W[:,3]])
        R = np.array([Ra, Rb]); w = np.exp(-np.pi*v*R)
        A = -v*(w@d1)/(w@R); x1 = v*d1+A*R                            # x = v R = x0 + e x1 + e^2 x2
        # 0 = sum w (-pi x2 + pi^2 x1^2/2),  x2 = v d2 + A d1 + B R
        B = (w@(np.pi*x1**2/2)-w@(v*d2+A*d1))/(w@R)
        return v, A, B
    def cal(s, sig, l):
        """v divided by the solver's own v of the even sheet on the same mesh (exact value 1)"""
        if not hasattr(s, 'one'): s.one = {}
        if l not in s.one: s.one[l] = s.v(np.ones(s.nc), l)
        return s.v(sig, l)/s.one[l]
    def check(s, sig, l=1):
        """calibrated v, extrapolated with order 4 from levels l-1, l; error = size of the last correction + round-off 1e-11"""
        a, b = s.cal(sig, l-1), s.cal(sig, l); x = b+(b-a)/15; m, M = sig.min(), sig.max(); w = M-m
        return dict(v=x, err=abs(x-b)/w+1e-11*M/w, raw=abs(b-a)/w, lo=(x-m)/w, hi=(M-x)/w, m=m, M=M)
