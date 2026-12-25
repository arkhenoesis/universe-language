# Power for S-0014 with the rule in mother_rule.md. Invented lists only.
# First try gave no output: every quake above 7 got 20 times more children, families grew without limit. Now only the 6 planted great ones do. The rule did not change.
import sys,numpy as np
from multiprocessing import Pool
DAYS,L,K,A,B0=3000.,600.,.27,1.1,2.4
LAWS={'published (1.6 / 3.1)':(1.6,3.1),'weaker, 2026 (1.81 / 2.59)':(1.81,2.59)}
def Z(a,b1,b2): return (1-np.exp(-b1*a))/b1+np.exp(-b1*a)/b2
def mean(a,b1,b2): e=np.exp(-b1*a); return ((1-e*(1+b1*a))/b1**2+e*(a/b2+1/b2**2))/Z(a,b1,b2)
def kink(r,a,b1,b2):
    u=r.random(len(a))*Z(a,b1,b2); lo=(1-np.exp(-b1*a))/b1; e=np.exp(-b1*a)
    return np.where(u<lo,-np.log(np.clip(1-b1*u,1e-300,None))/b1,a-np.log(np.clip((lo+e/b2-u)*b2/e,1e-300,None))/b2)
def child(r,m,w,law):
    a=np.maximum(m-3,0)
    if w=='one slope': return 3+r.exponential(1/B0,len(m))
    if w=='bend': return 3+kink(r,a,*law)
    return 3+r.exponential(1,len(m))*mean(a,*law)          # no bend: one slope for each mother, same mean as the bent law
def lists(seed,w,law):
    r=np.random.default_rng(seed); n=r.poisson(7000); c=r.random((60,2))*L; pl=r.integers(60,size=n)
    t=r.random(n)*DAYS; m=3+r.exponential(1/B0,n); m[:6]=7.2; m=np.minimum(m,7.5); x=c[pl]+r.normal(0,15,(n,2)); q=np.full(n,-1)
    T,M,X,Q,P=[t],[m],[x],[q],[pl]; off=0
    while len(T[-1]):
        t,m,x,pl=T[-1],M[-1],X[-1],P[-1]; k=r.poisson(K*np.exp(A*(m-3))*np.where((off==0)&(np.arange(len(m))<6),20,1)); i=np.repeat(np.arange(len(t)),k); s=len(i)
        cc=10**(-3.91+.33*m[i]); u=r.random(s); dt=cc*((1-u*(1-(1+1000/cc)**-.1))**-10-1)
        d=.3*np.exp(1.1*(m[i]-3)); R=np.sqrt(d*((1-r.random(s))**(-1/.6)-1)); a=r.random(s)*2*np.pi
        mm=np.minimum(child(r,m[i],w,law),7.5); g=t[i]+dt<DAYS
        T.append((t[i]+dt)[g]);M.append(mm[g]);X.append((x[i]+np.c_[R*np.cos(a),R*np.sin(a)])[g]);Q.append((i+off)[g]);P.append(pl[i][g]); off+=len(t)
        if off>120000: raise RuntimeError('family grows without limit')
    t,m,x,q,pl=map(np.concatenate,(T,M,X,Q,P)); o=np.argsort(t); inv=np.empty(len(o),int); inv[o]=np.arange(len(o)); q=q[o]; q=np.where(q>=0,inv[q],-1); t,m,x,pl=t[o],m[o],x[o],pl[o]
    keep=(pl>=12)|(r.random(len(t))<1/(1+np.exp(-(m-3.7)/.1)))
    for b in np.where(m>4)[0]:                                # quakes missed after larger ones
        j=np.arange(b+1,np.searchsorted(t,t[b]+30)); j=j[((x[j]-x[b])**2).sum(1)<100**2]
        keep[j]&=r.random(len(j))<1/(1+np.exp(-(m[j]-(m[b]-4.5-.75*np.log10(t[j]-t[b]+1e-5)))/.1))
    new=np.cumsum(keep)-1; q=np.where((q>=0)&keep[q],new[q],-1)[keep]
    return t[keep],m[keep]+r.normal(0,.1,keep.sum()),x[keep]+r.normal(0,1.5,(keep.sum(),2)),q,r
def link(t,m,x):
    out=[]; W=np.searchsorted(t,t-3); late=np.zeros(len(t),bool)
    for b in np.where(m>=6)[0]: late|=(t>t[b])&(t<t[b]+30)&(((x-x[b])**2).sum(1)<100**2)
    for j in np.where((m>=3.1)&~late)[0]:
        s=np.arange(W[j],j); d=((x[s]-x[j])**2).sum(1); g=(d<100)&(t[j]-t[s]>2/1440); s,d=s[g],d[g]
        if len(s):
            i=s[np.argmax(1.1*m[s]-1.1*np.log(t[j]-t[s]+.001)-1.6*np.log(d+2))]
            if 3.5<=m[i]<5: out.append((i,j))
    return np.array(out).T
def stats(c,M,cell,r,law):        # c, M listed sizes
    x=c-3.1; a=M-3.1; b1,b2=law
    f=lambda a: -b1*x-(b2-b1)*np.maximum(x-a,0)-np.log(Z(a,b1,b2))
    o=np.argsort(cell,kind='stable'); inv=np.empty(len(o),int); p=[]
    for _ in range(100): k=np.lexsort((r.random(len(a)),cell)); s=np.empty(len(a)); s[o]=a[k]; p.append(f(s).mean())
    mu=mean(M-3,*law); lr=f(a)-(-np.log(mu)-x/mu)
    return (f(a).mean()-np.mean(p))/np.std(p),lr.mean(),lr.std()
def job(z):
    w,name,s=z; law=LAWS[name]
    try: t,m,x,q,r=lists(s,w,law)
    except RuntimeError: return (w,name),None
    i,j=link(t,m,x); cell=(x[j]//100)@np.array([100,1])
    A1=stats(m[j],m[i],cell,r,law)
    k=np.where((q>=0)&(m>=3.1))[0]; k=k[(m[q[k]]>=3.5)&(m[q[k]]<5)]; cel=(x[k]//100)@np.array([100,1]); A2=stats(m[k],m[q[k]],cel,r,law)
    return (w,name),(len(t),len(j),(q[j]==i).mean(),*A1,len(k),*A2)
if __name__=='__main__':
    n=16; Wd=('one slope','no bend','bend'); J=[(w,l,s) for l in LAWS for w in Wd for s in range(n)]
    with Pool(4) as p: R=p.map(job,J,chunksize=2)
    print('lists given up because a family grew without limit:',[k for k,v in R if v is None]); R=[z for z in R if z[1] is not None]
    for name in LAWS:
        S={w:np.array([v for k,v in R if k==(w,name)]) for w in Wd}; print('LAW',name)
        for w in Wd:
            a=S[w]; print('  %-10s quakes %6.0f | rule: pairs %5.0f, right %2.0f%%, T(4000) %5.1f +- %.1f | mother known: children %5.0f, T(4000) %5.1f +- %.1f'%(w,a[:,0].mean(),a[:,1].mean(),100*a[:,2].mean(),*(lambda y:(y.mean(),y.std()))(a[:,3]*np.sqrt(4000/a[:,1])),a[:,6].mean(),*(lambda y:(y.mean(),y.std()))(a[:,7]*np.sqrt(4000/a[:,6]))))
        for lab,c in (('rule',1),('mother known',6)):
            b,g=S['bend'],S['no bend']; T=(b[:,c+(2 if c==1 else 1)]*np.sqrt(4000/b[:,c])).mean(); iL=c+(3 if c==1 else 2)
            dm=b[:,iL].mean()-g[:,iL].mean(); sd=(b[:,iL+1].mean()+g[:,iL+1].mean())/2; between=np.sqrt((b[:,iL].std(ddof=1)**2*b[:,c].mean()+g[:,iL].std(ddof=1)**2*g[:,c].mean())/2)
            print('  %-13s (a) against one slope, T = 4: %6.0f children | (b) bend against no bend, 3 errors: %6.0f (gap %.4f, spread per child %.3f; from list to list %.3f)'%(lab,4000*(4/T)**2,(3*sd/dm)**2,dm,sd,between))
