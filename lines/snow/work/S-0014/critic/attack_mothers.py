# Critic's attack on S-0014. Invented catalogues only (branching process in space and time).
# How often does a simple rule find the true mother, what is left of T, and which rules or gaps fake a T?
# T is the worker's own score (toy_kink.score), rescaled to 4,000 children.
import sys,os,time,numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','worker'))
from toy_kink import kink,score
DAYS,L,K,A=3000.,600.,.27,1.1      # K: mean number of children of a quake of size 3 (my assumption); great quakes get 20 times more, about 500 each
def cat(seed,mem,big=0):
    r=np.random.default_rng(seed); n=r.poisson(7000); c=r.random((60,2))*L
    P=dict(t=r.random(n)*DAYS,m=3+r.exponential(1/2.4,n),par=np.full(n,-1)); xy=c[r.integers(60,size=n)]+r.normal(0,15,(n,2))
    if big: P['t'][:big]=r.random(big)*DAYS; P['m'][:big]=7.2     # a few great quakes
    P['m']=np.minimum(P['m'],7.5); T,M,X,Q=[P['t']],[P['m']],[xy],[P['par']]; off=0
    while len(T[-1]):
        t,m,x=T[-1],M[-1],X[-1]; k=r.poisson(K*np.exp(A*(m-3))*np.where(m>=7,20,1)); i=np.repeat(np.arange(len(t)),k); s=len(i)
        cc=10**(-3.91+.33*m[i]); p=1.1; u=r.random(s); dt=cc*((1-u*(1-(1+1000/cc)**(1-p)))**(1/(1-p))-1)
        d=.3*np.exp(1.1*(m[i]-3)); R=np.sqrt(d*((1-r.random(s))**(-1/.6)-1)); a=r.random(s)*2*np.pi
        mm=np.minimum(kink(r,m[i]) if mem else 3+r.exponential(1/2.4,s),7.5)
        q=t[i]+dt<DAYS; T.append((t[i]+dt)[q]); M.append(mm[q]); X.append((x[i]+np.c_[R*np.cos(a),R*np.sin(a)])[q]); Q.append((i+off)[q]); off+=len(t)
    t,m,x,q=map(np.concatenate,(T,M,X,Q)); o=np.argsort(t); inv=np.empty(len(o),int); inv[o]=np.arange(len(o))
    q=q[o]; return t[o],m[o]+r.normal(0,.1,len(o)),x[o]+r.normal(0,1.5,(len(o),2)),np.where(q>=0,inv[q],-1),r
def hide(t,m,x,q,r):               # quakes missed after ANY earlier quake near by (same formula as the worker's toy)
    keep=np.ones(len(t),bool); B=np.where(m>4.5)[0]
    for j in range(len(t)):
        b=B[(B<j)&(t[B]>t[j]-30)]; b=b[((x[b]-x[j])**2).sum(1)<100**2]
        if len(b): keep[j]=r.random()<1/(1+np.exp(-(m[j]-(m[b]-4.5-.75*np.log10(t[j]-t[b]+1e-5)).max())/.1))
    new=np.cumsum(keep)-1; qq=np.where((q>=0)&keep[q],new[q],-1); return t[keep],m[keep],x[keep],qq[keep],r
def pairs(t,m,x,q,rule,quiet=0):
    out=[]; lo=np.searchsorted(t,t-10); hi=np.searchsorted(t,t+3); W3=np.searchsorted(t,t-3); big=np.where(m>=6)[0]
    late=np.zeros(len(t),bool)
    if quiet:
        for b in big: late|=(t>t[b])&(t<t[b]+quiet)&(((x-x[b])**2).sum(1)<100**2)
    if rule=='nearest':            # mother = the nearest earlier quake of any size, 3 days, 10 km
        for j in range(len(t)):
            if m[j]<3.1 or late[j]: continue
            s=np.arange(W3[j],j); d=((x[s]-x[j])**2).sum(1); g=(d<100)&(t[j]-t[s]>2/1440); s,d=s[g],d[g]
            if len(s):
                i=s[np.argmin((t[j]-t[s])*(d+2))]
                if 3.5<=m[i]<5: out.append((i,j))
    else:                          # mother = no larger quake before (10 days, 20 km); all quakes in 3 days, 10 km are children
        for i in np.where((m>=3.5)&(m<5)&~late)[0]:
            s=np.arange(lo[i],hi[i]); d=((x[s]-x[i])**2).sum(1)
            if (m[s][(s<i)&(d<400)]>m[i]).any(): continue
            s2=s[(s>i)&(d<100)&(t[s]-t[i]>2/1440)&(m[s]>=3.1)]
            if rule=='largest' and (m[s2]>m[i]).any(): continue      # 'main shock' = the largest of its family
            out+= [(i,j) for j in s2]
    o=np.array(out); return o[:,0],o[:,1]
W=[('one slope','nearest',0,0,0,0),('published bend','nearest',1,0,0,0),('one slope','first',0,0,0,0),('published bend','first',1,0,0,0),
   ('one slope','largest',0,0,0,0),
   ('one slope, quakes missed after great ones','nearest',0,6,1,0),('the same, 30 days after size 6 left out','nearest',0,6,1,30)]
print('world, rule for the mother | children | true mother right | T for 4,000 children: mean +- scatter')
for name,rule,mem,big,hid,quiet in W:
    a=[]; t0=time.time()
    for s in range(12):
        C=cat(s,mem,big); C=hide(*C) if hid else C; t,m,x,q,r=C; i,j=pairs(t,m,x,q,rule,quiet)
        z=score(m[j]-3.1,m[i]-3.1,r); a.append((len(j),(q[j]==i).mean(),z[0]*np.sqrt(4000/len(j)),len(t)))
    a=np.array(a); print('%-42s %-8s | %5.0f of %6.0f | %3.0f%% | %5.1f +- %.1f'%(name,rule,a[:,0].mean(),a[:,3].mean(),100*a[:,1].mean(),a[:,2].mean(),a[:,2].std()),flush=True)
