# Wide metal contacts (16, covering 42 percent of the rim) on an even sheet of conductance 1, with a poor layer between metal and sheet.
# z = resistance of the layer (ohm x length) in units of (sheet resistance x contact width). Which certificate stays honest?
import numpy as np, itertools, certificate as c
from certificate import *
n=c.n
def tab(ax,ay,C):
    H=np.zeros((n+1,n));H[:-1]+=ax/2;H[1:]+=ax/2;V=np.zeros((n,n+1));V[:,:-1]+=ay/2;V[:,1:]+=ay/2;g=np.r_[H.ravel(),V.ravel()];M=(n+1)**2
    W=sp.coo_matrix((g,(S.i,S.j)),(M,M)).tocsr();W=W+W.T;lu=sl.splu((sp.diags(np.asarray(W.sum(1)).ravel())-W).tocsc()[1:,1:])
    B=np.zeros((M,len(C)));B[C,range(len(C))]=1;U=np.zeros((M,len(C)));U[1:]=lu.solve(B[1:]);G=U[C];d=np.diag(G);return d[:,None]+d[None]-2*G
C=[S.node((i+.5)/4) for i in range(16)];h=5       # half width in cells: 10 of 24
def sheetz(z,disc=None):
    ax=np.ones((n,n));ay=np.ones((n,n))
    if disc:m=(X-.5)**2+(Y-.5)**2<disc[0]**2;ax[m]=ay[m]=disc[1]
    e=1e-7
    for i in range(16):
        s,p=divmod(i,4);m=12+24*p;sl_=slice(m-h,m+h)
        for a,b in((ax,ay),(ax.T,ay.T)) if False else ((ax,ay),):
            pass
        def put(view,t,nrm,depth):                 # view of tangential / normal conductance
            if s==0:(ax if view=="t" else ay)[depth,sl_]=t
            if s==2:(ax if view=="t" else ay)[n-1-depth,n-1-(m+h-1):n-(m-h)]=t
            if s==1:(ay if view=="t" else ax)[sl_,n-1-depth]=t
            if s==3:(ay if view=="t" else ax)[n-1-(m+h-1):n-(m-h),depth]=t
        for v in "tn":put(v,1e5,0,0)               # metal, outermost row of cells
        g=1/(z*2*h) if z else 1e5                  # one cell deep layer: normal conductance per cell
        put("t",e if z else 1e5,0,1);put("n",g,0,1)
    return ax,ay
for disc in(None,(.2,.01),(.1,.01),(.2,100)):
    for z in(0,.01,.1,1):
        v,_=val(tab(*sheetz(z,disc),C));print("disc",disc,"layer z=%-5g v_min %.3f v_max %.3f"%(z,v.min(),v.max()))
