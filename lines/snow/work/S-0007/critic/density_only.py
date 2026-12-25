"""Critic 2, S-0007. Own solver (four-cornered elements, potentials, 2x2 Gauss points), square, contacts in the corners.
1. the digger's square again.  2. Is an uneven DENSITY of carriers enough? Even mobility mu, density n(x): rho_xx = r(x), rho_xy = b r(x), b = mu B.
Pattern: r = 1 in two opposite corner squares (side 3/8), 1+e in the cross, 1+2e in the other two. Best spot: rho_xx = 1.
Resistances are averaged over both field directions, then the equation is solved; divided by the even sheet on the same grid.
3. all eight readings of the square."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl, time
from scipy.optimize import brentq
g=.5/np.sqrt(3); G=[]
for x in (.5-g,.5+g):
    for y in (.5-g,.5+g): G.append(np.array([[-(1-y),1-y,y,-y],[-(1-x),-x,x,1-x]]))
KS=sum(d.T@d for d in G)/4; KA=sum(np.outer(d[0],d[1])-np.outer(d[1],d[0]) for d in G)/4      # integral of dx phi_i dy phi_j - dy phi_i dx phi_j
class Sheet:
    def __init__(s,N,r,h):
        i,j=[a.ravel() for a in np.meshgrid(range(N),range(N),indexing='ij')]; n=lambda a,b:a*(N+1)+b
        T=np.c_[n(i,j),n(i+1,j),n(i+1,j+1),n(i,j+1)]; X=(i+.5)/N; Y=(j+.5)/N; r=r(X,Y)+0.; h=h(X,Y)+0.; d=r*r+h*h
        K=(r/d)[:,None,None]*KS+(-h/d)[:,None,None]*KA                      # sigma = [[r,-h],[h,r]]/d
        q=(N+1)**2; M=sp.csc_matrix((K.ravel(),(np.repeat(T,4,1).ravel(),np.tile(T,(1,4)).ravel())),(q,q))
        s.c=[n(0,0),n(N,0),n(N,N),n(0,N)]; s.lu=sl.splu(M[:-1,:-1]); s.q=q
    def V(s,a,b,p,m):
        f=np.zeros(s.q); f[s.c[a]]+=1; f[s.c[b]]-=1; u=np.r_[s.lu.solve(f[:-1]),0]; return u[s.c[p]]-u[s.c[m]]
    def R(s): return (s.V(0,1,3,2)+s.V(3,2,0,1))/2,(s.V(1,2,0,3)+s.V(0,3,1,2))/2
def inv(R): return 1/brentq(lambda v:np.exp(-np.pi*v*R[0])+np.exp(-np.pi*v*R[1])-1,1e-4,1e4) if min(R)>0 else float('nan')
def P(x,y,w=3/8): return np.where((np.minimum(x,1-x)<w)&(np.minimum(y,1-y)<w),np.where((x<.5)==(y<.5),-1.,1.),0.)
one=lambda x,y:1+0*x
ev={N:inv(Sheet(N,one,lambda x,y:0*x).R()) for N in (32,64,128)}
for a in (1,4): print('1. square a=%g: v ='%a,[round(ev[N]/inv(Sheet(N,one,lambda x,y:a*P(x,y)).R()),4) for N in (32,64,128)])
print('2. density only: v (best spot = 1), grid 64; rows b = mu B, columns e')
E=(.01,.03,.1,.3,1.)
print('      b '+''.join('   e=%-5g'%e for e in E))
def dens(N,b,e,off=0): return ev[N]/inv(Sheet(N,lambda x,y:1+e*(1+P(x,y)),lambda x,y:b*(e*(1+P(x,y))-e)).R())   # constant part of rho_xy taken off: changes nothing
for b in (0,1,2,3,5,7,10,20,50): print('  %5g '%b+''.join('  %7.4f'%dens(64,b,e) for e in E))
print('   b=10, e=0.3 on grid 128: %.4f;  b=20, e=0.1: %.4f'%(dens(128,10,.3),dens(128,20,.1)))
s=ev[64]; S0=Sheet(64,lambda x,y:1+.3*(1+P(x,y)),lambda x,y:10*(1+.3*(1+P(x,y)))); print('   control, constant part kept, b=10 e=0.3: %.4f'%(s/inv(S0.R())))
for f in (1,-1):
    s=Sheet(64,one,lambda x,y:f*(2+P(x,y))); q=[s.V(*k) for k in ((0,1,3,2),(3,2,0,1),(1,2,0,3),(0,3,1,2),(0,2,1,3),(1,3,0,2))]
    print('3. rho_xy = %d*(2 + pattern): four side readings'%f,np.round(q[:4],5),'  two diagonal (Hall) readings',np.round(q[4:],5))
print('   even sheet: side reading',round(Sheet(64,one,lambda x,y:0*x).V(0,1,3,2),5))
