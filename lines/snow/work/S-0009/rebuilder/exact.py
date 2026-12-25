"""Closed formulas, no mesh, many digits. Statement: P has one positive eigenvalue when sigma >= 1."""
import numpy as np, mpmath as mp, sys, time
mp.mp.dps=60
def spec(P):
    """scale to row sums 1, eigenvalues in falling order"""
    n=P.rows; d=[mp.mpf(1)]*n
    for _ in range(60):
        r=[sum(P[i,j]*d[j] for j in range(n)) for i in range(n)]; d=[mp.sqrt(d[i]/r[i]) for i in range(n)]
    Q=mp.matrix(n,n)
    for i in range(n):
        for j in range(n): Q[i,j]=P[i,j]*d[i]*d[j]
    return sorted(mp.eigsy(Q,eigvals_only=True),reverse=True)
def build(n,G):
    P=mp.matrix(n,n)
    for i in range(n):
        for j in range(i): P[i,j]=P[j,i]=mp.exp(-2*mp.pi*G(i,j))
    return P
def cut(X,a,b):
    """half plane, sigma a for x<0 and b for x>0"""
    X=[mp.mpf(x) for x in X]; a,b=mp.mpf(a),mp.mpf(b)
    def G(i,j):
        x,y=X[i],X[j]
        if x*y>0:
            s,o=(b,a) if x>0 else (a,b); k=(s-o)/(s+o); return -(mp.log(abs(x-y))+k*mp.log(abs(x+y)))/(mp.pi*s)
        return -2*mp.log(abs(x-y))/(mp.pi*(a+b))
    return build(len(X),G)
def rings(t,r,s):
    """disc, layers from the centre outwards with outer radii r (last 1)"""
    s=[mp.mpf(x) for x in s]; r=[mp.mpf(x) for x in r]; h=[]; N=1
    while True:
        Y=s[0]
        for j in range(1,len(s)):
            c=(s[j]-Y)/(s[j]+Y)*(r[j-1]/r[j])**(2*N); Y=s[j]*(1-c)/(1+c)
        x=(s[-1]/Y-1)/N; h.append(x); N+=1
        if (len(s)==1) or r[-2]**(2*N)<mp.mpf(10)**(-mp.mp.dps) or N>4000: break
    def G(i,j):
        a=mp.mpf(t[i])-mp.mpf(t[j]); c=mp.cos(a); u,v=mp.mpf(1),c; S=mp.mpf(0)
        for x in h: S+=x*v; u,v=v,2*c*v-u
        return (-mp.log(2*abs(mp.sin(a/2)))+S)/(mp.pi*s[-1])
    return build(len(t),G)
def pts(rng,n):
    k=rng.integers(5)
    if k==0: return rng.normal(size=n)
    if k==1: return rng.choice([-1,1],n)*10**rng.uniform(-3,3,n)
    if k==2: return 10**rng.uniform(-2,2,n)*rng.choice([-1,1])
    if k==3: return rng.choice(rng.normal(size=3),n)+10**rng.uniform(-3,-1)*rng.normal(size=n)
    return 1+10**rng.uniform(-3,0)*np.arange(n)*rng.choice([-1,1])+rng.uniform(-3,3)
if __name__=='__main__':
    seed,N=int(sys.argv[1]),int(sys.argv[2]); rng=np.random.default_rng(seed); t0=time.time()
    tests=dict(cut={},rings={})
    for name in ('cut','rings'):
        for low in (False,True):
            pos=unres=0; L=[]; ps=[]
            for q in range(N if not low else N//5):
                n=int(rng.integers(4,13)); C=1+10**rng.uniform(-3,6)
                if name=='cut':
                    X=pts(rng,n); s=[1,C] if rng.random()<.6 else [1+10**rng.uniform(-3,2),1]
                    if low: s=[s[0],1/C]
                    f=lambda: cut(X,*s)
                else:
                    k=int(rng.integers(2,6)); r=list(np.sort(rng.uniform(.05,.97,k-1)))+[1]; s=C**rng.random(k); s[rng.integers(k)]=1
                    if low: s[-1]=1/C
                    X=np.sort(rng.random(n))*6.28 if rng.random()<.5 else np.arange(n)*2*np.pi/n
                    f=lambda: rings(X,r,s)
                e=spec(f()); p=e[1]>mp.mpf(10)**-50
                if p:
                    mp.mp.dps=100; e=spec(f()); p=e[1]>mp.mpf(10)**-50; mp.mp.dps=60
                unres+=abs(e[1])<mp.mpf(10)**-50; pos+=p; L.append(float(e[1]))
                if p: ps.append((float(e[1]),n,list(np.round(np.sort(X),4)),[float(x) for x in s]))
            a=np.array(L); print(name,'sigma<1 used' if low else 'sigma>=1',': cases',len(a),'positive lam2',pos,'unresolved (below 1e-50)',unres,'| lam2 closest to 0 %.1e, median %.1e, largest %.1e | %.0fs'%(a[abs(a).argmin()],np.median(a),a.max(),time.time()-t0),flush=True)
            for x in sorted(ps,reverse=True)[:0 if low else 4]: print('   ',x)
