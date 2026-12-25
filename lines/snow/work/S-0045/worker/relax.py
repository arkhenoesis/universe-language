# relaxed problem: a_i, c_i arbitrary real symmetric matrices of Hilbert-Schmidt norm 1 (not observables);
# omega = wA x wC positive, norm 1; p_s, p'_s two decompositions of omega. Is max F_e+F_o still 2 sqrt6 ?
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1]))
even=[(-1,-1,-1),(-1,1,1),(1,-1,1),(1,1,-1)]; odd=[tuple(-x for x in s) for s in even]
t=[0,2,1]
def sq(w):
    e,v=np.linalg.eigh(w); return (v*np.sqrt(np.maximum(e,0)))@v.T
def sym(m): return (m+m.T)/2
def upd(Y,T,r):
    # maximise sum tr(E_s r T_s r), E_s=Y_s^T Y_s
    n=r.shape[0]; H=[r@x@r for x in T]; sh=max(-min(np.linalg.eigvalsh(h)[0] for h in H),0)+1e-3
    for _ in range(4):
        Z=np.concatenate([y@(h+sh*np.eye(n)) for y,h in zip(Y,H)]); u,_,v=np.linalg.svd(Z,full_matrices=False); Z=u@v
        Y=np.split(Z,4)
    return Y
def run(dA,dC,mixed,it=1500,asym=False):
    n=dA*dC
    def w(d):
        g=rng.normal(size=(d,d)); m=np.eye(d) if mixed else g@g.T; return m/np.linalg.norm(m)
    om=np.kron(w(dA),w(dC))
    if asym: g=rng.normal(size=(n,n)); om=g@g.T; om/=np.linalg.norm(om)
    r=sq(om); 
    a=[sym(rng.normal(size=(dA,dA))) for _ in range(3)]; c=[sym(rng.normal(size=(dC,dC))) for _ in range(3)]
    a=[x/np.linalg.norm(x) for x in a]; c=[x/np.linalg.norm(x) for x in c]
    Y=np.split(np.linalg.qr(rng.normal(size=(4*n,n)))[0],4); Z=np.split(np.linalg.qr(rng.normal(size=(4*n,n)))[0],4)
    old=0
    for k in range(it):
        P=[np.kron(a[i],c[i]) for i in range(3)]; Q=[np.kron(a[t[i]],c[i]) for i in range(3)]
        Y=upd(Y,[sum(s[i]*P[i] for i in range(3)) for s in even],r); Z=upd(Z,[sum(s[i]*Q[i] for i in range(3)) for s in odd],r)
        D=[sum(s[i]*r@y.T@y@r for s,y in zip(even,Y)).reshape(dA,dC,dA,dC) for i in range(3)]
        G=[sum(s[i]*r@y.T@y@r for s,y in zip(odd,Z)).reshape(dA,dC,dA,dC) for i in range(3)]
        for i in range(3):
            m=sym(np.einsum('abcd,bd->ac',D[i],c[i])+np.einsum('abcd,bd->ac',G[t[i]],c[t[i]])); a[i]=m/np.linalg.norm(m)
        val=0
        for i in range(3):
            m=sym(np.einsum('abcd,ac->bd',D[i],a[i])+np.einsum('abcd,ac->bd',G[i],a[t[i]])); val+=np.linalg.norm(m); c[i]=m/np.linalg.norm(m)
        if k%50==49:
            if val-old<1e-10: break
            old=val
    return val
if __name__=="__main__":
  for dA,dC in [(1,4),(4,1),(2,2),(2,3),(2,4),(3,3),(4,4)]:
      for mixed in (1,0):
          v=[run(dA,dC,mixed) for _ in range(12 if dA*dC<=9 else 4)]
          print(dA,dC,'mixed' if mixed else 'random',max(v),np.round(sorted(v)[-3:],5),flush=True)
  v=[run(2,2,0,asym=True) for _ in range(12)]; print('omega not a product, 2x2',max(v)); print(2*6**.5)
