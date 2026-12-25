"""Hand models for the loopholes, and a small see-saw in which A and C may fail too."""
import sys, numpy as np
from seesaw import *
def classical(aans,cans,bfun,ac=(1,1,1),cc=(1,1,1)):
    """deterministic: A answers ac[x] if x in aans, else fails; B gives bfun(eta) in 0..3 or None (failed).
    returns F, P_B (mean over eta), P_all (mean over the 18 used pairs eta,z)"""
    F=PB=PA=0
    for e in range(6):
        b=bfun(e)
        if b is None: continue
        PB+=1/6
        for z in range(3):
            x=PERMS[e][z]
            if x in aans and z in cans: F+=S[e,b,z]*ac[x]*cc[z]; PA+=1/18
    return F,PB,PA
def bestb(aans,cans):
    return lambda e:int(np.argmax([sum(S[e,b,z] for z in range(3) if PERMS[e][z] in aans and z in cans) for b in range(4)]))
def pr(n,F,P): print(f"{n:78s} F={F:8.4f} P={P:7.4f} 7F={7*F:8.3f} 90P+18={90*P+18:8.3f} excess={7*F-90*P-18:8.3f}")
def entangled():
    """flags of the two sources entangled with each other: project the flag model on 'flags agree' beforehand"""
    a,c,A,C,X=flag_model(); psi=np.einsum('ap,qc->apqc',a,c).reshape(4,16,4)
    B=np.swapaxes(X,-1,-2)@X; same=B[0,:4].sum(0); psi=np.einsum('ij,ajc->aic',same,psi); psi/=np.linalg.norm(psi)
    F=np.einsum('ebxz,aic,xad,ebij,zcf,djf->',TT,psi,A,B[:,:4],C,psi,optimize=True)
    return F,np.einsum('aic,ebij,ajc->',psi,B[:,:4],psi)/6
def run3(dp,dq,N,seed,sweeps=400):
    """maximise 7F - 90 P_all; A and C have effects for +1, -1, failed; real numbers"""
    rng=np.random.default_rng(seed); n=dp*dq
    al=np.array([1,-1]); W=np.zeros((6,4,3,2,3,2))
    for e in range(6):
        for b in range(4):
            for z in range(3):
                W[e,b,PERMS[e][z],:,z,:]=7*S[e,b,z]*np.outer(al,al)-5
    a=unit(rng.normal(size=(N,dp,dp))+np.eye(dp)); c=unit(rng.normal(size=(N,dq,dq))+np.eye(dq))
    XA=povm(rng.normal(size=(N,3,3,dp,dp)),np.zeros((N,3,3,dp,dp)),1); XC=povm(rng.normal(size=(N,3,3,dq,dq)),np.zeros((N,3,3,dq,dq)),1)
    X=povm(rng.normal(size=(N,6,5,n,n)),np.zeros((N,6,5,n,n)),1); z0=lambda D:np.concatenate([D,0*D[:,:,:1]],2)
    sy_=lambda M:(M+np.swapaxes(M,-1,-2))/2
    for it in range(sweeps):
        A=(H(XA)@XA)[:,:,:2]; C=(H(XC)@XC)[:,:,:2]
        R=np.einsum('nap,nxuab,nbq->nxupq',a,A,a,optimize=True); Z=np.einsum('npa,nzvab,nqb->nzvpq',c,C,c,optimize=True)
        D=np.einsum('ebxuzv,nxupq,nzvrs->nebprqs',W,R,Z,optimize=True).reshape(N,6,4,n,n)
        X=povm(X,z0(sy_(D)),3 if it<sweeps-1 else 30); B=(H(X)@X)[:,:,:4].reshape(N,6,4,dp,dq,dp,dq)
        J=np.einsum('nebij,nebij->n',B.reshape(N,6,4,n,n),D)
        G=np.einsum('ebxuzv,nebpqrs->nxuzvpqrs',W,B,optimize=True)
        T=sy_(np.einsum('nxuzvpqrs,nzvqs->nxupr',G,Z,optimize=True))
        XA=povm(XA,z0(sy_(np.einsum('nap,nxupq,nbq->nxuab',a,T,a,optimize=True))),5); A=(H(XA)@XA)[:,:,:2]
        a=np.linalg.eigh(np.einsum('nxuab,nxupq->napbq',A,T,optimize=True).reshape(N,dp*dp,-1))[1][...,-1].reshape(N,dp,dp)
        R=np.einsum('nap,nxuab,nbq->nxupq',a,A,a,optimize=True)
        T=sy_(np.einsum('nxuzvpqrs,nxupr->nzvqs',G,R,optimize=True))
        XC=povm(XC,z0(sy_(np.einsum('npa,nzvpq,nqb->nzvab',c,T,c,optimize=True))),5); C=(H(XC)@XC)[:,:,:2]
        c=np.linalg.eigh(np.einsum('nzvpq,nzvab->npaqb',T,C,optimize=True).reshape(N,dq*dq,-1))[1][...,-1].reshape(N,dq,dq)
    return J
if __name__=="__main__":
    al={0,1,2}
    F,P,_=classical(al,al,lambda e:0 if SGN[e]<0 else None); pr("classical: A=C=+1, B says 0 for odd eta and fails for even eta",F,P)
    F,P=value(flag_model()); pr("flag model, P_acc as mean over eta",F,P)
    print("-- P_acc read off from one setting eta only")
    pr("classical model above, P_acc read at an even eta",9,0)
    print("-- B always answers Bell outcomes; A fails for x=1")
    F,PB,PA=classical({1,2},al,bestb({1,2},al)); pr("A's failures not in P (P = B did not fail)",F,PB); pr("A's failures in P (P = nobody failed)",F,PA)
    F,PB,PA=classical({1,2},{1,2},bestb({1,2},{1,2})); pr("A and C both silent for setting 1, P = nobody failed",F,PA)
    print("-- sources entangled with each other"); pr("real, flags of all four shares in one joint state",*entangled())
    F,P=value(flag_model()); print("-- score divided by P_acc: F/P =",F/P,"against real bound without failures 14.6969")
    for d,N in [((1,1),200),((2,2),60),((3,3),30),((2,4),30),((4,4),16)]:
        J=run3(*d,N,5,300 if d==(4,4) else 400); print(f"A, B, C may all fail, P = nobody failed, real {d}: starts={N} largest 7F-90P={J.max():.6f} hits={(J>J.max()-1e-3).sum()}",flush=True)
