"""S-0037, killing step. INVENTED films only; no measured table is opened.
Clouds with the sizes, speeds, heights and reading errors that the founding records print for the real films (200 pictures/s, 40 s).
Grains differ in size (charge ~ size, mass ~ size^3, charge falls with height), an ion stream makes pushes unequal, trap and shaking.
One grain is hidden. Kinds of hidden thing:
  body    an ordinary grain       low   the lowest, large grain (pushes hard, gives way a little less)
  glider  same trap, same shaking, pushes the others like a grain, but nobody pushes it (its true answer is 0)"""
import numpy as np
DT=.005
CLOUD={ # push (mm^3/s^2), trap (1/s^2), speed (mm/s), reach (mm), swing in height (mm), mean heights (mm): sizes as printed in the records
 '9': (701.,1560.,29.5,.5,.061,[.05,.04,.03,.02,.01,.01,.01,-.08,-.11]),
 '10':(90.,200.,13.3,.8,.05,[.27,.21,.08,-.06,-.07,-.07,-.07,-.08,-.08,-.12]),
 '13':(98.,410.,19.8,.5,.09,[.05,.03,.03,.01,.01,.01,0,0,0,-.01,-.02,-.03,-.09])}
yuk=lambda r,l:(1/r)*(1/r+1/l)*np.exp(-r/l)
def film(cloud,kind,seeds,T=8000,noise=.005,wake=.4,sub=5):
    """-> seen+hidden places with reading error, true places, index of the hidden one. Shape (film, picture, thing, 3)"""
    A,K0,v0,la,sw,zb=CLOUD[cloud]; zb=np.array(zb); n=len(zb); B=len(seeds); R=[np.random.default_rng([s,int(cloud)]) for s in seeds]; dr=lambda f:np.stack([f(r) for r in R])
    d=np.sort(np.clip(dr(lambda r:r.normal(10,.4,n)),9,11.5),1)                       # list of heights runs downwards, so size grows along it
    if cloud in('9','13'): d[:,-1]=12.5
    m=(d/10)**3; q0=d/10; fz=2*np.pi*dr(lambda r:r.uniform(25,35,n)); ph=dr(lambda r:r.uniform(0,6.28,n)); hid=n-1 if kind=='low' else n//2; feel=np.ones((B,n)); feel[:,hid]=0. if kind=='glider' else 1.
    x=dr(lambda r:r.normal(0,.7,(n,2))); v=dr(lambda r:r.normal(0,v0/2**.5,(n,2))); I=np.eye(n)
    for _ in range(400): e=x[:,:,None]-x[:,None]; r=np.sqrt((e**2).sum(-1))+I*9; x=x+.02*(e/r[...,None]*np.maximum(.8-r,0)[...,None]).sum(2)
    def acc(x,z,v,g):
        e=x[:,:,None]-x[:,None]; D=z[:,:,None]-z[:,None]; r2=(e**2).sum(-1); r=np.sqrt(r2+D*D+I*99); q=q0*(1-z); f=yuk(r,la)/r
        rw=np.sqrt(r2+(D+.4)**2+I*99); y=np.exp(-rw/la)/(rw/la); f=f-wake*yuk(rw,la)/rw/(1+.3*y)**2
        F=((A*q[:,:,None]*q[:,None]*f*(1-I)/m[:,:,None])[...,None]*e).sum(2)*feel[...,None]; K=K0*(q/m)
        F[...,0]+=-1.05*K*x[...,0]+9*x[...,1]; F[...,1]+=-.95*K*x[...,1]-9*x[...,0]; return F-g*v
    dt=DT/sub; ou=np.zeros((B,1,2)); g=np.zeros((B,1,1)); out=np.zeros((B,T,n,3)); W=1500*sub; kick=dr(lambda r:r.normal(0,1,(W+T*sub,2)))*600*np.sqrt(2*dt/.1)*.08; zt=lambda s:zb+sw*1.4*np.sin(fz*s+ph)
    for t in range(W+T*sub):
        ou=ou*(1-dt/.1)+kick[:,t,None]; s=t*dt; z0=zt(s); a=acc(x,z0,v,g)+ou; x1=x+dt/2*v; v1=v+dt/2*a; a=acc(x1,zt(s+dt/2),v1,g)+ou; x=x+dt*v1; v=v+dt*a
        g=np.clip(4*((v**2).sum(-1).mean(1)/v0**2-1),-.3,6.)[:,None,None]; k=t-W
        if k>=0 and k%sub==0: out[:,k//sub,:,:2]=x; out[:,k//sub,:,2]=zt(s+dt)
    return out+dr(lambda r:r.normal(0,1,(T,n,3)))*noise*np.array([1,1,2]),out,hid
