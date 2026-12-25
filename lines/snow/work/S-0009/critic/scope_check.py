"""Critic 2, S-0009: which departures from the conditions can break the law? Even sheet of conductance exactly 1 (round), n = 4, 5, 6 contacts.
(a) WIDE ideal contacts on the rim (electrode = piece of rim at one potential).  By hand: such a contact is a piece of metal in the sheet, conductance >= 1, so the law must hold.
(b) point contacts INSIDE the sheet.  (c) a round HOLE in the middle, point contacts on the outer rim.  (d) reading errors on a nearly even sheet.
Printed: number of cases whose table has two or more positive eigenvalues, and the largest second eigenvalue after scaling rows and columns."""
import numpy as np
rng=np.random.default_rng(5); PI=np.pi
def second(P):                       # P = exp(-2 pi G) or exp(pi d), diagonal 0; scaled so that all rows are alike
    P=P.copy(); np.fill_diagonal(P,0)
    for _ in range(200):
        s=np.sqrt(P.sum(1)); P=P/s[:,None]/s[None]
    return np.linalg.eigvalsh(P)[-2]
def show(nm,v,eps=1e-9): v=np.array(v); print('%-58s cases %5d  broken %5d  largest second eigenvalue %+.2e'%(nm,len(v),(v>eps).sum(),v.max()),flush=True)
def wide(c,h,m=24):                  # arcs centre c, half width h; density sum q_k T_k(t)/(pi sqrt(1-t^2)); kernel -(1/pi) ln|2 sin((x-y)/2)|
    n=len(c); th=(np.arange(m)+.5)*PI/m; t=np.cos(th); T=np.cos(np.outer(th,np.arange(m))); A=np.zeros((n*m,n*m))
    for i in range(n):
        x=c[i]+h[i]*t
        for j in range(n):
            y=c[j]+h[j]*t
            if i==j:                 # ln|2 sin(d/2)| = ln|d| + smooth
                D=(x[:,None]-y[None])/2; R=np.where(D==0,0,np.log(np.abs(np.sinc(D/PI)))); S=R@T/m; k=np.arange(1,m); S[:,0]+=np.log(h[i]/2); S[:,1:]-=T[:,1:]/k
            else: S=np.log(np.abs(2*np.sin((x[:,None]-y[None])/2)))@T/m
            A[i*m:(i+1)*m,j*m:(j+1)*m]=-S/PI
    # unknown: densities and potentials; k=0 coefficient = current of the electrode
    B=np.zeros((n*m+n,n*m+n)); B[:n*m,:n*m]=A
    for i in range(n): B[i*m:(i+1)*m,n*m+i]=-1; B[n*m+i,i*m]=1
    Z=np.linalg.solve(B,np.r_[np.zeros((n*m,n)),np.eye(n)])[n*m:]; return Z
def arcs(n,fill):
    g=rng.dirichlet(np.ones(n)); w=rng.uniform(.05,fill,n)*g*2*PI; e=np.r_[0,np.cumsum(g)[:-1]]*2*PI; return e+g*PI,w/2
c,h=np.arange(4)*PI/2,np.full(4,1e-3); print('check: tiny contacts, four alike: exp-law sum - 1 = %.1e (0 for points)'%(lambda Z:(lambda G:np.exp(-PI*(G[0,0]*0+ (Z[0,2]+Z[1,3]-Z[0,1]-Z[2,3])*-1))*2-1)(Z))(wide(c,h)))
for fill in (.3,.9,.99):
    a=[];b=[]
    for _ in range(600):
        n=rng.integers(4,7); C,H=arcs(n,fill); Z=wide(C,H); Z2=wide(C,H,36); d=lambda Z:np.exp(PI*(np.diag(Z)[:,None]+np.diag(Z)[None]-2*Z)); a.append(second(d(Z2))); b.append(abs(second(d(Z))-a[-1]))
    show('(a) wide contacts, up to %.2f of their share of the rim'%fill,a); print('      largest change between 24 and 36 terms %.0e'%max(b))
for depth in (.02,.1,1.):
    a=[]
    for _ in range(4000):
        n=rng.integers(4,7); z=np.sqrt(1-depth*rng.random(n))*np.exp(2j*PI*rng.random(n)); P=np.abs(z[:,None]-z[None])*np.abs(1-z[:,None]*z[None].conj()); a.append(second(P))
    show('(b) point contacts inside, 1-r^2 up to %.2f'%depth,a)
for r in (.1,.3,.6):
    a=[]; k=np.arange(1,400)
    for _ in range(1500):
        n=rng.integers(4,7); x=rng.uniform(0,2*PI,n); D=x[:,None]-x[None]; q=r**(2*k); G=-np.log(np.abs(2*np.sin(D/2))+np.eye(n))/PI+(np.cos(D[...,None]*k)*(2*q/(1-q)/k)).sum(-1)/PI; a.append(second(np.exp(-2*PI*G)))
    show('(c) round hole of radius %.1f, rim contacts'%r,a)
for s in (1.05,1.2):
    for err in (1e-3,1e-2):
        a=[]
        for _ in range(4000):
            n=5; x=np.sort(rng.uniform(0,2*PI,n)); D=np.abs(2*np.sin((x[:,None]-x[None])/2))+np.eye(n); d=2*np.log(D)/PI/s+2; d=d-d.min()*0; E=rng.normal(size=(n,n)); E=(E+E.T)/2**.5; a.append(second(np.exp(PI*(d+err*E))))
        show('(d) even sheet %.2f, errors of %.3f/m in each d'%(s,err),a)
