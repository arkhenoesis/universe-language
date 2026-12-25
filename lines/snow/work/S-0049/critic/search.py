"""Referee's own search for S-0049. Own code, nothing taken from the author's programs.
A: see-saw over everything (pure sources as vectors, observables), every labelling.
B: gradient climbs from edges (Bloch lengths near 0, near 1, |00>, d near 1/6).
C: attack on the single inequalities of step 5.   D: the real model, and a direct check of the score.
E: stations with unequal detectors, as chance labels per ideal click pattern."""
import itertools, time, sys
import numpy as np
from scipy.optimize import minimize
t0=time.time(); rng=np.random.default_rng(491)
I=np.eye(2,dtype=complex); SX=np.array([[0,1],[1,0]],complex); SY=np.array([[0,-1j],[1j,0]]); SZ=np.diag([1,-1]).astype(complex)
P3=np.array([SX,SY,SZ])
s2=2**-.5
v=lambda *x: np.array(x,complex)
pj=lambda x: np.outer(x,x.conj())
psp,psm=pj(v(0,s2,s2,0)),pj(v(0,s2,-s2,0)); e00,e11=pj(v(1,0,0,0)),pj(v(0,0,0,1))
php,phm=pj(v(s2,0,0,s2)),pj(v(s2,0,0,-s2))
B4=[(0,0),(0,1),(1,0),(1,1)]
def chars(b): p,q=(-1)**b[0],(-1)**b[1]; return np.array([q,p,p*q])     # order q,p,pq
# T = sum_{z,chi} S[z,chi] <A_chi C_z X_chi>, with A_pq := A3 (sign in S)
S=np.array([[1,1,0],[1,-1,0],[1,0,-1],[1,0,1],[0,1,-1],[0,1,1]],float)
def Xs(events,labels): return sum(chars(b)[:,None,None]*E for E,b in zip(events,labels))
MER=[psp,psm,e00+e11]; SEP=[psp,psm,e00,e11]
def direct(psi1,psi2,A,C,events,labels):
    """score written as in the statement, from the full state; A=(A1,A2,A3), C=(C1..C6)"""
    st=np.einsum('aq,rc->aqrc',psi1,psi2); T=0
    for b in B4:
        E=sum([e for e,l in zip(events,labels) if tuple(l)==b],np.zeros((4,4),complex)).reshape(2,2,2,2)
        s=lambda x,z: np.einsum('aqrc,ad,qrst,ce,dste->',st.conj(),A[x-1],E,C[z-1],st).real
        p,q=(-1)**b[0],(-1)**b[1]
        T+=q*(s(1,1)+s(1,2))+p*(s(2,1)-s(2,2))+q*(s(1,3)+s(1,4))-p*q*(s(3,3)-s(3,4))+p*(s(2,5)+s(2,6))-p*q*(s(3,5)-s(3,6))
    return T
def sgn(H):
    H=(H+np.conj(np.swapaxes(H,-1,-2)))/2; w,V=np.linalg.eigh(H)
    return np.einsum('...ij,...j,...kj->...ik',V,np.where(w>=0,1.,-1.),V.conj())
def top(M):
    M=(M+np.conj(np.swapaxes(M,-1,-2)))/2; w,V=np.linalg.eigh(M); return w[...,-1],V[...,-1]
def seesaw(X,p1,p2,A,it=300):
    N=len(X); X=X.reshape(N,3,2,2,2,2)
    for k in range(it):
        # Q[n,chi,r,t]: operator on qubit 2 after end A and qubit 1 are done
        Y=np.einsum('naq,nxad,nxqrst,nds->nxrt',p1.conj(),A,X,p1,optimize=True)
        H=np.einsum('zx,nrc,nxrt,nte->nzce',S,p2.conj(),Y,p2,optimize=True)      # <..c| |e..>
        C=sgn(np.swapaxes(H,-1,-2))
        CS=np.einsum('zx,nzce->nxce',S,C)
        Z=np.einsum('nrc,nxce,nxqrst,nte->nxqs',p2.conj(),CS,X,p2,optimize=True)
        G=np.einsum('naq,nxqs,nds->nxad',p1.conj(),Z,p1,optimize=True)
        A=sgn(np.swapaxes(G,-1,-2))
        M=np.einsum('nxad,nxqs->naqds',A,Z).reshape(N,4,4); val,u=top(M); p1=u.reshape(N,2,2)
        Y=np.einsum('naq,nxad,nxqrst,nds->nxrt',p1.conj(),A,X,p1,optimize=True)
        M=np.einsum('nxrt,nxce->nrcte',Y,CS).reshape(N,4,4); val,u=top(M); p2=u.reshape(N,2,2)
    return val,p1,p2,A,C
def rsrc(n,eps=None):
    g=rng.normal(size=(n,2,2))+1j*rng.normal(size=(n,2,2))
    if eps is not None:
        U,_,W=np.linalg.svd(g); d=np.zeros((n,2,2)); d[:,0,0]=np.sqrt(1-eps**2); d[:,1,1]=eps; g=U@d@W
    return g/np.linalg.norm(g,axis=(1,2),keepdims=True)
def robs(n):
    g=rng.normal(size=(n,3,2,2))+1j*rng.normal(size=(n,3,2,2)); return sgn(g+np.conj(np.swapaxes(g,-1,-2)))
def runA(name,events,starts,it):
    labs=list(itertools.product(B4,repeat=len(events))); best=-1; X=np.array([Xs(events,l) for l in labs])
    for kind,eps in [('random',None),('product',0.),('eps 1e-6',1e-6),('eps 1e-2',1e-2),('eps 0.3',.3),('maximal',s2)]:
        n=len(labs)*starts; XX=np.repeat(X,starts,0)
        val,p1,p2,A,C=seesaw(XX,rsrc(n,eps),rsrc(n,eps),robs(n),it)
        k=val.argmax(); l=labs[k//starts]; d=direct(p1[k],p2[k],A[k],C[k],events,l)
        best=max(best,val[k]); print(f'A {name:9s} start {kind:9s} runs {n:6d}: best {val[k]:.9f}  same point, score as in the statement {d:.9f}',flush=True)
    return best
# ---- B: function with C solved by trace norms
def sq(r): w,V=np.linalg.eigh(r); return (V*np.sqrt(np.clip(w,0,None)))@V.conj().T
tn=lambda M: np.abs(np.linalg.eigvalsh(M)).sum()
def bl(x):  # any real 3-vector -> Bloch vector of length sin^2-like in [0,1]
    r=np.linalg.norm(x); return x*0 if r<1e-300 else x/r*np.sin(r)
def ob(x):  # 5 numbers -> observable with eigenvalues cos
    n=x[:3]/(np.linalg.norm(x[:3])+1e-300); N=np.einsum('i,ijk',n,P3); return (np.cos(x[3])*(I+N)+np.cos(x[4])*(I-N))/2
def us(a,b,A,X):
    r1,r2=sq((I+np.einsum('i,ijk',a,P3))/2),sq((I+np.einsum('i,ijk',b,P3))/2); out=[]
    for x in range(3):
        h=r1@A[x]@r1; out.append(r2@np.einsum('qs,sraq->ra',h,X[x].reshape(2,2,2,2).transpose(0,1,3,2))@r2)
    return out
def TB(y,X):
    U=us(bl(y[:3]),bl(y[3:6]),[ob(y[6+5*i:11+5*i]) for i in range(3)],X)
    return sum(tn(sum(S[z,x]*U[x] for x in range(3))) for z in range(6))
def runB(name,events,tmax):
    labs=[l for l in itertools.product(B4,repeat=len(events)) if l[0]!=l[1] and l[0]==(0,0)]; t=time.time(); best=-1;n=0
    lens=[1.,1-1e-9,1-1e-4,.95,.5,1e-3]
    da=np.sqrt(1-2/3.)   # both Bloch lengths this: d=1/6
    while time.time()-t<tmax:
        l=labs[n%len(labs)]; X=Xs(events,l); y=rng.normal(size=21)*1.5
        for o,L in ((0,rng.choice(lens+[da])),(3,rng.choice(lens+[da]))):
            u=rng.normal(size=3) if rng.random()<.6 else np.array([0,0,1.])+1e-3*rng.normal(size=3)
            y[o:o+3]=u/np.linalg.norm(u)*np.arcsin(L)
        if n%3==0: y[[9,10,14,15,19,20]]=np.array([0,np.pi]*3)+1e-3*rng.normal(size=6)
        if n%3==1: y[[9,10]]=1e-3; 
        r=minimize(lambda z:-TB(z,X),y,method='BFGS',options={'maxiter':150}); best=max(best,-r.fun); n+=1
    print(f'B {name}: {n} edge climbs, best {best:.9f}',flush=True)
def runC(tmax):
    """pairs of step 5, X_0=ZZ: want pair(0,i)<=2+D and pair(i,j)<=2-2D, all observables free"""
    SW=np.array([[1,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,1]],complex); Z1=np.kron(SZ,I); X=[np.kron(SZ,SZ),SW,Z1@SW@Z1]
    t=time.time(); w=[-9,-9,-9]; n=0
    def f(y,k):
        a,b=bl(y[:3]),bl(y[3:6]); D=(1-a@a)*(1-b@b)/4; U=us(a,b,[ob(y[6+5*i:11+5*i]) for i in range(3)],X)
        i,j,B=[(0,1,2+D),(0,2,2+D),(1,2,2-2*D)][k]; return tn(U[i]+U[j])+tn(U[i]-U[j])-B
    while time.time()-t<tmax:
        k=n%3; y=rng.normal(size=21)*1.5; r=minimize(lambda z:-f(z,k),y,method='BFGS',options={'maxiter':120}); w[k]=max(w[k],-r.fun); n+=1
    print(f'C step 5: {n} climbs, largest excess over the bound: pair(0,i) {w[0]:.2e}, pair(0,j) {w[1]:.2e}, pair(i,j) {w[2]:.2e}',flush=True)
def runD():
    p=np.eye(2,dtype=complex)*s2; C1,C2=(SZ+SX)*s2,(SZ-SX)*s2; A=[SZ,SX,I]; C=[C1,C2,SZ,SZ,SX,SX]
    print('D real model:',f'{direct(p,p,A,C,[php,phm,psp,psm],[(0,0),(1,0),(0,1),(1,1)]):.12f}','4+2sqrt2 =',f'{4+2*2**.5:.12f}','largest imaginary entry',max(abs(np.imag(m)).max() for m in A+C+[php,phm,psp,psm]))
    k=np.zeros((2,2),complex);k[0,0]=1; print('D |00>|00>:',direct(k,k,[I]*3,[I]*6,MER,[(0,1),(1,0),(0,0)]))
    # S vs statement, random point
    e=0
    for _ in range(300):
        l=[B4[i] for i in rng.integers(0,4,4)]; p1,p2=rsrc(1)[0],rsrc(1)[0]; A=robs(1)[0]; C=[robs(1)[0,0] for _ in range(6)]
        X=Xs(SEP,l).reshape(3,2,2,2,2); st=np.einsum('aq,rc->aqrc',p1,p2)
        T=sum(S[z,x]*np.einsum('aqrc,ad,qrst,ce,dste->',st.conj(),A[x],X[x],C[z],st).real for z in range(6) for x in range(3)); e=max(e,abs(T-direct(p1,p2,A,C,SEP,l)))
    print('D characters against the statement, 300 random points, largest difference',f'{e:.1e}')
    e=0
    for _ in range(300):   # trace-norm form against state form with the best C
        l=[B4[i] for i in rng.integers(0,4,4)]; a,b=bl(rng.normal(size=3)),bl(rng.normal(size=3)); A=robs(1)[0]; X=Xs(SEP,l)
        U=us(a,b,A,X); T=sum(tn(sum(S[z,x]*U[x] for x in range(3))) for z in range(6))
        p1=sq((I+np.einsum('i,ijk',a,P3))/2).T; p2=sq((I+np.einsum('i,ijk',b,P3))/2)  # |psi> = (1 x sqrt r)|Omega>
        C=[sgn(sum(S[z,x]*U[x] for x in range(3))) for z in range(6)]
        e=max(e,abs(T-direct(p1,p2,[m.T for m in A],[m.T for m in C],SEP,l)))
    print('D trace-norm form against full states, 300 random points, largest difference',f'{e:.1e}',flush=True)
def runE(starts,it):
    # 8 ideal patterns; each detector has its own efficiency; an observed click set gets a label or none
    pats=[((0,1),psp/2),((2,3),psp/2),((0,3),psm/2),((1,2),psm/2),((0,0),e00/2),((2,2),e00/2),((1,1),e11/2),((3,3),e11/2)]
    XX=[]
    for _ in range(400):
        eta=rng.choice([0,.3,.7,1.],size=4); lab={}
        def ch(o):
            if o not in lab: lab[o]=chars(B4[rng.integers(4)])*(rng.random()<.8)
            return lab[o]
        X=np.zeros((3,4,4),complex)
        for (i,j),E in pats:
            for u,w in itertools.product((0,1),repeat=2):
                pr=(eta[i] if u else 1-eta[i])*(eta[j] if w else 1-eta[j]); o=tuple(sorted(set(([i] if u else [])+([j] if w else []))))
                X+=pr*ch(o)[:,None,None]*E
        XX.append(X)
    X=np.repeat(np.array(XX),starts,0); n=len(X); val,*_=seesaw(X,rsrc(n),rsrc(n),robs(n),it)
    print(f'E unequal detectors: 400 stations, {n} runs, best {val.max():.9f}',flush=True)
runD()
runA('merged',MER,30,300); print('t',round(time.time()-t0)); runA('separate',SEP,12,300); print('t',round(time.time()-t0))
runE(10,200); runC(60); runB('merged',MER,80); runB('separate',SEP,80)
print('seconds',round(time.time()-t0))
