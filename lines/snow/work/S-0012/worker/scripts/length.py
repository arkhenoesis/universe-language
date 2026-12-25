# Part 1: how many jumps until the arrow of one hidden bit stands out by 3 errors
from bit import *
r=np.random.default_rng(1)
w=0
for _ in range(300):
    m=M(*make(r));s,ws,t,wt,a,b=pair(m,60);l=np.sort(-np.linalg.eigvals(m.B1).real);u=np.sort(-np.linalg.eigvals(m.B0).real);ph=lambda v,z:(v[0]*np.exp(-v[0]*z)-v[1]*np.exp(-v[1]*z))/(v[0]-v[1])
    w=max(w,np.abs(b-a+m.J/m.F*m.dp*np.outer(ph(l,s),ph(u,t))).max()/a.max())
print("pair law by hand: f(0 then 1) - f(1 then 0) = -(J/F)(u0d0-u1d1) phi1(s) phi0(t): 300 machines, largest error / largest density %.1e"%w)
print("balanced machines: largest arrow of a pair %.1e"%max(arrow_pair(M(*make(r,True))) for _ in range(200)))
R=[]
for _ in range(3000):
    m=M(*make(r));R.append((m.heat,abs(m.rel),arrow_pair(m),abs(m.J/m.F)))
R=np.array(R);n3=18/R[:,2];q=lambda v:" ".join("%.3g"%z for z in np.quantile(v,[.1,.25,.5,.75,.9]))
print("3000 random machines (10 25 50 75 90 percent): heat per jump",q(R[:,0]),"| jumps needed, n = 18/arrow:",q(n3))
c=n3*R[:,0]*R[:,1]**2;print("  n x heat x (relative difference of products)^2:",q(c),"| arrow / heat:",q(R[:,2]/R[:,0]))
for lo,hi in((.003,.01),(.03,.1),(.3,1),(1,3)):
    for a,b in((.1,.3),(.7,1.5)):
        i=(R[:,0]>lo)&(R[:,0]<hi)&(R[:,1]>a)&(R[:,1]<b);print("  heat %.3f to %.2f, product difference %.1f to %.1f: %4d machines, jumps needed"%(lo,hi,a,b,i.sum()),q(n3[i]))
print("whole record against pairs, and is n = 18/arrow right? 12 machines, 300 records of 1500 jumps each")
for _ in range(12):
    while True:
        m=M(*make(r));a=arrow_pair(m)
        if a>2e-3:break
    T=simulate(m,300,1500,r)
    def like(T,x0):                                                    # log chance of the rows of stays, first level x0
        v=np.outer(m.u*m.p0 if x0 else m.d*m.p1,np.ones(T.shape[1]));L=np.zeros(T.shape[1]);x=x0
        for z in T:
            B,o=(m.B1,m.d) if x else (m.B0,m.u);v=np.einsum("cij,jc->ic",ex(B,z),v)*o[:,None];n=v.sum(0);v/=n;L+=np.log(n);x^=1
        return L
    G=like(T,1)-like(T[::-1],0);                                        # 1500 stays: first at 1, last at 0; read backwards it starts at 0
    P=[];w=lambda s,t:np.log(np.einsum("i,cij,j,cjk,k->c",m.u,ex(m.B0,t),m.d,ex(m.B1,s),m.u*m.p0)/np.einsum("i,cij,j,cjk,k->c",m.d,ex(m.B1,s),m.u,ex(m.B0,t),m.d*m.p1))
    for j in range(1499):P.append(w(T[j],T[j+1]) if j%2==0 else -w(T[j+1],T[j]))
    P=np.array(P).sum(0);print("  heat %.3f arrow of pairs %.4f, whole record %.4f | errors at 1500 jumps: by formula sqrt(n arrow/2) %.2f, pairs measured %.2f, whole record %.2f"%(m.heat,a,G.mean()/1500,np.sqrt(1500*a/2),P.mean()/P.std(),G.mean()/G.std()),flush=True)
