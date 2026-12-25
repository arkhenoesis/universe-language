# pair, with and without loss: moment problem with words A_u C_w, reduced by the symmetries (2<->3 on both sides, A<->C).
import numpy as np, cvxpy as cp, scipy.sparse as sp, sys, time
from level import red,words,par,rev,tt
s6=6**.5; mu=2*s6-3
def basis(L,extra=0): return [(u,w) for u in words(L) for w in words(L) if par(u)==par(w) and abs(len(u)-len(w))<=extra]
def key(k):
    v,w=k; c=[]
    for a,b in ((v,w),(tt(v),tt(w)),(w,v),(tt(w),tt(v))): c+= [(a,b),(rev(a),rev(b))]
    return min(c)
def build(b):
    n=len(b); idx={}; A=np.zeros((n,n),int)
    for i,(u,w) in enumerate(b):
        for j,(u2,w2) in enumerate(b): A[i,j]=idx.setdefault(key((red(rev(u)+u2),red(rev(w)+w2))),len(idx))
    pos={x:i for i,x in enumerate(b)}
    g1=np.array([pos[(tt(u),tt(w))] for u,w in b]); g2=np.array([pos[(w,u)] for u,w in b])
    blocks=[]
    for e1 in (1,-1):
        for e2 in (1,-1):
            seen=set(); rows=[]
            for i in range(n):
                o={}
                for j,s in ((i,1),(g1[i],e1),(g2[i],e2),(g1[g2[i]],e1*e2)): o[j]=o.get(j,0)+s
                f=frozenset(o); 
                if f in seen: continue
                seen.add(f); o={j:s for j,s in o.items() if s}
                if o: q=np.sqrt(sum(s*s for s in o.values())); rows.append({j:s/q for j,s in o.items()})
            blocks.append(rows)
    ops=[]
    for rows in blocks:
        m=len(rows); I=[];J=[];V=[]
        for r in range(m):
            for c in range(m):
                for i,a in rows[r].items():
                    for j,d in rows[c].items(): I.append(c*m+r);J.append(A[i,j]);V.append(a*d)
        ops.append((m,sp.csr_matrix((V,(I,J)),shape=(m*m,len(idx)))))
    return idx,ops
def zero_rel(idx):
    R=[]
    for (v,w),i in idx.items():
        if par(v)==par(w)==(1,1,1):
            k=key((tt(rev(v)),w)); 
            if k in idx and idx[k]>=i: R.append((i,idx[k]))
    return R
def solve(b,b0,solver,**kw):
    idx,ops=build(b); r=[]
    x=idx[key(((0,),(0,)))]; y=idx[key(((1,),(1,)))]; one=idx[((),())]
    m=cp.Variable(len(idx)); con=[cp.reshape(P@m,(n,n),order='F')>>0 for n,P in ops if n]
    R=zero_rel(idx); 
    pr=cp.Problem(cp.Maximize(m[x]+2*m[y]),con+[m[one]==1]+[m[i]+m[j]==0 for i,j in R]); pr.solve(solver=solver,**kw); r.append(pr.value)
    idx0,ops0=build(b0); m0=cp.Variable(len(idx0)); con+=[cp.reshape(P@m0,(n,n),order='F')>>0 for n,P in ops0 if n]
    f=lambda k,i:(m[i]+m0[idx0[k]]) if k in idx0 else m[i]
    inv={i:k for k,i in idx.items()}
    c2=[f(inv[i],i)+f(inv[j],j)==0 for i,j in R]
    pr=cp.Problem(cp.Maximize(m[x]+2*m[y]-mu*m[one]),con+[m[one]+m0[idx0[((),())]]==1]+c2); pr.solve(solver=solver,**kw); r.append(pr.value)
    return r,[n for n,_ in ops],len(idx),len(R)
if __name__=="__main__":
    print('goals',s6,3-s6,flush=True)
    for name,b in [('2',basis(2)),('3 diag',basis(3)),('3 all',basis(3,2)),('4 diag',basis(4))]:
        s=time.time(); kw=dict(solver='CLARABEL') if len(b)<100 else dict(solver='SCS',eps=1e-6,max_iters=20000)
        print(name,len(b),solve(b,b,**kw),round(time.time()-s,1),flush=True)
