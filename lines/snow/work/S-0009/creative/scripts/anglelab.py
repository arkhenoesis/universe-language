# Tools for angles_page.md. n contacts in order on the rim. Readings: current through neighbours i,i+1, voltage on neighbours j,j+1 (n(n-3)/2 numbers, all > 0).
# They fix every quartet, and L up to row and column factors. For a set of contacts: q* = largest m so that exp(pi m d) has one positive eigenvalue
# (four contacts: q* = v). By K some spot has conductance <= q*. Error of q* by its exact gradient.
import sys,os,itertools,numpy as np,scipy.sparse as sp,scipy.sparse.linalg as sl
from scipy.special import ellipk,ellipj
from scipy.optimize import brentq
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../../S-0006/creative/scripts"))
from sheet import Sheet
def plan(n):
    pr=[(i,j)for i in range(n)for j in range(i+1,n)];ix={p:k for k,p in enumerate(pr)};f=lambda i,j:ix[tuple(sorted((i%n,j%n)))]
    rd=[(i,j)for i in range(n)for j in range(i+2,n)if(j+1)%n!=i];A=np.zeros((len(rd),len(pr)))
    for r,(i,j)in enumerate(rd):
        for a,b,s in((i,j,1),(i+1,j+1,1),(i,j+1,-1),(i+1,j,-1)):A[r,f(a,b)]+=s/2
    B=np.linalg.pinv(A);D=np.zeros((n,n,len(rd)))                              # d = B.reading (own resistances free, chosen smallest)
    for(i,j),k in ix.items():D[i,j]=D[j,i]=B[k]
    return rd,D
def readings(d,rd):
    n=len(d);return np.array([(d[i,j]+d[(i+1)%n,(j+1)%n]-d[i,(j+1)%n]-d[(i+1)%n,j])/2 for i,j in rd])
def qstar(x,D,sets,hi=60.):
    """x readings, sets: array (N,k) of contacts; returns q*, gradient of q* by readings"""
    d=D@x;I=np.asarray(sets);dd=d[I[:,:,None],I[:,None,:]];k=I.shape[1];off=~np.eye(k,dtype=bool)
    def second(q):
        E=np.pi*q[:,None,None]*dd;E=E-E.max((1,2),keepdims=True);L=np.exp(E)*off;s=1/np.sqrt(L.sum(2));return L*s[:,:,None]*s[:,None,:],s
    lo=np.full(len(I),1e-3);h=np.full(len(I),hi)
    for _ in range(44):
        m=np.sqrt(lo*h);e=np.linalg.eigvalsh(second(m)[0])[:,-2];lo=np.where(e<=0,m,lo);h=np.where(e<=0,h,m)
    L,s=second(lo);w,V=np.linalg.eigh(L);y=V[:,:,-2];F=y[:,:,None]*L*y[:,None,:];den=(F*dd).sum((1,2))
    g=np.stack([(F*D[:,:,r][I[:,:,None],I[:,None,:]]).sum((1,2))for r in range(len(x))],1);return lo,-lo[:,None]*g/den[:,None]
def table(S,c,C):
    n=S.n;H=np.zeros((n+1,n));H[:-1]+=c/2;H[1:]+=c/2;V=np.zeros((n,n+1));V[:,:-1]+=c/2;V[:,1:]+=c/2;g=np.r_[H.ravel(),V.ravel()];M=(n+1)**2
    W=sp.coo_matrix((g,(S.i,S.j)),(M,M)).tocsr();W=W+W.T;lu=sl.splu((sp.diags(np.asarray(W.sum(1)).ravel())-W).tocsc()[1:,1:],permc_spec="MMD_AT_PLUS_A",options=dict(SymmetricMode=True))
    B=np.zeros((M,len(C)));B[C,range(len(C))]=1;U=np.zeros((M,len(C)));U[1:]=lu.solve(B[1:]);G=U[C];d=np.diag(G);return d[:,None]+d[None]-2*G
K=lambda m:ellipk(m);MM=brentq(lambda m:K(1-m)/K(m)-2,1e-4,.5)
def halfplane(t):                                                              # rim place t in [0,4) of the unit square -> real line
    k=int(t)%4;f=t-int(t);q=K(MM)
    if k==0:return ellipj(q*(2*f-1),MM)[0]
    if k==2:s=ellipj(q*(1-2*f),MM)[0];return 1/(np.sqrt(MM)*s)if s else 1e18
    y=2*q*(f if k==1 else 1-f);r=1/ellipj(y,1-MM)[2];return r if k==1 else -r
def even_square(ts,rd):
    x=[halfplane(t)for t in ts];n=len(x);return np.array([np.log(abs((x[j]-x[i])*(x[(j+1)%n]-x[(i+1)%n])/((x[(j+1)%n]-x[i])*(x[j]-x[(i+1)%n]))))/np.pi for i,j in rd])
