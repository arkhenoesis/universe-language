"""Critic, S-0061. Own tools: digit border, jump against neighbours, K. Practice stations only."""
import numpy as np,warnings
warnings.simplefilter('ignore');NY=61
def places(M,ids):
    p={}
    for l in open(M+'/ghcnd-inventory.txt'):
        if l[:3]=='USC' and l[31:35]=='TMAX': p[l[:11]]=(float(l[12:20]),float(l[21:30]))
    return np.array([p[i] for i in ids])
def yearly(S,C):
    """S,C station x 2 x year x month -> yearly mean of departures from the station's own month means; 9 months of 20 days"""
    mm=np.where(C>=20,S/np.maximum(C,1),np.nan);a=mm-np.nanmean(mm,axis=2,keepdims=True)
    return np.where((~np.isnan(a)).sum(3)>=9,np.nanmean(a,axis=3),np.nan)
def near(xy,k=6,pool=None):
    r=np.radians(xy);h=np.sin((r[:,None,0]-r[None,:,0])/2)**2+np.cos(r[:,None,0])*np.cos(r[None,:,0])*np.sin((r[:,None,1]-r[None,:,1])/2)**2
    d=12742*np.arcsin(np.sqrt(h));np.fill_diagonal(d,1e9)
    if pool is not None: d[:,~pool]=1e9
    n=np.argsort(d,1)[:,:k];return n,np.take_along_axis(d,n,1)
def win(x,W,mn):
    """x station x ... x year: mean after minus mean before at each border y (year y is the first year after)"""
    ok=~np.isnan(x);z=np.where(ok,x,0);c0=np.zeros(x.shape[:-1]+(1,))
    s=np.concatenate([c0,z.cumsum(-1)],-1);c=np.concatenate([c0,ok.cumsum(-1)],-1)
    o=np.full(x.shape,np.nan);y=np.arange(W,NY-W+1)
    sb,cb=s[...,y]-s[...,y-W],c[...,y]-c[...,y-W];sa,ca=s[...,y+W]-s[...,y],c[...,y+W]-c[...,y]
    o[...,y]=np.where((cb>=mn)&(ca>=mn),sa/np.maximum(ca,1)-sb/np.maximum(cb,1),np.nan);return o
def jump(A,nb,W=4,mn=3):
    """signed jump, station x 2 x year"""
    return win(A-np.nanmean(A[nb],axis=1),W,mn)
def border(P,W=4,mn=100):
    """P station x year x 10 -> G minus 9 (G over the digits), station x year"""
    P=P.astype(float);s=np.concatenate([np.zeros((len(P),1,10)),P.cumsum(1)],1);o=np.full((len(P),NY),np.nan);y=np.arange(W,NY-W+1)
    a=s[:,y]-s[:,y-W];b=s[:,y+W]-s[:,y];na,nb=a.sum(2),b.sum(2);t=(a+b)/np.maximum(na+nb,1)[...,None]
    f=lambda x,n:np.where(x>0,x*np.log(np.where(x>0,x,1)/np.maximum(np.maximum(n,1)[...,None]*t,1e-12)),0).sum(2)
    g=2*(f(a,na)+f(b,nb));o[:,y]=np.where((na>=mn)&(nb>=mn),g-9,np.nan);return o
def pick(G,cut):
    has=~np.all(np.isnan(G),1);g=np.where(np.isnan(G),-1e9,G);y=g.argmax(1);i=np.where(has&(g.max(1)>=cut))[0];return i,y[i]
def pairs(V,i,y,gap=6,need=5,lo=None):
    """value at the mark, mean at the other years of the same station"""
    v=V[i,y];t=np.arange(NY)[None];m=(np.abs(t-y[:,None])>=gap)&~np.isnan(V[i])
    n=m.sum(1);o=np.where(m,V[i],0).sum(1)/np.maximum(n,1);k=~np.isnan(v)&(n>=need);return v[k],o[k],i[k],y[k]
def K(V,i,y,**a):
    v,o,_,_=pairs(V,i,y,**a);return v.mean()/o.mean() if len(v) else np.nan
def cells(xy,size): return np.floor(xy[:,0]/size).astype(int)*1000+np.floor(xy[:,1]/size).astype(int)
def draw(a,b,cell,rng,n=1000):
    u,c=np.unique(cell,return_inverse=True);sa=np.bincount(c,a);sb=np.bincount(c,b)
    w=rng.multinomial(len(u),np.ones(len(u))/len(u),n);return w@sa/(w@sb),len(u)
