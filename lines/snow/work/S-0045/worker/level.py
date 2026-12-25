# smallest lam with  lam + Y - sum A_i C_i = SOS, Y zero-mean for the pair (even, odd): words in A and in C separately
import numpy as np, cvxpy as cp, itertools, sys, time
t={0:0,1:2,2:1}
def red(w):
    o=[]
    for x in w:
        if o and o[-1]==x: o.pop()
        else: o.append(x)
    return tuple(o)
def words(L):
    r=[()]; f=[()]
    for _ in range(L):
        f=[w+(x,) for w in f for x in range(3) if not w or w[-1]!=x]; r+=f
    return r
par=lambda w: tuple(sum(1 for x in w if x==i)%2 for i in range(3))
rev=lambda w:w[::-1]; tt=lambda w:tuple(t[x] for x in w)
def solve(basis,allowY=lambda v,w:True,solver='CLARABEL',even=True,verbose=False):
    n=len(basis); ent={}
    for i,(u,w) in enumerate(basis):
        for j,(u2,w2) in enumerate(basis):
            k=(red(rev(u)+u2),red(rev(w)+w2)); k=min(k,(rev(k[0]),rev(k[1]))); ent.setdefault(k,[]).append((i,j))
    M=cp.Variable((n,n),symmetric=True)   # moment matrix (dual side)
    cons=[M>>0]; keys={k:v[0] for k,v in ent.items()}
    # class variables
    names=list(ent); idx={k:i for i,k in enumerate(names)}; m=cp.Variable(len(names))
    A=np.zeros((n,n),int)
    for k,l in ent.items():
        for (i,j) in l: A[i,j]=idx[k]
    import scipy.sparse as sp
    P=sp.csr_matrix((np.ones(n*n),(np.arange(n*n),A.flatten(order='F'))),shape=(n*n,len(names)))
    cons=[cp.reshape(P@m,(n,n),order='F')>>0, m[idx[((),())]]==1]
    ny=0
    for (v,w),i in idx.items():
        pv=par(v)
        if pv!=par(w): continue
        if pv==(1,1,1) : sg=1
        elif pv==(0,0,0) and even: sg=-1
        else: continue
        k2=(tt(rev(v)),w); k2=min(k2,(rev(k2[0]),rev(k2[1])))
        # Y contains  (v,w)+sg*(tau v,w): its mean must vanish
        if k2 in idx and allowY(v,w):
            j=idx[k2]
            if sg==1: cons.append(m[i]+m[j]==0); ny+=1
            elif i<j: cons.append(m[i]-m[j]==0); ny+=1
    ob=sum(m[idx[((i,),(i,))]] for i in range(3))
    pr=cp.Problem(cp.Maximize(ob),cons); pr.solve(solver=solver,verbose=verbose)
    return pr.value,n,ny,{k:m.value[i] for k,i in idx.items()}
def B(LA,LC,f=lambda u,w:True): return [(u,w) for u in words(LA) for w in words(LC) if par(u)==par(w) and f(u,w)]
if __name__=="__main__":
    print('goal',6**.5)
    for name,b in [('2x2',B(2,2)),('3x3',B(3,3)),('3x3 sum<=5',B(3,3,lambda u,w:len(u)+len(w)<=5)),('3x3 diag',B(3,3,lambda u,w:len(u)==len(w)))]:
        s=time.time(); v=solve(b); print(name,v[0],v[1:3],round(time.time()-s,1),flush=True)
    # C constant: words in A only
    for L in (1,2,3,4,5):
        def solveC(L):
            W=words(L); n=len(W); idx={}; A=np.zeros((n,n),int)
            for i,u in enumerate(W):
                for j,v in enumerate(W):
                    k=red(rev(u)+v); k=min(k,rev(k)); k=min(k,min(tt(k),rev(tt(k)))); A[i,j]=idx.setdefault(k,len(idx))
            m=cp.Variable(len(idx)); cons=[m[idx[()]]==1]
            import scipy.sparse as sp
            P=sp.csr_matrix((np.ones(n*n),(np.arange(n*n),A.flatten(order='F'))),shape=(n*n,len(idx)))
            cons+=[cp.reshape(P@m,(n,n),order='F')>>0]+[m[i]==0 for k,i in idx.items() if par(k)==(1,1,1)]
            pr=cp.Problem(cp.Maximize(m[idx[(0,)]]+2*m[idx[(1,)]]),cons); pr.solve(solver='CLARABEL'); return pr.value,n
        print('C const, level',L,solveC(L),flush=True)
