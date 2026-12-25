"""Derivatives in e: checked against finite steps, exact sheets and the weight formula of the disc."""
import numpy as np
from sheet import *
from t1 import ex_diam, ex_core
rng=np.random.default_rng(1)
p,t=disc(8); rm=rim_nodes(p,t); s=Sheet(p,t,rm[[0,7,20,33]])
f=rng.random(s.nc); v0,A,B=s.series(f,1); vv=lambda e: s.v(1+e*f,1)
e=.01; print('random f on the disc: A %.8f B %.8f | central differences %.8f %.8f'%(A,B,(vv(e)-vv(-e))/2/e,(vv(e)+vv(-e)-2*v0)/2/e**2))
v,g,_=s.vgrad(np.ones(s.nc),1); print('A from the gradient %.8f'%(g@f))
q,t=rect(8,8); s=Sheet(q,t,[node(q,0,0),node(q,1,0),node(q,1,1),node(q,0,1)]); f=(s.cen[:,0]>.5)*1.
a=np.array([-135,-45,45,135])*np.pi/180; X=lambda e: vfrom(*ex_diam(a,1,1+e)); h=1e-3
print('square cut in the middle: A %.8f B %.8f'%s.series(f,1)[1:],'| exact %.8f %.8f'%((X(h)-X(-h))/2/h,(X(h)+X(-h)-2)/2/h**2))
# weight formula: w = C (1-r^2)^2 / prod |z-z_i|^2 on the unit disc, C from integral w = 1
p,t=disc(16); rm=rim_nodes(p,t); s=Sheet(p,t,rm[[0,14,40,66]]); v,g,_=s.vgrad(np.ones(s.nc),1); z=s.cen@[1,1j]; zi=p[s.c]@[1,1j]
w=(1-abs(z)**2)**2/np.prod(abs(z[:,None]-zi)**2,1); far=(abs(z[:,None]-zi).min(1)>.4)&(abs(z)<.85); r=(g/s.area/w)[far]
print('gradient / weight formula on',far.sum(),'cells: spread (std/mean) %.1e'%(r.std()/r.mean()),'smallest gradient/area over all cells %.2e (sum of gradient %.9f)'%((g/s.area).min(),g.sum()))
