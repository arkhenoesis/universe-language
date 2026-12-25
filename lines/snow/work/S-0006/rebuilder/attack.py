"""Many different uneven sheets. usage: attack.py seed count"""
import numpy as np, sys, time, collections
from sheet import *
seed,N=int(sys.argv[1]),int(sys.argv[2]); rng=np.random.default_rng(seed)
def shape(k):
    if k=='disc': return disc(8)
    if k=='triangle': return triangle(12)
    if k=='L': return rect(12,12,keep=lambda x,y: not(x>.5 and y>.5))
    if k=='strip': return rect(24,6,4,1)
    return rect(10,10)
def pattern(s,kind,C):
    c=s.cen; P=s.P0; T=s.T0; rim=rim_nodes(P,T); size=np.ptp(P,0).max(); L=np.log(C); n=s.nc; one=np.zeros(n)
    onrim=np.isin(T,rim).any(1); D=lambda p: np.hypot(*(c-p).T)/size
    if kind=='smooth':
        g=sum(rng.normal()*np.sin(rng.normal(size=2)@c.T*6/size+rng.uniform(0,7)) for _ in range(4)); g=(g-g.min())/np.ptp(g)
    elif kind=='two-phase': g=(rng.random(n)<rng.choice([.03,.2,.5,.8,.97]))*1.
    elif kind=='lognormal': g=rng.normal(size=n); g=(g-g.min())/np.ptp(g)
    elif kind=='rim blob': g=(D(P[rng.choice(rim)])<rng.uniform(.08,.4))*1.
    elif kind=='contact blob': g=np.max([(D(P[i])<rng.uniform(.08,.3)) for i in rng.choice(s.c,rng.integers(1,5),False)],0)*1.
    elif kind=='rim layer':
        g=onrim*1.
        if rng.random()<.6: a=rim[(rng.integers(len(rim))+np.arange(rng.integers(3,len(rim))))%len(rim)]; g=np.isin(T,a).any(1)*1.
    elif kind=='one cell': g=one; g[rng.choice(np.flatnonzero(onrim)) if rng.random()<.6 else rng.integers(n)]=1
    elif kind=='bands': d=rng.normal(size=2); d/=np.hypot(*d); g=(np.sin(c@d/size*rng.uniform(5,40)+rng.uniform(0,7))>0)*1.
    if len(np.unique(g))==1: g=g.copy(); g[0]=1-g[0]
    if rng.random()<.5: g=1-g
    return np.exp(L*g)
kinds=['smooth','two-phase','lognormal','rim blob','contact blob','rim layer','one cell','bands']
shapes=['disc','triangle','L','strip','square']; Cs=[1.01,1.1,2,10,100,1e4]
st=collections.defaultdict(list); viol=unres=single=fine=0; t0=time.time(); worst=[]
for q in range(N*(seed%10),N*(seed%10+1)):
    k=shapes[q%5]; kind=kinds[q%8]; C=Cs[(q//2+q//40)%6]
    P,T=shape(k); rim=rim_nodes(P,T); n=len(rim)
    if q%3==0: i=rng.integers(n); c=rim[(i+np.array([0,1,2,3]))%n]                 # four neighbours
    elif q%3==1: i=rng.integers(n); c=rim[(i+np.sort(np.r_[0,1,rng.choice(np.arange(2,n),2,False)]))%n]
    else: c=rim[np.sort(rng.choice(n,4,False))]
    ex=[node(P,.5,.5)] if k=='L' else []
    s=Sheet(P,T,c,hmax=.1*np.ptp(P,0).max(),slope=.35,extra=ex); sg=pattern(s,kind,C); r=s.check(sg)
    if min(r['lo'],r['hi'])<5*r['err']: r=s.check(sg,2); fine+=1
    e=r['err']; lo,hi=r['lo'],r['hi']; mrg=min(lo,hi)
    if mrg<-5*e: viol+=1; print('VIOLATION?',k,kind,C,r)
    elif mrg<5*e: unres+=1; print('unresolved',k,kind,C,'lo %.2e hi %.2e err %.1e'%(lo,hi,e))
    A0=s.RR(np.ones(s.nc),1)[0]; ss=A0/s.RR(sg,1)[0]; single+=(ss<r['m']-1e-3*(r['M']-r['m'])) or (ss>r['M']+1e-3*(r['M']-r['m']))
    st[('contrast',C)].append((lo,hi,e)); st[('pattern',kind)].append((lo,hi,e)); st[('shape',k)].append((lo,hi,e))
    worst.append((mrg/max(e,1e-16),mrg,e,k,kind,C,lo<hi))
print('seed',seed,'sheets',N,'violations',viol,'unresolved',unres,'needed the finest mesh',fine,'| single-R detector fires',single,'| %.0fs'%(time.time()-t0))
for k,a in sorted(st.items(),key=str):
    a=np.array(a); print('%-26s n %3d  min lo %.2e  min hi %.2e  median err %.1e  max err %.1e'%(' '.join(map(str,k)),len(a),a[:,0].min(),a[:,1].min(),np.median(a[:,2]),a[:,2].max()))
print('smallest margins:'); worst.sort(key=lambda x:x[1])
for w in worst[:5]: print('  margin %.2e err %.1e margin/err %.0f'%(w[1],w[2],w[0]),*w[3:6],'low side' if w[6] else 'high side')
