"""See-saw over real models: maximise F - m*sum_h p_h (p_h = chance that B does not fail). Independent pure sources, local dims d."""
import sys,itertools,numpy as np,time
P3=list(itertools.permutations(range(3))); sg=[round(np.linalg.det(np.eye(3)[list(p)])) for p in P3]
def run(d,m,rng,it=1500,inner=5,stop=1e-11):
    def rpm(k): 
        X=rng.normal(size=(k,d,d)); X=X+X.transpose(0,2,1); return np.array([sgnm(x) for x in X])
    def sgnm(x):
        w,U=np.linalg.eigh(x); return (U*np.where(w>=0,1,-1))@U.T
    A=rpm(3);C=rpm(3);a=rng.normal(size=(d,d));c=rng.normal(size=(d,d));a/=np.linalg.norm(a);c/=np.linalg.norm(c)
    D=d*d; s=np.array([[(-1)**((z==b-1)+(b==0)) for z in range(3)] for b in range(4)])
    G=np.linalg.qr(rng.normal(size=(6,5*D,D)))[0].reshape(6,5,D,D); old=-1e9; shift=3+m+.01
    for n in range(it):
        # effective ops on P (d x d): a: A x P matrix a[i,p]
        TA=np.einsum('ip,xij,jq->xpq',a,A,a); TC=np.einsum('iq,zij,jr->zqr',c,C,c)
        RA=a.T@a;RC=c.T@c;R=np.kron(RA,RC)
        T=np.zeros((6,5,D,D))
        for h,p in enumerate(P3):
            K=[np.kron(TA[p[z]],TC[z]) for z in range(3)]
            for b in range(4): T[h,b]=sg[h]*sum(s[b,z]*K[z] for z in range(3))-m*R
        TT=T+shift*np.kron(np.eye(d)*np.trace(RA),np.eye(d))*0+shift*R
        for _ in range(inner):
            Y=np.einsum('hbij,hbjk->hbik',G,TT).reshape(6,5*D,D)
            U,_,V=np.linalg.svd(Y,full_matrices=False); G=(U@V).reshape(6,5,D,D)
        E=np.einsum('hbji,hbjk->hbik',G,G); val=np.sum(E*T)
        E4=E.reshape(6,5,d,d,d,d)
        # update A
        def lin(which):
            K=np.zeros((3,d,d,)) 
            return K
        Ec=np.einsum('hbpqrs,zqs->hbzpr',E4,TC)   # on P
        KA=np.zeros((3,d,d))
        for h,p in enumerate(P3):
            for z in range(3): KA[p[z]]+=sg[h]*np.einsum('b,bpr->pr',s[:,z],Ec[h,:4,z])
        A=np.array([sgnm(a@(k+k.T)@a.T) for k in KA])
        N=np.einsum('hbpqrs,qs->pr',E4[:,:4],RC)*m
        M=sum(np.kron(A[x],(KA[x]+KA[x].T)/2) for x in range(3))-np.kron(np.eye(d),N)
        a=np.linalg.eigh(M)[1][:,-1].reshape(d,d)
        TA=np.einsum('ip,xij,jq->xpq',a,A,a);RA=a.T@a
        Ea=np.einsum('hbpqrs,xpr->hbxqs',E4,TA); KC=np.zeros((3,d,d))
        for h,p in enumerate(P3):
            for z in range(3): KC[z]+=sg[h]*np.einsum('b,bpr->pr',s[:,z],Ea[h,:4,p[z]])
        C=np.array([sgnm(c@(k+k.T)@c.T) for k in KC])
        N=np.einsum('hbpqrs,pr->qs',E4[:,:4],RA)*m
        M=sum(np.kron(C[x],(KC[x]+KC[x].T)/2) for x in range(3))-np.kron(np.eye(d),N)
        w,U=np.linalg.eigh(M); c=U[:,-1].reshape(d,d); v=w[-1]
        if n%20==19:
            if v-old<stop: break
            old=v
    R=np.kron(a.T@a,c.T@c); p=np.array([np.sum(E[h,:4].sum(0)*R) for h in range(6)])
    return v,v+m*p.sum(),p,(A,C,a,c,E)
if __name__=='__main__':
    d=int(sys.argv[1]);m=eval(sys.argv[2],{'q':np.sqrt(6)});k=int(sys.argv[3]);seed=int(sys.argv[4]) if len(sys.argv)>4 else 0
    rng=np.random.default_rng(seed);t=time.time();r=[];best=None
    for i in range(k):
        o=run(d,m,rng); r.append(o[0])
        if best is None or o[0]>best[0]: best=o; print(i,'%.9f F=%.6f P=%.6f'%(o[0],o[1],o[2].mean()),np.round(o[2],4),'%.0fs'%(time.time()-t),flush=True)
        if time.time()-t>300: break
    print('sorted',np.round(sorted(r)[::-1][:8],6)); np.savez(f'best_d{d}.npz',A=best[3][0],C=best[3][1],a=best[3][2],c=best[3][3],E=best[3][4])
