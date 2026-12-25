# S-0008, odds, after the lock (plan_locked.md). Kinds are functions on a curve; free grouping is then automatic.
# F1: a line, t0 at infinity, K = 1 + sum_i r[K,i]/(t - p[i]), simple places p. Weights of X*Y = coefficients in 1, K, K^2,
#     found from the polar parts (exact linear algebra, 7 x 7 for three kinds).
# F2: hyperbola (Laurent in t, places 0 and infinity) and a line (polynomial in s), crossing at t = 1 <-> s = 0.
import numpy as np
def f1_weights(p,R):
    "p: places (n,), R: residues (K,n). Returns weights[pair] (list of 2K+1 numbers: 1, K1, K1^2, K2, ...), cond, imag part"
    p=np.asarray(p,complex);R=np.asarray(R,complex);K,n=R.shape
    h=np.array([[1+sum(R[k,j]/(p[i]-p[j]) for j in range(n) if j!=i) for i in range(n)] for k in range(K)])
    cols=[np.r_[1,np.zeros(2*n)]]
    for k in range(K):
        cols.append(np.r_[1,np.ravel([[0,R[k,i]] for i in range(n)])]);cols.append(np.r_[1,np.ravel([[R[k,i]**2,2*R[k,i]*h[k,i]] for i in range(n)])])
    M=np.array(cols).T;W={};im=0
    for a in range(K):
        for b in range(a+1,K):
            y=np.r_[1,np.ravel([[R[a,i]*R[b,i],R[a,i]*h[b,i]+R[b,i]*h[a,i]] for i in range(n)])]
            w=np.linalg.solve(M,y);im=max(im,abs(w.imag).max());W[a,b]=w.real
    return W,np.linalg.cond(M),im
def f2_weights(k,l):
    "k: (3,3) Laurent coefficients k_-1,k_0,k_1 per kind on the hyperbola; l: (3,) slopes on the line"
    def vec(c,d):return np.r_[c,d]            # c: Laurent t^-2..t^2 (5), d: s^0..s^2 (3)
    def one(K):
        c=np.r_[0,k[K],0];d=np.r_[k[K].sum(),l[K],0];return c,d
    def mul(x,y):return np.convolve(x[0],y[0])[2:7],np.convolve(x[1],y[1])[:3]
    E=(np.r_[0,0,1,0,0],np.r_[1,0,0]);cols=[vec(*E)]
    for K in range(3):cols.append(vec(*one(K)));cols.append(vec(*mul(one(K),one(K))))
    M=np.array(cols).T;W={};res=0
    for a in range(3):
        for b in range(a+1,3):
            y=vec(*mul(one(a),one(b)));w=np.linalg.lstsq(M,y,rcond=None)[0];res=max(res,abs(M@w-y).max());W[a,b]=w
    s=np.linalg.svd(M,compute_uv=False);return W,s[0]/s[-1],res
def score(W,need=2):
    "least of all weights, and the need-th largest weight of 0"
    lo=min(w.min() for w in W.values());g=sorted((w[0] for w in W.values()),reverse=True);return lo,g[need-1]
def candidate(W,cond,need=2):
    lo,g=score(W,need);return lo>=-1e-9 and g>=1e-3 and cond<=1e8
