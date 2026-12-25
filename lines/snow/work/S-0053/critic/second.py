"""The first forecast with fixed borders, for two finders, and candidate second forecasts. INVENTED data only."""
import sys, numpy as np, worlds as W
from multiprocessing import Pool
from scipy.stats import rankdata
w=W.w; H=12; R=lambda v:rankdata(v)/len(v)
def first(Q,bad,ev):
    """the worker's number, his own function; the wind and the gaps are ours"""
    c=np.r_[0,np.cumsum(Q*W.DT)]; h=np.r_[0,np.cumsum(bad)]; t=np.array([e[0] for e in ev]); S=np.array([e[1] for e in ev]); out=[]
    for W2 in (12,24):
        a,m,z=t[:-2],t[1:-1],t[2:]; ok=(m-a>12+W2+3)&(z-m>12+W2+3)&(m-a<144)&(z-m<144)&(h[z]-h[a]==0)
        a,m,z,s=a[ok],m[ok],z[ok],S[1:-1][ok]; C=[R(c[m]-c[m-12]),R(c[m+W2]-c[m])]; B=R(c[m-12]-c[a+W2]); A=R(c[z-12]-c[m+W2])
        out+=[w.pr(R(s),B,C+[A]),w.pr(R(s),A,C+[B])]
    return len(s),out
def cap(x,q=99): return np.minimum(x,np.percentile(x,q))
def ols(X,y,g):
    """least squares, error by groups of 10 days"""
    A=np.linalg.pinv(X.T@X); b=A@(X.T@y); e=y-X@b; u=np.unique(g,return_inverse=True)[1]
    S=np.zeros((u.max()+1,X.shape[1])); np.add.at(S,u,X*e[:,None]); return b,A@(S.T@S)@A
def reset(Q,bad,ev,idx,lags=range(2,7),even=False):
    """Does size care about hours BEFORE the last event? For each hour h before the onset the supply in that hour gets one number
    if the hour lies after the last event and another if it lies before it. rho = before / after, same h."""
    n=len(Q); c=np.r_[0,np.cumsum(Q*W.DT)]; hb=np.r_[0,np.cumsum(bad)]; t=np.array([e[0] for e in ev]); S=np.array([e[1] for e in ev])
    a,m,s=t[:-1],t[1:],S[1:]; Hm=9; ok=(m>H*(Hm+1))&(m-a>=H)&(m+12<n); ok&=(hb[np.minimum(m+12,n)]-hb[np.maximum(m-H*Hm,0)])==0
    a,m,s=a[ok],m[ok],s[ok]; y=cap(s); y=y/y.mean(); gap=(m-a)/H
    if even:                                   # each size divided by the mean size after the same wait
        g=np.minimum(gap.astype(int),Hm); y=y/(np.bincount(g,y)/np.maximum(np.bincount(g),1))[g]
    X=[c[m+12]-c[m],c[m]-c[m-12]]; X=[cap(x)/x.mean() for x in X]; X+=[idx[m]/idx.mean(),idx[m-6]/idx.mean()]
    D=[(gap>=k)&(gap<k+1) for k in range(1,Hm)]+[gap>=Hm]; X+=[d.astype(float) for d in D if d.sum()>5]
    ii=[];oo=[]
    for h in range(1,Hm):
        x=c[m-H*h]-c[m-H*(h+1)]; x=cap(x)/x.mean(); i=m-H*(h+1)>=a+6; o=m-H*h<=a; mid=~i&~o
        i_=len(X); X+=[x*i,x*o,x*mid]
        if h in lags: ii.append(i_); oo.append(i_+1)
    X=np.column_stack(X); b,V=ols(X,y,m//2880); ii=np.array(ii);oo=np.array(oo)
    v=np.diag(V); W_=1/(v[ii]+v[oo]); W_/=W_.sum(); L1=np.zeros(len(b));L2=L1.copy(); L1[ii]=W_;L2[oo]=W_
    I,O=L1@b,L2@b; return I,np.sqrt(L1@V@L1),O,np.sqrt(L2@V@L2),(L1-L2)@b,np.sqrt((L1-L2)@V@(L1-L2))
def ahead(Q,bad,ev,idx,lags=range(2,7)):
    """The mirror, for the ceiling: does size go with the supply in the hours UNTIL the next event, and not with the hours beyond it,
    at the same length of wait? A mere clock (big event, long rest) has no link with the supply at a given wait."""
    n=len(Q); c=np.r_[0,np.cumsum(Q*W.DT)]; hb=np.r_[0,np.cumsum(bad)]; t=np.array([e[0] for e in ev]); S=np.array([e[1] for e in ev])
    m,z,s=t[:-1],t[1:],S[:-1]; Hm=9; ok=(m>36)&(z-m>=H)&(m+H*(Hm+1)<n); ok&=(hb[np.minimum(m+H*Hm,n)]-hb[np.maximum(m-24,0)])==0
    m,z,s=m[ok],z[ok],s[ok]; y=cap(s); y=y/y.mean(); gap=(z-m)/H
    X=[c[m]-c[m-6],c[m-6]-c[m-12],c[m-12]-c[m-24],c[m+6]-c[m],c[m+12]-c[m+6],c[m+24]-c[m+12]]
    X=[f(cap(x)/x.mean()) for x in X for f in (np.sqrt,np.asarray)]; X+=[idx[m]/idx.mean(),idx[m-6]/idx.mean()]
    D=[(gap>=k)&(gap<k+1) for k in range(1,Hm)]+[gap>=Hm]; X+=[d.astype(float) for d in D if d.sum()>5]; ii=[];oo=[]
    for h in range(2,Hm):
        x=c[m+H*(h+1)]-c[m+H*h]; x=cap(x)/x.mean(); i=m+H*(h+1)<=z-12; o=m+H*h>=z+12; i_=len(X); X+=[x*i,x*o,x*(~i&~o)]
        if h in lags: ii.append(i_); oo.append(i_+1)
    X=np.column_stack(X); b,V=ols(X,y,m//2880); ii=np.array(ii);oo=np.array(oo); v=np.diag(V); W_=1/(v[ii]+v[oo]); W_/=W_.sum()
    L1=np.zeros(len(b));L2=L1.copy(); L1[ii]=W_;L2[oo]=W_
    return L1@b,np.sqrt(L1@V@L1),L2@b,np.sqrt(L2@V@L2),(L1-L2)@b,np.sqrt((L1-L2)@V@(L1-L2))
def rest(Q,bad,ev,idx):
    """Ceiling or clock, second way: link of size with the mean power of the wait after, at equal wait; and with the wait, at equal power"""
    c=np.r_[0,np.cumsum(Q*W.DT)]; hb=np.r_[0,np.cumsum(bad)]; t=np.array([e[0] for e in ev]); S=np.array([e[1] for e in ev])
    m,z,s=t[:-1],t[1:],S[:-1]; ok=(z-m>39)&(z-m<144)&(m>48)&(hb[z]-hb[np.maximum(m-48,0)]==0); m,z,s=m[ok],z[ok],s[ok]
    q=(c[z-12]-c[m+24])/(z-m-36); C=[R(c[m]-c[m-12]),R(c[m+24]-c[m]),R(c[m-12]-c[m-48]),R(idx[m])]
    return w.pr(R(s),R(q),C+[R(z-m)]),w.pr(R(s),R(z-m),C+[R(q)])
def one(a):
    k,seed,years=a; d=W.make(k,seed,years); out=[]
    for ev in (W.ruleA(d['b']),W.ruleB(d['b'])):
        N,f=first(d['Q'],d['bad'],ev); out+=[len(ev)/years,N,*f,*reset(d['Q'],d['bad'],ev,d['b']),*ahead(d['Q'],d['bad'],ev,d['b']),*rest(d['Q'],d['bad'],ev,d['b'])]
    return [list(W.KINDS).index(k),seed,*out]
if __name__=='__main__':
    lo,hi,Y=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
    with Pool(4) as p: o=np.array(p.map(one,[(k,s,Y) for s in range(lo,hi) for k in W.KINDS],chunksize=1))
    np.save(sys.argv[4],o)
