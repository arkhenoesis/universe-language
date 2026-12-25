# 1. Slope of L when the conductivity rises a little at one inner point z of a plain sheet. Move z to the middle of the unit disc.
#    Claim: slope has the sign of  P(ac^2+bd^2) - U(ab^2+cd^2) - V(bc^2+da^2) = 4 U V sinA sinB > 0 , U=ab*cd, V=bc*da, P=ac*bd.
# 2. Is L monotone in every single conductance for ANY flat network (not only near a plain sheet)?
import numpy as np, itertools
r=np.random.default_rng(20261225);w=0;m=9
for _ in range(200000):
    t=np.sort(r.uniform(0,2*np.pi,4));z=np.exp(1j*t);d=abs(z[:,None]-z[None]);a,b,c,e=range(4)
    U,V,P=d[a,b]*d[c,e],d[b,c]*d[e,a],d[a,c]*d[b,e]
    lhs=P*(d[a,c]**2+d[b,e]**2)-U*(d[a,b]**2+d[c,e]**2)-V*(d[b,c]**2+d[e,a]**2)
    ang=lambda p,q,s:abs(np.angle((z[p]-z[q])/(z[s]-z[q])))
    w=max(w,abs(lhs-4*U*V*np.sin(ang(e,a,b))*np.sin(ang(a,b,c))));m=min(m,lhs)
print("identity: largest error %.1e, least value %.1e (200000 random quartets)"%(w,m))
def L4(W,C):
    K=np.diag(W.sum(1))-W;G=np.linalg.pinv(K)[np.ix_(C,C)];g=np.diag(G);D=g[:,None]+g[None]-2*G
    x=(D[0,2]+D[1,3]-D[0,1]-D[2,3]);y=(D[0,2]+D[1,3]-D[1,2]-D[0,3])
    if min(x,y)<1e-9:return None
    lo,hi=1e-9,1e9
    for _ in range(90):
        q=(lo*hi)**.5
        if np.exp(-q*x)+np.exp(-q*y)>1:lo=q
        else:hi=q
    return lo
def grid(k):
    I=np.arange(k*k).reshape(k,k);return list(zip(I[:,:-1].ravel(),I[:,1:].ravel()))+list(zip(I[:-1].ravel(),I[1:].ravel()))
for spread in(.3,1,3):
    bad=tot=0;ex=None;worst=0
    for _ in range(300):
        k=int(r.integers(3,6));E=grid(k);g=np.exp(r.uniform(-spread,spread,len(E)));W=np.zeros((k*k,k*k))
        for (i,j),v in zip(E,g):W[i,j]=W[j,i]=v
        rim=[i for i in range(k)]+[k*i+k-1 for i in range(1,k)]+[k*k-1-i for i in range(1,k)]+[k*(k-1-i) for i in range(1,k-1)]
        C=[rim[i] for i in sorted(r.choice(len(rim),4,replace=False))];l0=L4(W,C)
        if l0 is None:continue
        for i,j in E:
            X=W.copy();X[i,j]=X[j,i]=W[i,j]*1.05;l1=L4(X,C);tot+=1
            if l1 is not None and l1<l0*(1-1e-7):bad+=1;worst=max(worst,1-l1/l0)
    print("flat networks, ln g uniform +-%g: single conductance +5%% lowers L in %d of %d cases, worst %.4f"%(spread,bad,tot,worst))
