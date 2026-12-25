"""See-saw search for models of the 3 x 6 x 3 test of arXiv:2405.03013 with a failed outcome at B.
J = F - k * P_acc.  F: paper's score, Bell outcomes only.  P_acc: mean over the six settings of B.
States |psi_AP> = a[a,p], |psi_QC> = c[q,c]; both pure. Real or complex numbers by a switch.
Usage: python3 seesaw.py MODE   (see bottom)"""
import sys, time, numpy as np
from multiprocessing import Pool
PERMS=[(0,1,2),(1,2,0),(2,0,1),(2,1,0),(1,0,2),(0,2,1)]; SGN=[1,1,1,-1,-1,-1]
# s[eta,b,z] = sgn(eta) (-1)^(delta_{zb}+delta_{0b}), z=1..3
S=np.array([[[SGN[e]*(-1)**((z+1==b)+(b==0)) for z in range(3)] for b in range(4)] for e in range(6)],float)
# TT[eta,b,x,z] = s if eta(z)=x else 0
TT=np.zeros((6,4,3,3))
for e in range(6):
    for b in range(4):
        for z in range(3): TT[e,b,PERMS[e][z],z]=S[e,b,z]
H=lambda M:np.conj(np.swapaxes(M,-1,-2))
def rnd(rng,shape,cx): 
    r=rng.normal(size=shape); return r+1j*rng.normal(size=shape) if cx else r
def sgnm(W):
    w,v=np.linalg.eigh((W+H(W))/2); return (v*np.where(w>=0,1.,-1.)[...,None,:])@H(v)
def unit(v): return v/np.sqrt((abs(v)**2).sum((-1,-2),keepdims=True))
def reduced(a,c,A,C):
    R=np.einsum('nap,nxab,nbq->nxpq',a.conj(),A,a,optimize=True)
    Z=np.einsum('npa,nzab,nqb->nzpq',c.conj(),C,c,optimize=True)
    rP=np.einsum('nap,naq->npq',a.conj(),a); rQ=np.einsum('npa,nqa->npq',c.conj(),c)
    return R,Z,rP,rQ
def kmats(R,Z,rP,rQ,k):
    N,dp,dq=len(R),rP.shape[-1],rQ.shape[-1]
    RZ=np.einsum('nxpq,nzrs->nxzprqs',R,Z).reshape(N,3,3,dp*dq,dp*dq)
    K=np.einsum('ebxz,nxzij->nebij',TT,RZ)
    r=np.einsum('npq,nrs->nprqs',rP,rQ).reshape(N,1,1,dp*dq,dp*dq)
    return np.swapaxes(K,-1,-2),np.swapaxes(r,-1,-2)
def povm(X,D,steps):
    """max sum tr(X^+ X D), sum X^+ X = 1, by polar steps (value never falls)"""
    c=-np.linalg.eigvalsh(D)[...,0].min(-1)[...,None,None,None]; c=np.maximum(c,0)+1e-6
    for _ in range(steps):
        Y=X@D+c*X; w,v=np.linalg.eigh((H(Y)@Y).sum(-3))
        X=Y@((v*(1/np.sqrt(np.maximum(w,1e-300)))[...,None,:])@H(v))[...,None,:,:]
    return X
def run(dp,dq,cx,N,seed,k,sweeps=400,fail=True,start=None,k0=None,psteps=3):
    rng=np.random.default_rng(seed); n=dp*dq; no=5 if fail else 4
    if start is None:
        a=unit(rnd(rng,(N,dp,dp),cx)); c=unit(rnd(rng,(N,dq,dq),cx))
        mix=rng.random((N,1,1)); a=unit(a*mix+np.eye(dp)/np.sqrt(dp)); c=unit(c*mix+np.eye(dq)/np.sqrt(dq))
        A=sgnm(rnd(rng,(N,3,dp,dp),cx)); C=sgnm(rnd(rng,(N,3,dq,dq),cx))
        X=rnd(rng,(N,6,no,n,n),cx)
    else:
        a,c,A,C,X,eps=start; a=unit(a+eps*rnd(rng,(N,dp,dp),cx)); c=unit(c+eps*rnd(rng,(N,dq,dq),cx))
        A=sgnm(A+eps*rnd(rng,(N,3,dp,dp),cx)); C=sgnm(C+eps*rnd(rng,(N,3,dq,dq),cx))
        X=X+eps*rnd(rng,(N,6,no,n,n),cx)
    X=povm(X,np.zeros((N,6,no,n,n)),1)
    for it in range(sweeps):
        kk=k if k0 is None or it>=sweeps//3 else k0+(k-k0)*it/(sweeps//3)
        R,Z,rP,rQ=reduced(a,c,A,C); K,r=kmats(R,Z,rP,rQ,kk); D=K-kk/6*r
        if fail: D=np.concatenate([D,0*D[:,:,:1]],2)
        X=povm(X,D,psteps if it<sweeps-1 else 40)
        B=(H(X)@X)[:,:,:4].reshape(N,6,4,dp,dq,dp,dq)
        G=np.einsum('ebxz,nebpqrs->nxzpqrs',TT,B,optimize=True); Bs=B.sum((1,2))
        T=np.einsum('nxzpqrs,nzqs->nxpr',G,Z,optimize=True)
        A=sgnm(np.swapaxes(np.einsum('nap,nxpq,nbq->nxab',a.conj(),T,a,optimize=True),-1,-2))
        M=np.einsum('nxab,nxpq->napbq',A,T,optimize=True)-kk/6*np.einsum('ab,npqrs,nqs->napbr',np.eye(dp),Bs,rQ,optimize=True)
        a=np.linalg.eigh(M.reshape(N,dp*dp,dp*dp))[1][...,-1].reshape(N,dp,dp)
        R,_,rP,_=reduced(a,c,A,C)
        T=np.einsum('nxzpqrs,nxpr->nzqs',G,R,optimize=True)
        C=sgnm(np.swapaxes(np.einsum('npa,nzpq,nqb->nzab',c.conj(),T,c,optimize=True),-1,-2))
        M=np.einsum('nzpq,nzab->npaqb',T,C,optimize=True)-kk/6*np.einsum('npqrs,npr,ab->nqasb',Bs,rP,np.eye(dq),optimize=True)
        c=np.linalg.eigh(M.reshape(N,dq*dq,dq*dq))[1][...,-1].reshape(N,dq,dq)
    R,Z,rP,rQ=reduced(a,c,A,C); K,r=kmats(R,Z,rP,rQ,k)
    Bf=(H(X)@X)[:,:,:4]
    F=np.einsum('nebij,nebji->n',Bf,K,optimize=True).real
    P=np.einsum('nebij,nij->n',Bf,np.swapaxes(r[:,0,0],-1,-2),optimize=True).real/6
    return F,P,(a,c,A,C,X)
# ---- hand-made models ----
s0=np.eye(2);sx=np.array([[0,1],[1,0]]);sy=np.array([[0,-1j],[1j,0]]);sz=np.diag([1.,-1]);PA=[sx,sy,sz]
J=np.array([[0.,-1],[1,0]])
def bell_units():
    """U_eta with U s_z U^+ = sgn(eta) s_eta(z)"""
    U=[]; m=(s0-1j*sx-1j*sy-1j*sz)/2
    cand=[np.eye(2),m,m@m,m.conj().T]+[(PA[i]-PA[j])/2**.5 for i in range(3) for j in range(3) if i!=j]
    cand+=[(PA[i]+PA[j])/2**.5 for i in range(3) for j in range(i)]
    for e in range(6):
        U.append(next(u for u in cand if all(np.allclose(u@PA[z]@u.conj().T,SGN[e]*PA[PERMS[e][z]]) for z in range(3))))
    return U
def ideal_vectors():
    """Bell vectors of B on PQ for shared states sum |jj>/sqrt2 and A=C=Paulis; found as top eigenvectors"""
    a=np.eye(2)[None]/2**.5; A=np.array(PA)[None].astype(complex)
    K,_=kmats(*reduced(a.astype(complex),a.astype(complex),A,A),0); w,v=np.linalg.eigh(K[0]); return w[...,-1],v[...,-1]
def realify(M):  # complex d x d -> real 2d x 2d : Re M (x) 1 + Im M (x) J
    return np.kron(M.real,np.eye(2))+np.kron(M.imag,J)
def flag_model(fail=True):
    """dimension 4 per share = qubit (x) flag. B fails when the flags disagree."""
    a=np.eye(4)/2; A=np.array([realify(p) for p in PA]); w,v=ideal_vectors()
    X=np.zeros((6,5,16,16)); w4=lambda M:M.reshape(2,2,2,2,2,2,2,2).transpose(0,2,1,3,4,6,5,7).reshape(16,16)
    JJ=np.kron(J,J); same=(np.eye(4)-JJ)/2; JP=np.kron(J,np.eye(2))
    for e in range(6):
        for b in range(4):
            pr=np.outer(v[e,b],v[e,b].conj())
            B=np.kron(pr.real,np.eye(4))@np.kron(np.eye(4),same)-np.kron(pr.imag,JP)@np.kron(np.eye(4),same)
            ww,vv=np.linalg.eigh((B+B.T)/2); assert ww.min()>-1e-9
            X[e,b]=w4((vv*np.sqrt(np.maximum(ww,0)))@vv.T)
        ww,vv=np.linalg.eigh(np.eye(16)-sum(X[e,b]@X[e,b] for b in range(4))); assert ww.min()>-1e-9
        X[e,4]=(vv*np.sqrt(np.maximum(ww,0)))@vv.T
    return a,a,A,A,X
def value(m,k=0):
    a,c,A,C,X=[np.asarray(t)[None] for t in m]; K,r=kmats(*reduced(a,c,A,C),k); B=(H(X)@X)[:,:,:4]
    return np.einsum('nebij,nebji->',B,K).real,np.einsum('nebij,nji->',B,r[:,0,0]).real/6
def job(t): 
    name,kw=t; t0=time.time(); F,P,m=run(**kw); k=kw['k']; j=F-k*P; i=j.argmax()
    return name,kw['k'],kw['N'],F[i],P[i],j[i],j,time.time()-t0,[t[i] for t in m],(7*F-90*P).max()
def line(n,k,q):
    jj=np.array(q[4]); print(f"{n:34s} k={k:7.4f} starts={q[0]:4d} F={q[2]:9.5f} P={q[3]:7.5f} F-kP={q[1]:9.6f} 7F-90P: here {7*q[2]-90*q[3]:9.5f}, best of all starts {q[7]:9.6f} hits={int((jj>q[1]-1e-3).sum()):3d} cpu={q[5]:.0f}s",flush=True)
def show(jobs,procs=4):
    """prints each group as soon as all its jobs are done"""
    left={}; res={}
    for n,kw in jobs: key=(n,round(kw['k'],4)); left[key]=left.get(key,0)+1
    with Pool(procs) as p:
        for r in p.imap(job,jobs,chunksize=1):
            key=(r[0],round(r[1],4)); q=res.setdefault(key,[0,-9,0,0,[],0,None,-99]); q[7]=max(q[7],r[9]); q[0]+=r[2]; q[4]+=list(r[6]); q[5]+=r[7]
            if r[5]>q[1]: q[1],q[2],q[3],q[6]=r[5],r[3],r[4],r[8]
            left[key]-=1
            if not left[key]: line(*key,q)
    return res
if __name__=="__main__":
    K=90/7; mode=sys.argv[1]
    if mode=="hand":
        w,v=ideal_vectors(); print("ideal complex F =",(w.sum())); F,P=value(flag_model()); print("flag model real, dim 4: F=%.10f P=%.10f 7F-90P=%.10f"%(F,P,7*F-90*P))
    if mode=="test":
        show([("complex 2x2 nofail",dict(dp=2,dq=2,cx=True,N=20,seed=1,k=0,fail=False,sweeps=200)),
              ("complex 2x2",dict(dp=2,dq=2,cx=True,N=20,seed=2,k=K,sweeps=200)),
              ("real 2x2 nofail",dict(dp=2,dq=2,cx=False,N=20,seed=3,k=0,fail=False,sweeps=200)),
              ("real 4x4 nofail",dict(dp=4,dq=4,cx=False,N=8,seed=4,k=0,fail=False,sweeps=200)),
              ("real 4x4",dict(dp=4,dq=4,cx=False,N=8,seed=5,k=K,sweeps=200))])

    if mode=="controls":
        J=[]
        for i in range(4):
            J+=[("complex 2x2 no failed outcome",dict(dp=2,dq=2,cx=True,N=25,seed=100+i,k=0,fail=False)),
                ("complex 2x2",dict(dp=2,dq=2,cx=True,N=25,seed=110+i,k=K)),
                ("complex 3x3",dict(dp=3,dq=3,cx=True,N=25,seed=120+i,k=K))]
            J+=[(f"real {p}x{q} no failed outcome",dict(dp=p,dq=q,cx=False,N=25,seed=130+10*p+100*q+i,k=0,fail=False)) for p,q in [(2,2),(3,3),(4,4),(2,4),(3,4),(5,5)]]
        show(J)
    if mode=="real":
        J=[]
        def add(p,q,n,rep,ks):
            for k in ks:
                J.extend((f"real {p}x{q}",dict(dp=p,dq=q,cx=False,N=n,seed=10**6*p+10**5*q+int(100*k)*10+i,k=k,k0=[None,6][i%2] if k>9 else None)) for i in range(rep))
        add(2,2,50,4,[K]); add(3,3,50,4,[K]); add(4,4,25,8,[K]); add(2,4,50,2,[K]); add(3,4,50,2,[K])
        for d in (2,3,4): add(d,d,25,4,[6,9,11.39,15])
        show(J)
    if mode=="real2":
        show([("real 4x4",dict(dp=4,dq=4,cx=False,N=25,seed=9000+i,k=15,k0=[None,6][i%2])) for i in range(4)]+
             [("real 5x5",dict(dp=5,dq=5,cx=False,N=10,seed=9100+i,k=K,k0=[None,6][i%2])) for i in range(4)])
    if mode=="clever":
        f=flag_model(); J=[]
        for k in [6,9,11.39,12,K,13.5]:
            for i,eps in enumerate([.003,.01,.03,.1]):
                J.append((f"flag model + noise {eps}",dict(dp=4,dq=4,cx=False,N=25,seed=7000+i,k=k,start=tuple(np.asarray(t)[None] for t in f)+(eps,))))
        F,P,m=run(4,4,False,25,130+40+400,0,fail=False); i=F.argmax(); print("best real start, B never fails: F=",F[i])
        X=np.concatenate([m[4][i],0*m[4][i][:,:1]],1); st=(m[0][i],m[1][i],m[2][i],m[3][i],X)
        for k in [9,11,11.39,12,K]:
            for i,eps in enumerate([.003,.01,.03,.1]):
                J.append((f"best no-fail model + noise {eps}",dict(dp=4,dq=4,cx=False,N=25,seed=8000+i,k=k,start=tuple(np.asarray(t)[None] for t in st)+(eps,))))
        show(J)
