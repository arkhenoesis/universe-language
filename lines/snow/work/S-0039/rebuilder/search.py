"""See-saw search over REAL models with independent sources: maximise F - m*P_acc.
Bound to test (m=90/7): F - m*P_acc <= 18/7. A failing bound would show a larger number."""
import numpy as np, itertools, sys, cvxpy as cp
from numeric import perms,sgn,sg
def sym(M): return (M+M.T)/2
def run(d,m,rng,it=25,cplx=False):
    ty=complex if cplx else float
    rnd=lambda *s:rng.normal(size=s)+(1j*rng.normal(size=s) if cplx else 0)
    def obs():
        q,_=np.linalg.qr(rnd(d,d)); k=np.diag(rng.choice((1.,-1.),d)); return q@k@q.conj().T
    A=[obs() for _ in range(3)]; C=[obs() for _ in range(3)]
    nrm=lambda v:v/np.linalg.norm(v)
    u=nrm(rnd(d,d)); v=nrm(rnd(d,d))       # u[a,p], v[q,c]
    Bs=[cp.Variable((d*d,d*d),hermitian=True) if cplx else cp.Variable((d*d,d*d),symmetric=True) for _ in range(4)]
    Ms=[cp.Parameter((d*d,d*d),hermitian=True) if cplx else cp.Parameter((d*d,d*d),symmetric=True) for _ in range(4)]
    prob=cp.Problem(cp.Maximize((cp.real if cplx else (lambda e:e))(sum(cp.trace(b@M) for b,M in zip(Bs,Ms)))),[b>>0 for b in Bs]+[np.eye(d*d)-sum(Bs)>>0])
    val=-9
    for _ in range(it):
        rA=lambda O:np.einsum('ap,ab,bq->qp',u.conj(),O,u)   # operator on P
        rC=lambda O:np.einsum('pa,ab,qb->qp',v.conj(),O,v)
        n=np.kron(rA(np.eye(d)),rC(np.eye(d))); BB={}; F=P=0
        for p in perms:
            for b in range(4):
                M=sum(sgn(p)*sg(z,b)*np.kron(rA(A[p[z-1]-1]),rC(C[z-1])) for z in (1,2,3))-m/6*n
                Ms[b].value=(M+M.conj().T)/2
            prob.solve(solver=cp.SCS,eps=1e-7,max_iters=20000)
            T=[]
            for b in Bs:                                   # make exactly feasible
                w,U=np.linalg.eigh((b.value+b.value.conj().T)/2); T.append((U*np.clip(w,0,None))@U.conj().T)
            top=max(1,np.linalg.eigvalsh(sum(T))[-1]); BB[p]=[x/top for x in T]
        T4={p:[x.reshape(d,d,d,d) for x in BB[p]] for p in perms}
        def effA(vv,CC):
            """operators on A-P for each x, and the accept operator on P"""
            K=[np.zeros((d,d),ty) for _ in range(3)]; N=np.zeros((d,d),ty)
            for p in perms:
                for b in range(4):
                    N+=np.einsum('xc,pxqy,yc->pq',vv.conj(),T4[p][b],vv)/6
                    for z in (1,2,3): K[p[z-1]-1]+=sgn(p)*sg(z,b)*np.einsum('xc,cd,pxqy,yd->pq',vv.conj(),CC[z-1],T4[p][b],vv)
            return K,N
        def effC(uu,AA):
            K=[np.zeros((d,d),ty) for _ in range(3)]; N=np.zeros((d,d),ty)
            for p in perms:
                for b in range(4):
                    N+=np.einsum('ap,pxqy,aq->xy',uu.conj(),T4[p][b],uu)/6
                    for z in (1,2,3): K[z-1]+=sgn(p)*sg(z,b)*np.einsum('ap,ab,pxqy,bq->xy',uu.conj(),AA[p[z-1]-1],T4[p][b],uu)
            return K,N
        def sign(M):
            w,U=np.linalg.eigh((M+M.conj().T)/2); return (U*np.where(w>=0,1.,-1.))@U.conj().T
        K,N=effA(v,C); A=[sign(np.einsum('ap,pq,bq->ba',u.conj(),k,u)) for k in K]
        H=sum(np.kron(a,k) for a,k in zip(A,K))-m*np.kron(np.eye(d),N); w,U=np.linalg.eigh((H+H.conj().T)/2); u=U[:,-1].reshape(d,d)
        K,N=effC(u,A); C=[sign(np.einsum('xc,xy,yd->dc',v.conj(),k,v)) for k in K]
        H=sum(np.kron(k,c) for k,c in zip(K,C))-m*np.kron(N,np.eye(d)); w,U=np.linalg.eigh((H+H.conj().T)/2); v=U[:,-1].reshape(d,d)
        P=np.einsum('xc,xy,yc->',v.conj(),N,v).real; new=w[-1]
        if new-val<1e-7: break
        val=new
    return max(val,new),P,new+m*P
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); d=int(sys.argv[2]); n=int(sys.argv[3]); cx=sys.argv[4]=='complex'
    for m in map(float,sys.argv[5:]):
        r=sorted((run(d,m,rng,cplx=cx) for _ in range(n)),reverse=True)
        print(f"{'complex' if cx else 'real'} d={d} starts={n} m={m:.4f}: best F-m*P={r[0][0]:.5f} at P_acc={r[0][1]:.4f} F={r[0][2]:.4f}; 18/7={18/7:.5f}",flush=True)
