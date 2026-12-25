import time
from many import *
import exact
rng=np.random.default_rng(1)
P,T=disc(8); rm=rim_nodes(P,T); Q_,S_=rect(12,12); L=rect(12,12,keep=lambda x,y: not(x>.5 and y>.5)); Tr=triangle(12); St=rect(24,6,4,1)
print('even sheets: chord fit residual, lam2 with sigma=s against chord^(2/s)')
for nm,(p,t) in (('disc',(P,T)),('square',(Q_,S_)),('L',L),('triangle',Tr),('strip',St)):
    r=rim_nodes(p,t); c=r[np.sort(rng.choice(len(r),7,False))]; t0=time.time(); s=Many(p,t,c,extra=[node(p,.5,.5)] if nm=='L' else [])
    x=s.angles(1); o=[]
    for sg in (1.,1.01,2.,.99,.5):
        a=s.lam(np.full(s.nc,sg)); g=s.even(1)+(s.even(1)-s.even(0))/15; ln=np.log(abs(x[:,None]-x[None])+np.eye(s.n-1))
        ex=s.eig(x,-ln*(1/sg-1)/np.pi)[0]; o.append('s=%g: %.3e (exact %.3e, err %.0e)'%(sg,a['lam'],ex,a['err']))
    print('%-9s fit %.0e '%(nm,s.fit),' | '.join(o),'%.1fs'%(time.time()-t0),flush=True)
print('square cut in the middle against image charges, contacts on the rim of the square')
from scipy.special import ellipj,ellipk
def half(z):
    """square [0,1]^2 to the half plane by sn, middle line x=1/2 to the imaginary axis; module with K'/K=2"""
    from scipy.optimize import brentq
    m=brentq(lambda m:ellipk(1-m)/ellipk(m)-2,1e-6,.5,xtol=1e-16); K=ellipk(m); u,v=(2*z[0]-1)*K,z[1]*2*K
    a,b,c,_=ellipj(u,m); a1,b1,c1,_=ellipj(v,1-m); d=b1**2+m*a**2*a1**2; return a*c1/d
c=[node(Q_,*q) for q in ((1/12,0),(1/3,0),(2/3,0),(1,0),(1,.5),(3/4,1),(0,.75))]; s=Many(Q_,S_,c); X=[half(Q_[i]) for i in c]
for C in (1.01,3,100,1e5):
    a=s.lam(np.where(s.cen[:,0]<.5,1.,C)); b=exact.spec(exact.cut(X,1,C)); print('C %g lam2 %.8e exact %.8e difference %.0e err %.0e'%(C,a['lam'],float(b[1]),a['lam']-float(b[1]),a['err']))
sg=np.exp(rng.random(s.nc)); e,g=s.grad(sg); f=rng.normal(size=s.nc); h=1e-5
ep,gp=s.grad(sg*(1+h*f)); em,gm=s.grad(sg*(1-h*f)); print('gradient check: direct %.6e steps %.6e'%(g@(sg*f),(ep-em)/2/h))
print('other contact as sink:',[ '%.10e'%Many(Q_,S_,c,rot=k).lam(sg)['lam'] for k in (0,1,3)],'err %.0e'%s.lam(sg)['err'])
