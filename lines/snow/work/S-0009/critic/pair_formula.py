# Critic 2. Two checks. A: K <=> C has no negative eigenvalue, for every pair a,b (40 digits near the border).
# B: first order near an even sheet: v'(dL)v = -(8/pi) * integral h y^2 |F|^2, F = sum v_i/(z-x_i), v with moments 0,1,2 zero.
import numpy as np, mpmath as mp
from itertools import combinations
r=np.random.default_rng(11)
def C(L,a,b,sq=np.sqrt):
    q=[k for k in range(len(L)) if k not in(a,b)]
    return np.array([[ (L[a,k]*L[b,l]+L[b,k]*L[a,l]-L[a,b]*L[k,l])/(2*sq(L[a,k]*L[b,k]*L[a,l]*L[b,l])) for l in q] for k in q]),q
def inert(M,t=1e-10):
    e=np.linalg.eigvalsh(M);s=np.abs(e).max();return (e>t*s).sum(),np.abs(e).min()/s
tot=bad=skip=hold=0; free=0
for _ in range(6000):
    n=r.integers(4,10);x=r.normal(size=(n,r.integers(1,n)));D=((x[:,None]-x[None])**2).sum(-1)
    z=r.normal(size=(n,n));D=D*np.exp(r.choice([0.02,.1,.4])*r.uniform()*(z+z.T));u=np.exp(r.normal(size=n));D=D*np.outer(u,u);np.fill_diagonal(D,0)
    p,g=inert(D)
    if g<1e-8: skip+=1;continue
    K=p==1;hold+=K
    for a,b in combinations(range(n),2):
        c,_q=C(D,a,b);e=np.linalg.eigvalsh(c)[0];tot+=1;bad+=K!=(e>=0)
print("A: tables with K",hold,"skipped at the border",skip,"pairs tested",tot,"disagree",bad)
# ring of five resistors
R=[.3,.3,30,30,.3];S=sum(R);d=np.zeros((5,5))
for i,j in combinations(range(5),2):
    s=sum(R[i:j]);d[i,j]=d[j,i]=s*(S-s)/S
for m in(1.0,1/0.951,1/0.95):
    pass
M=np.array([[mp.exp(mp.pi*mp.mpf(float(v))) if v else mp.mpf(0) for v in w] for w in d],dtype=object)
mp.mp.dps=50
for a,b in((2,4),(0,1)):
    c,q=C(M,a,b,mp.sqrt);e=mp.eigsy(mp.matrix(c.tolist()),eigvals_only=True)
    print("ring, infinity",a+1,"corner",b+1,"angles",[(q[i]+1,q[j]+1,float(mp.degrees(mp.acos(c[i,j])))) for i,j in combinations(range(3),2)],"least eigenvalue",mp.nstr(min(e),6))
# B
from scipy.linalg import null_space
from numpy.polynomial.legendre import leggauss
g,w=leggauss(160)
def quad(f):       # disc polar -> half plane by Cayley map
    s=0
    rr=(g+1)/2;wr=w/2;th=np.linspace(0,2*np.pi,2048,endpoint=False)+.00077
    for a,b in zip(rr,wr):
        W=a*np.exp(1j*th);Z=1j*(1+W)/(1-W);J=np.abs(2/(1-W)**2)**2
        s+=b*a*(f(Z,a)*J).mean()*2*np.pi
    return s
hs=[lambda a:np.where(a<.45,-1.,.3),lambda a:np.cos(5*a),lambda a:a-.6]
for t in range(3):
    x=np.sort(r.uniform(-2,2,6));N=null_space(np.vander(x,3).T);v=N@r.normal(size=N.shape[1]);h0=hs[t]
    h=lambda a:h0(a)*(1-a*a)**0
    L=(x[:,None]-x[None])**2;dL=np.zeros((6,6))
    for i,j in combinations(range(6),2):
        dL[i,j]=dL[j,i]=-(1/np.pi)*quad(lambda Z,a:h(a)*(x[i]-x[j])**4/abs((Z-x[i])*(Z-x[j]))**2) 
    right=-(8/np.pi)*quad(lambda Z,a:h(a)*Z.imag**2*abs((v/(Z[:,None]-x)).sum(1))**2)
    print("B: left",v@dL@v,"right",right)
