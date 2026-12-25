"""First order in e, sigma = 1+e f: for c with P0 c = 0 the hand formula says
c.P1.c = -(8/pi) integral f y^2 |sum c_i/(z-x_i)|^2 dA (half plane, last contact at infinity). Compared cell by cell."""
from many import *
P,T=disc(16); rim=rim_nodes(P,T); c=rim[[0,9,30,41,60,77]]; s=Many(P,T,c); n=s.n
w=P@[1,1j]; wk=w[c[-1]]; Z=lambda q:1j*(wk+q)/(wk-q); x=Z(w[c[:-1]]).real
N=np.linalg.svd(np.array([np.ones(n-1),x]))[2][2:].T; rng=np.random.default_rng(0)
g,U,m=s.G(np.ones(s.nc),1,True); d=U[m.dof]; d=d-d[:,:1]; tt=np.einsum('tik,til->tkl',np.einsum('tij,tjk->tik',m.Ke,d),d)
cen=(m.P[m.T].mean(1))@[1,1j]; z=Z(cen); jac=abs(2/(wk-cen)**2)**2*abs(wk)**2; A0=(x[:,None]-x[None])**2
for _ in range(3):
    v=N@rng.normal(size=N.shape[1]); fe=2*np.pi*np.einsum('tkl,kl->t',tt,A0*np.outer(v,v))
    ha=-8/np.pi*z.imag**2*abs((v/(z[:,None]-x)).sum(1))**2*jac*m.A
    a=np.bincount(m.par,fe,s.nc); b=np.bincount(m.par,ha,s.nc); print('total solver %.6f hand %.6f | largest cell difference / largest cell %.1e | largest cell value %.2e (must be <= 0)'%(a.sum(),b.sum(),abs(a-b).max()/abs(b).max(),a.max()))
