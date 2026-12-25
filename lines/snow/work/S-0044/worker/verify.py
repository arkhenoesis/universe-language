"""Independent exact check of the certificate. Uses only python integers/fractions; no floating point enters a decision
(floats only propose an approximate Cholesky factor, which is then checked exactly).

Claims checked, in the algebra of words in letters 0,1,2 with 00=11=22=1 (star = reversed word), Avg = mean over the 6 relabellings:
 (acc)  Avg sum_uv Y_uv p_u* p_v = sqrt6 + X - (0+1+2),   Y positive definite
 (fail) Avg sum_uv Y_uv p_u* p_v = 3 - sqrt6 + X,         Y positive definite
 (X)    X = sum over listed words w and all relabellings p of x_w p(w); every w has odd length, each letter an odd number of times,
        and w reversed = t(w) for a transposition t of the letters.
p_u = u - sum_j C_uj j (j pivot words). Y = Y0/unit + delta(class of u^-1 v)."""
import json,sys,itertools,math
from fractions import Fraction as Fr
import numpy as np
PER=list(itertools.permutations('012')); 
def sign(p): return -1 if sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))%2 else 1
def reduce_(w):
    o=''
    for c in w: o=o[:-1] if o and o[-1]==c else o+c
    return o
def relabel(p,w): return w.translate(str.maketrans('012',''.join(p)))
memo={}
def cls(w):
    if w not in memo: memo[w]=min((len(x),x) for p in PER for x in (relabel(p,w),relabel(p,w)[::-1]))[1]
    return memo[w]
def mul(a,b): return (a[0]*b[0]+6*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def rd(t): return (Fr(t[0]),Fr(t[1]))
# rational bounds for sqrt6
K=10**60; lo=Fr(math.isqrt(6*K*K),K); hi=lo+Fr(1,K); assert lo*lo<6<hi*hi
def bounds(t): r,s=t; a,b=s*lo,s*hi; return (r+min(a,b),r+max(a,b))
def posdef(Y):
    """Y=(symmetric matrix of pairs): exact proof that Y > 0."""
    n=len(Y); D=2**50
    I=[[bounds(y) for y in row] for row in Y]
    F=np.array([[float(a) for a,b in row] for row in I]); m=np.linalg.eigvalsh(F)[0]
    L=np.linalg.cholesky(F-m/2*np.eye(n)); Li=[[int(round(x*D)) for x in row] for row in L]
    worst=None
    for i in range(n):
        off=Fr(0)
        for j in range(n):
            p=Fr(sum(Li[i][k]*Li[j][k] for k in range(min(i,j)+1)),D*D); a,b=I[i][j][0]-p,I[i][j][1]-p
            if i==j: d=a
            else: off+=max(abs(a),abs(b))
        if worst is None or d-off<worst: worst=d-off
    return worst>0,float(m),float(worst)
def expand(c):
    """sums over classes of words, of sum_uv Y_uv p_u* p_v ; also returns the matrices Y"""
    tot={};Ys=[]; U=c['unit']; dl={k:rd(v) for k,v in c['delta'].items()}; Z=(Fr(0),Fr(0))
    def add(w,x):
        k=cls(w);t=tot.get(k,Z);tot[k]=(t[0]+x[0],t[1]+x[1])
    for B in c['blocks']:
        R,J=B['words'],B['pivots'];n=len(R);C=[[rd(x) for x in r] for r in B['C']]
        Y=[[None]*n for _ in range(n)]
        for a in range(n):
            for b in range(n):
                y0=Fr(B['Y0'][max(a,b)][min(a,b)],U); d=dl.get(cls(reduce_(R[a][::-1]+R[b])),Z); Y[a][b]=(y0+d[0],d[1])
        for a in range(n):
            for b in range(n): assert Y[a][b]==Y[b][a]; add(reduce_(R[a][::-1]+R[b]),Y[a][b])
        T=[]
        for j in range(len(J)):
            row=[]
            for b in range(n):
                s=[Fr(0),Fr(0)]
                for a in range(n):
                    if C[a][j]!=Z: x=mul(C[a][j],Y[a][b]); s[0]+=x[0];s[1]+=x[1]
                row.append(tuple(s))
                add(reduce_(J[j][::-1]+R[b]),(-s[0],-s[1])); add(reduce_(R[b][::-1]+J[j]),(-s[0],-s[1]))
            T.append(row)
        for j in range(len(J)):
            for l in range(len(J)):
                s=[Fr(0),Fr(0)]
                for b in range(n): x=mul(T[j][b],C[b][l]); s[0]+=x[0];s[1]+=x[1]
                add(reduce_(J[j][::-1]+J[l]),tuple(s))
        Ys.append(Y)
    return {k:v for k,v in tot.items() if v!=Z},Ys
if __name__=='__main__':
    ok=True; ca=json.load(open('cert_acc.json')); cf=json.load(open('cert_fail.json'))
    X={k:rd(v) for k,v in ca['X'].items()}; r=X=={k:rd(v) for k,v in cf['X'].items()}; print('same X in both parts:',r); ok&=r
    for w in X:
        t=reduce_(w)==w and len(w)%2==1 and all(w.count(c)%2 for c in '012') and any(sign(p)==-1 and relabel(p,w)==w[::-1] for p in PER) and cls(w)==w and len({relabel(p,w) for p in PER})==6
        ok&=t; print('  X word',w,'coefficient %.8f'%(float(X[w][0])+float(X[w][1])*6**.5),'allowed:',t)
    for c,nm in ((ca,'acc'),(cf,'fail')):
        want={k:(6*v[0],6*v[1]) for k,v in X.items() if v!=(0,0)}
        if nm=='acc': want['']=(Fr(0),Fr(1)); want['0']=(Fr(-3),Fr(0))
        else: want['']=(Fr(3),Fr(-1))
        got,Ys=expand(c); r=got==want; ok&=r; print(nm,'identity exact:',r,'(%d word classes)'%len(set(got)|set(want)),flush=True)
        for Y in Ys: r=posdef(Y); ok&=r[0]; print(nm,'Y size',len(Y),'positive definite, exact:',r[0],'(least eigenvalue about %.2e, proved margin %.2e)'%r[1:],flush=True)
    print('ALL CHECKED' if ok else 'FAILED')
