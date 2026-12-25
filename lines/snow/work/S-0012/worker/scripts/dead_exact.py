# Dead time D, rule READING ORDER, without simulation. Joined stay at 1 = from "1 has lasted D" to "0 has lasted D".
#   R1(z) = [z - B1 - U I0(z) D ]^-1, I0(z) = int_0^D e^((B0-z)t) dt : at 1, any row of short stays at 0 allowed.
#   F10(z,y) = mean of e^(-z o - y s) for a stay o at 1 and the next stay s at 0; F01 the same for s first, then o.
# A lower bound of the arrow (nats per jump) from the best function e^(-z o - y s): (F10-F01)^2 / (2 variance).
from bit import *
from scipy.linalg import expm,solve
r=np.random.default_rng(21);I=np.eye(2);G=np.geomspace(.03,30,13)
def low(m,D,sgn=False):
    U,Dn=np.diag(m.u),np.diag(m.d);rt=1/m.F/2;D=D*rt;K=lambda B,z:np.linalg.solve(B-z*I,expm((B-z*I)*D)-I) if D>0 else 0*I
    R1=lambda z:np.linalg.inv(z*I-m.B1-U@K(m.B0,z)@Dn);R0=lambda z:np.linalg.inv(z*I-m.B0-Dn@K(m.B1,z)@U);e1,e0=expm(m.B1*D),expm(m.B0*D);a,b=e1@U,e0@Dn    # a: 0->1 detected, b: 1->0 detected
    P=a@R0(0)@b@R1(0);w,V=np.linalg.eig(P);s1=V[:,np.argmax(w.real)].real;s1/=s1.sum();s0=b@R1(0)@s1;Z=G/rt;L=np.r_[Z,2*Z];r1=[R1(z) for z in L];r0=[R0(z) for z in L];n=len(Z)
    X=[b@q@s1 for q in r1];Y=[a.sum(0)@q for q in r0];X2=[a@q@s0 for q in r0];Y2=[b.sum(0)@q for q in r1]
    f=lambda i,j:Y[j]@X[i];g=lambda i,j:Y2[i]@X2[j];best=0;D0=0
    for i in range(n):
        for j in range(n):
            d=f(i,j)-g(i,j);v=.5*(f(i+n,j+n)-f(i,j)**2+g(i+n,j+n)-g(i,j)**2);h=d*d/(2*v)
            if h>best:best,D0=h,d
    return (best,D0) if sgn else best
q=lambda v:" ".join("%.1e"%z for z in np.quantile(v,[.5,.9,.99,1]))
B=[M(*make(r,True)) for _ in range(400)];E=[]
while len(E)<400:
    m=M(*make(r))
    if m.heat>.1:E.append(m)
eq=[]
while len(eq)<400:
    u,d,k=make(r);m=M(u,u.prod()/u*np.exp(r.normal())/u.mean(),k)
    if m.heat>.1:eq.append(m)
raw=np.array([arrow_pair(m) for m in E]);l0=np.array([low(m,0) for m in E]);print("driven, no dead time: bound / true arrow of pairs, 10 50 90 percent:",np.round(np.quantile(l0/raw,[.1,.5,.9]),2))
for D in(.02,.05,.1,.2,.5,1.):
    b=np.array([low(m,D) for m in B]);h=np.array([low(m,D) for m in eq]);e=np.array([low(m,D) for m in E]);print("dead time %.2f mean stays | false arrow in balance (50 90 99 100 %%): %s | invented in blind engines: %s | driven, arrow left (10 50 90 %%): %s"%(D,q(b),q(h)," ".join("%.4f"%v for v in np.quantile(e/l0,[.1,.5,.9]))),flush=True)
def safe(v,D):
    try:
        m=mk(v)
        return low(m,D) if abs(m.p.sum()-1)<1e-9 and m.p.min()>1e-7 else 0.
    except np.linalg.LinAlgError:return 0.
print('control, balance without dead time: %.1e'%max(low(m,0) for m in B))
# worst false arrow in balance: climb
from scipy.optimize import minimize
def mk(v,D=None):v=3*np.tanh(v/3);u,d,k=np.exp(v[:2]),np.exp(v[2:4]),np.exp(np.r_[v[4:7],0]).reshape(2,2);k[1,1]=k[0,1]*k[1,0]*u[0]*d[1]/(k[0,0]*u[1]*d[0]);return M(u,d,k)
for D in(.2,1.):
    best=(0,0)
    for _ in range(4):
        z=minimize(lambda v:-np.log(safe(v,D)+1e-30),r.normal(0,1.5,7),method="Nelder-Mead",options=dict(maxiter=150));best=max(best,(np.exp(-z.fun),tuple(z.x)))
    m=mk(np.array(best[1]));print("climb, dead time %.1f: largest false arrow in balance %.1e, jumps to be fooled at 3 errors %.0f | u %s d %s k %s"%(D,best[0],18/best[0],m.u.round(3),m.d.round(3),m.k.round(3).tolist()),flush=True)
