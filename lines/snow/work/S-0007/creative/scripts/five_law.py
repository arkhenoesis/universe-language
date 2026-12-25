# (1) Exact law near the even sheet, 5 contacts x_1<..<x_5 on the edge of the half plane. For the quartet without contact k let
#     s_k = d(ln v_k) * H_k / (product of its four sides), H = binary entropy of its cross ratio. Claim: s_k = m * |z-x_k|^2 with the same m for all k.
#     So for any three contacts i,j,k: sqrt(s_i)|x_j-x_k| , sqrt(s_j)|x_i-x_k| , sqrt(s_k)|x_i-x_j| are sides of a triangle, and z can be read off.
# (2) six contacts: positive matrix S is not enough. (3) signed sum of the 15 pairings at balance is zero.
import numpy as np, itertools
from five_contacts import w
r=np.random.default_rng(20261225);err=0;tri=9;loc=0
def h(x,k):
    a,b,c,d=[x[i] for i in range(5) if i!=k];X=(b-a)*(d-c)/((c-a)*(d-b));Y=1-X
    return -(X*np.log(X)+Y*np.log(Y))/((b-a)*(c-b)*(d-c)*(d-a))
for _ in range(20000):
    x=np.sort(r.normal(0,1,5))
    if np.diff(x).min()<.02:continue
    z=np.array([r.normal(0,1.5)+1j*np.exp(r.normal(-.5,1))]);s=np.array([h(x,k) for k in range(5)])*w(x,z)[:,0]
    m=s/abs(z[0]-x)**2;err=max(err,np.ptp(m)/m.mean())
    i,j,k=r.choice(5,3,replace=False);t=sorted([np.sqrt(s[i])*abs(x[j]-x[k]),np.sqrt(s[j])*abs(x[i]-x[k]),np.sqrt(s[k])*abs(x[i]-x[j])]);tri=min(tri,(t[0]+t[1]-t[2])/t[2])
    A=np.c_[np.ones(5),-2*x,x*x];q=np.linalg.lstsq(A,s,rcond=None)[0]      # s = m|z|^2 - 2 m Re z x + m x^2
    zz=q[1]/q[2]+1j*np.sqrt(max(q[0]/q[2]-(q[1]/q[2])**2,0));loc=max(loc,abs(zz-z[0])/(1+abs(z[0])))
print("same m for all five: largest relative spread %.1e ; triangle slack, least %.1e ; spot found again, worst error %.1e"%(err,tri,loc))
S=np.diag([1.,3.,1.]);R=np.diag([1.,-2.,1.]);z=r.normal(0,2,100000)+1j*r.exponential(2,100000);p=abs(z)**4-2*abs(z)**2+1
print("six contacts: S=diag(1,3,1) is positive, but the test function (|z|^2-1)^2 (least value seen %.1e) gives %.0f < 0 : not a table of better spots"%(p.min(),(R*S).sum()))
def pf(M):
    if len(M)==0:return 1.
    t=0
    for j in range(1,len(M)):
        k=[i for i in range(1,len(M)) if i!=j];t+=(-1)**(j-1)*M[0,j]*pf(M[np.ix_(k,k)])
    return t
x=np.sort(r.normal(size=6));M=x[None]-x[:,None];T=np.triu(M)-np.triu(M).T
def size(M):
    return 1. if len(M)==0 else sum(abs(M[0,j])*size(M[np.ix_([i for i in range(1,len(M)) if i!=j],[i for i in range(1,len(M)) if i!=j])]) for j in range(1,len(M)))
print("15 pairings of six points, sign = parity of the crossings: sum %.1e, sum without signs %.3f"%(pf(T),size(T)))
