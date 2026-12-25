# The hand result against the grid (second order only), and which patterns h are safe. Square, contacts at the corners, L = 1/2.
import numpy as np, scipy.linalg as la
from second_order import *
r=np.random.default_rng(3)
def cent(nx,ny,a):
    I=mesh(nx,ny,a)[0];dx,dy=a/nx,1/ny;P=[]
    for j in range(ny):
        for i in range(nx):P+=[((i+.5)*dx,(j+.5)*dy)]*2
    return np.array(P)
C=1/(2**.5*1.3110287771461);S=np.log(2)
print("number shown: k in 1/v = 1 + k t^2 (H needs k >= 0)")
for n in(16,32,40):
    M,s2,A,Ra,Rb,L=forms(n,n,1);P=cent(n,n,1);co=np.array([(0,0),(1,0),(1,1),(0,1)]);D=np.linalg.norm(P[:,None]-co[None],axis=2)
    k=lambda h:np.pi*h@M@h/S
    for R in(.25,.35,.5):
        h=lambda v:((D<=R)*np.array(v)).sum(1).astype(float);e=(R/C)**2
        print("n=%d R=%.2f signs +-+-: grid %.6f hand (small R) %.6f | +-+0: %.6f hand %.6f | +000: %.6f hand %.6f"%(n,R,k(h((1,-1,1,-1))),-4*e*e/np.pi**2/S,k(h((1,-1,1,0))),-1.5*e*e/np.pi**2/S,k(h((1,0,0,0))),.5*e*e/np.pi**2/S))
    q=np.sign((P[:,0]-.5)*(P[:,1]-.5));print("  four quarters +-+-: k = %.5f"%k(q),"; gradient along x, diagonal: %.5f %.5f"%(k(2*P[:,0]-1),k(P.sum(1)-1)))
    for sgn,nm in((-1,"lowest"),(1,"highest")):
        best=-9
        for _ in range(40):                      # corners of the box |h|<=1 : one-by-one flips
            h=np.sign(r.normal(size=len(P)))if _ else q.copy();Q=sgn*M*np.pi/S;g=Q@h
            while 1:
                d=-4*h*g+4*np.diag(Q);i=d.argmax()
                if d[i]<1e-12:break
                h[i]*=-1;g+=2*h[i]*Q[:,i]
            if h@Q@h>best:best=h@Q@h;hb=h.copy()
        print("  %s k found for |h|<=1: %.4f (share of +1: %.2f)"%(nm,sgn*best,(hb>0).mean()))
        if n==32:print("\n".join("   "+"".join("+" if z>0 else "-" for z in row) for row in hb[::2].reshape(n,n)[::-2]))
    rim=np.minimum(np.minimum(P[:,0],1-P[:,0]),np.minimum(P[:,1],1-P[:,1]))
    for nm,mask in(("0.25 from every contact",D.min(1)>.25),("0.4 from every contact",D.min(1)>.4),("0.1 from the rim",rim>.1),("0.25 from the rim",rim>.25)):
        i=np.where(mask)[0];e=la.eigvalsh(M[np.ix_(i,i)],np.diag(A[i]));print("  h zero closer than %s: least eigenvalue %.5f, largest %.5f"%(nm,e[0],e[-1]))
