# Second order of ln v at the even sheet, for all patterns h = ln sigma (one number per cell) at once.
#   ln v = <h> + H(h) + ...  ,  <h> = mean with weight w.   Q at second order:  H >= -1/2 Var_w(h).   Eigenvalues of H relative to Var_w.
# Also the stronger, linear form S:  X0 R_a + Y0 R_b <= its value for the mean of 1/sigma  (X0 = exp(-pi R_a), Y0 at the even sheet).
import numpy as np
from scipy.optimize import brentq
def forms(n,nodes):
    I=np.arange((n+1)**2).reshape(n+1,n+1);lk=[]                 # links: (i, j, cells beside it)
    for y in range(n+1):
        for x in range(n):lk.append((I[y,x],I[y,x+1],[(q,x)for q in(y-1,y)if 0<=q<n]))
    for y in range(n):
        for x in range(n+1):lk.append((I[y,x],I[y+1,x],[(y,q)for q in(x-1,x)if 0<=q<n]))
    m=len(lk);N=(n+1)**2;D=np.zeros((m,N));C=np.zeros((m,n*n))
    for l,(i,j,c)in enumerate(lk):
        D[l,i]=-1;D[l,j]=1
        for y,x in c:C[l,y*n+x]=.5
    g=C.sum(1);G=np.zeros((N,N));K=D.T@(g[:,None]*D);G[1:,1:]=np.linalg.inv(K[1:,1:])
    c=[nodes(I,t)for t in range(4)];E=D@G[:,c];P=(D@G)@D.T       # link voltages for current in at contact k; link-link response
    def d(i,j):                                                  # d_ij: value, gradient, Hessian in h (conductance e^h per cell)
        e=E[:,i]-E[:,j];gr=-C.T@e**2;W=C*e[:,None];return G[c[i],c[i]]+G[c[j],c[j]]-2*G[c[i],c[j]],gr,2*W.T@P@W+np.diag(gr)
    d13,d24,d14,d23,d12,d34=[d(*p)for p in((0,2),(1,3),(0,3),(1,2),(0,1),(2,3))]
    A=[(a+b-e-f)/2 for a,b,e,f in zip(d13,d24,d14,d23)];B=[(a+b-e-f)/2 for a,b,e,f in zip(d13,d24,d12,d34)]
    v=brentq(lambda v:np.exp(-np.pi*v*A[0])+np.exp(-np.pi*v*B[0])-1,.05,20);X,Y=np.exp(-np.pi*v*A[0]),np.exp(-np.pi*v*B[0])
    p=np.pi*v;den=X*A[0]+Y*B[0];w=-(X*A[1]+Y*B[1])/den
    def part(X,R):s=w*R[0]+R[1];t=np.outer(w,w)*R[0]+np.outer(w,R[1])+np.outer(R[1],w)+R[2];return X*(p*np.outer(s,s)-t)
    H=(part(X,A)+part(Y,B))/den/2                                # ln v = w.h + h.H.h
    S=np.diag(w)/2-(X*A[2]+Y*B[2])/den/2                         # Phi/Phi0 = 1 - w.h + ... ; S = <1/sigma> - Phi/Phi0 at second order
    return w,H,S,v,X
def corner(I,t):n=I.shape[0]-1;p=int(round((t%1)*n));return[I[0,p],I[p,n],I[n,n-p],I[n-p,0]][int(t)%4]
if __name__=="__main__":
    for name,ts in(("corners",(0,1,2,3)),("middles",(.5,1.5,2.5,3.5)),("uneven",(.25,.75,1.5,3.25)),("all on one side",(.125,.375,.625,.875)),("two close",(.5,.625,2,3))):
        for n in(8,16,24):
            w,H,S,v,X=forms(n,lambda I,k:corner(I,ts[k]));b=w>w.max()*1e-9;q=1/np.sqrt(w[b]);u=1/q;u/=np.linalg.norm(u);Pj=np.eye(b.sum())-np.outer(u,u)
            M=lambda Z:Pj@(q[:,None]*Z[np.ix_(b,b)]*q[None])@Pj;e=np.linalg.eigvalsh(M(H));s=np.linalg.eigvalsh(M(S));s=s[abs(s)>1e-9] 
            print("%-16s n=%2d X0=%.3f v=%.4f cells with w<=0: %d | H/Var from %+.4f to %+.4f (Q: >= -0.5) | S/Var smallest %+.4f (S: >= 0)"%(name,n,X,v,(~b).sum(),e[0],e[-1],s[0]))
