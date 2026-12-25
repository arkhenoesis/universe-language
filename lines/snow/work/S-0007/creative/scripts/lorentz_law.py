# Conjecture K: conductance >= 1 everywhere => the matrix L_ij = exp(pi d_ij), zero diagonal, has exactly ONE positive eigenvalue (any number of rim contacts).
# For 4 contacts this is the known bound v >= 1. Test on strongly uneven sheets. Rows are rescaled (allowed: self energies) before looking at eigenvalues.
import sys,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../../S-0006/creative/scripts"))
import numpy as np, itertools, scipy.sparse as sp, scipy.sparse.linalg as sl, sheet, time
def table(S,c,C,want=False):
    n=S.n;H=np.zeros((n+1,n));H[:-1]+=c/2;H[1:]+=c/2;V=np.zeros((n,n+1));V[:,:-1]+=c/2;V[:,1:]+=c/2;g=np.r_[H.ravel(),V.ravel()];M=(n+1)**2
    W=sp.coo_matrix((g,(S.i,S.j)),(M,M)).tocsr();W=W+W.T;lu=sl.splu((sp.diags(np.asarray(W.sum(1)).ravel())-W).tocsc()[1:,1:],permc_spec="MMD_AT_PLUS_A",options=dict(SymmetricMode=True))
    B=np.zeros((M,len(C)));B[C,range(len(C))]=1;U=np.zeros((M,len(C)));U[1:]=lu.solve(B[1:]);G=U[C];d=np.diag(G);D=d[:,None]+d[None]-2*G;return (D,U) if want else D
def balance(D,q=1.):                 # exp(pi q d) with rows/columns rescaled so that every row sums to 1
    k=len(D);E=np.pi*q*D;off=~np.eye(k,dtype=bool);a=np.zeros(k)
    for _ in range(300):
        X=E+a[:,None]+a[None];X[~off]=-np.inf;m=X.max(1);a-=.5*(m+np.log(np.exp(X-m[:,None]).sum(1)))
    X=np.exp(E+a[:,None]+a[None]);X[~off]=0;return X
def second(D,q=1.):return np.linalg.eigvalsh(balance(D,q))[-2]
if __name__=="__main__":
    r=np.random.default_rng(20261225);t0=time.time();b=12;S={n:sheet.Sheet(n) for n in(48,96,192)}
    for k in(4,5,6,8):
        ev=[]
        for K in(2,30,1e4):
            worst=-9;z=None
            for _ in range(60):
                p=r.random();c=np.exp(np.log(K)*(r.random((b,b)) if p<.3 else (r.random((b,b))<r.uniform(.05,.6)) if p<.7 else np.kron(r.random((4,4))<r.uniform(.1,.6),np.ones((3,3)))))
                t=np.sort(r.choice(48,k,replace=False))/12;s=second(table(S[48],np.kron(c,np.ones((4,4))),[S[48].node(x) for x in t]))
                if s>worst:worst,z=s,(c,t)
            fine=[second(table(S[n],np.kron(z[0],np.ones((n//b,)*2)),[S[n].node(x) for x in z[1]])) for n in(96,192)];e=[second(table(S[n],np.ones((n,n)),[S[n].node(x) for x in z[1]])) for n in(96,192)]
            ev.append("K=%g: %.1e -> %.1e %.1e (even: %.1e %.1e)"%(K,worst,*fine,*e))
        print("contacts",k,"| second eigenvalue, largest of 60 sheets, then finer grids |"," | ".join(ev),flush=True)
    print("seconds",round(time.time()-t0))
