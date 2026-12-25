"""One part, visible thing looked at every tau: is a wrong sign of S_tau real? relative size, 80 digits."""
import mpmath as mp, numpy as np
mp.mp.dps=80
def S(g,R,G,p,r,tau):
    a=G*(1-p);b=G*p;up=R*r;dn=R*(1-r); Q=mp.matrix([[-up-b,up,b,0],[dn,-dn-b-g,g,b],[a,g,-up-a-g,up],[0,a,dn,-dn-a]]); P=mp.expm(tau*Q); M=Q.T
    for j in range(4): M[3,j]=1
    pi=mp.lu_solve(M,mp.matrix([0,0,0,1])); B0,C0,C1,B1=P[0:2,0:2],P[0:2,2:4],P[2:4,0:2],P[2:4,2:4]; o=mp.ones(2,1); p0=mp.matrix([[pi[0],pi[1]]]);p1=mp.matrix([[pi[2],pi[3]]])
    x=(p1*B1*C1*B0*o)[0];y=(p0*B0*C0*B1*o)[0]; Z=(p1*C1*o)[0]; m=(p1*B1*C1*o)[0]*(p0*B0*C0*o)[0]/Z
    return x-y,(abs(x-m)+abs(y-m))
rg=np.random.default_rng(3); bad=[]
for _ in range(3000):
    g,R,G=[mp.mpf(10)**rg.uniform(-1.5,1.5) for _ in range(3)]; p,r=[mp.mpf(z) for z in rg.uniform(.02,.98,2)]; tau=mp.mpf(10)**rg.uniform(-2,1); s,c=S(g,R,G,p,r,tau)
    if s*(p-r)<0: bad.append((float(abs(s)),float(abs(s)/c),[float(mp.nstr(v,4)) for v in (g,R,G,p,r,tau)]))
bad.sort(key=lambda b:-b[0]); print('wrong sign:',len(bad),'of 3000; largest |S| (abs, relative, [g,R,G,p,r,tau]):'); [print('  ',b) for b in bad[:4]]
bad.sort(key=lambda b:-b[1]); print('largest relative:'); [print('  ',b) for b in bad[:3]]
