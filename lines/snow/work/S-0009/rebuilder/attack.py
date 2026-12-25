"""Directed and random sheets. usage: attack.py seed count [control]   control: part of the rim gets sigma < 1"""
import sys, time, collections
from many import *
def shape(k):
    return {'disc':lambda:disc(8),'triangle':lambda:triangle(14),'L':lambda:rect(14,14,keep=lambda x,y: not(x>.5 and y>.5)),
            'strip':lambda:rect(28,7,4,1),'square':lambda:rect(12,12)}[k]()
def contacts(rng,rim,n,how):
    N=len(rim); i=rng.integers(N)
    if how=='neighbours': j=(i+np.arange(n))%N
    elif how=='two groups': a=n//2; g=rng.integers(n-a+3,N-a-3); j=np.r_[i+np.arange(a),i+g+np.arange(n-a)]%N
    elif how=='even': j=(i+np.round(np.arange(n)*N/n).astype(int))%N
    else: j=rng.choice(N,n,False)
    return rim[np.sort(j)]
kinds=['spots at contacts','sectors','needles','rim layer','two values','walls','one cell','many values']
def pattern(s,kind,rng):
    """f in [0,1] per cell; sigma = C^f"""
    c,P,T=s.cen,s.P0,s.T0; rim=rim_nodes(P,T); size=np.ptp(P,0).max(); nc=s.nc; D=lambda p: np.hypot(*(c-p).T)/size
    onrim=np.isin(T,rim).any(1); f=np.zeros(nc)
    def needle():
        a=P[rng.choice(rim)] if rng.random()<.6 else c[rng.integers(nc)]; b=c[rng.integers(nc)]
        t=np.linspace(0,1,400)[:,None]; q=a+(b-a)*t; return np.hypot(*(c[None]-q[:,None]).transpose(2,0,1)).argmin(1)
    if kind=='spots at contacts':
        for i in rng.choice(s.c,rng.integers(1,s.n+1),False): f[np.isin(T,[i]).any(1)|(D(P[i])<rng.choice([0,.06,.15]))]=1
    elif kind=='sectors':                                         # jumps that end on the rim, also between contacts
        r=list(rim); k=np.sort([r.index(i) for i in s.c]); o=P[rng.choice(rim)] if rng.random()<.5 else c[rng.integers(nc)]
        e=np.sort(rng.choice(len(rim),2*rng.integers(1,4),False)); near=np.array([np.hypot(*(P[rim]-x).T).argmin() for x in c]); f=(np.searchsorted(e,near)%2)*1.
    elif kind=='needles':
        for _ in range(rng.integers(1,6)): f[needle()]=1
    elif kind=='walls':
        f[:]=1
        for _ in range(rng.integers(1,6)): f[needle()]=0
    elif kind=='rim layer':
        a=(rng.integers(len(rim))+np.arange(rng.integers(2,len(rim)+1)))%len(rim); f[np.isin(T,rim[a]).any(1)]=1
        if rng.random()<.4: f=1-f
    elif kind=='two values': f=(rng.random(nc)<rng.choice([.03,.2,.5,.8,.97]))*1.
    elif kind=='one cell': f[rng.choice(np.flatnonzero(onrim)) if rng.random()<.5 else rng.integers(nc)]=1
    else: f=rng.random(nc)**rng.choice([1,3,8])
    return f
def case(rng,q,control=False):
    k=['disc','triangle','L','strip','square'][q%5]; kind=kinds[q%8]; C=[1.01,1.1,2,10,100,1e4,1e6][q%7]
    how=['neighbours','two groups','even','anywhere'][(q//8)%4]; n=int(rng.integers(5,13)); P,T=shape(k); rim=rim_nodes(P,T)
    c=contacts(rng,rim,n,how); a=dict(extra=[node(P,.5,.5)] if k=='L' else []); s=Many(P,T,c,**a); sg=C**pattern(s,kind,rng)
    if control:
        j=(rng.integers(len(rim))+np.arange(rng.integers(3,len(rim))))%len(rim); sg[np.isin(T,rim[j]).any(1)]=1/min(C,4)   # 1/C itself overflowed P at C=1e4 and more
    return s,sg,(k,kind,C,how,n),a
def confirm(s,sg,a):
    """rule, points 3 and 4"""
    o=[]
    for kw in (dict(slope=.25,hmax=.07),dict(rot=2)):
        t=Many(s.P0,s.T0,s.c,**a,**kw); r=test(t,sg); o.append((r['verdict'],r['lam'],r['err']))
    return o
if __name__=='__main__':
    seed,N=int(sys.argv[1]),int(sys.argv[2]); ctl=len(sys.argv)>3; rng=np.random.default_rng(seed); t0=time.time(); st=collections.defaultdict(list)
    for q in range(seed*N,seed*N+N):
        s,sg,lab,a=case(rng,q,ctl); r=test(s,sg)
        if r['verdict']!='holds' and not ctl: print(r['verdict'],*lab,'lam2 %.2e err %.1e floor %.1e'%(r['lam'],r['err'],r['floor']),flush=True)
        if r['verdict']=='POSITIVE' and not ctl: print('   confirm:',confirm(s,sg,a),flush=True)
        for g in ('all',lab[0],lab[1],'contrast %g'%lab[2],lab[3],'n %d'%lab[4]): st[g].append((r['lam'],r['err'],r['verdict']))
    print('seed',seed,'control' if ctl else '','%.0fs'%(time.time()-t0))
    for g,x in st.items():
        v=[y[2] for y in x]; h=[-y[0] for y in x if y[2]=='holds']
        print('%-20s cases %3d holds %3d unresolved %3d POSITIVE %3d | smallest resolved -lam2 %.1e, largest err %.1e'%(g,len(x),v.count('holds'),v.count('unresolved'),v.count('POSITIVE'),min(h or [np.nan]),max(y[1] for y in x)))
