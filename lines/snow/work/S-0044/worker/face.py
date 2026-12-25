"""Same reduced problem, with the kernels forced by the two extreme models removed ("facial reduction").
max t : Gram matrices >= t on the complement of the kernels, c fixed to 3-sqrt6. t>0 means: strictly feasible, so exact rounding works."""
import sys,time,numpy as np,scipy.sparse as sp,clarabel
from red import *
r6=np.sqrt(6)
O=np.array([[0,1,1,1],[-1,0,1,-1],[-1,-1,0,1],[-1,1,-1,0]])/np.sqrt(3)
assert np.allclose(O@O.T,np.eye(4))
def model():
    x=[]
    for i in (1,2,3):
        D=np.zeros((4,4));D[0,0]=D[i,i]=1; x.append(r6/2*(D-O.T@D@O))
    return x
X4=model()
for x in X4: assert np.allclose(x@x,np.eye(4))
assert np.allclose(sum(X4)[:,0],r6*np.eye(4)[:,0])
def vec(v):
    p=np.eye(4)[:,0]
    for c in reversed(v): p=X4[c]@p
    return p
def kernels(nm,W):
    if nm.startswith('acc'):
        K=[np.ones(len(W))]
        for p in P3: K+=list(np.array([vec(rel(p,v)) for v in W]).T)
        return np.array(K).T
    return np.array([[(-1.)**len(v) for v in W]]).T   # x=(-1,-1,-1), X=-c
def facial(blocks):
    out=[]
    for nm,W,B,keys,sg in blocks:
        K=B.T@kernels(nm,W); U,s,_=np.linalg.svd(K,full_matrices=True); r=int((s>1e-9).sum())
        out.append((nm,W,B@U[:,r:],keys,sg,r))
    return out
def assemble(blocks,n):
    rows=[];b=[];ks=[]
    for nm,W,B,keys,sg,r in blocks:
        N,k=B.shape;iu=[(i,j) for j in range(k) for i in range(j+1)]
        I=np.array([i for i,j in iu],int);J=np.array([j for i,j in iu],int);f=np.where(I==J,1.,np.sqrt(2))
        kk=keys.ravel();kk=np.where(kk<0,n,kk);order=np.argsort(kk,kind='stable');u,st=np.unique(kk[order],return_index=True);st=list(st)+[len(order)]
        D=np.zeros((len(iu),n+1))
        for a in range(len(u)):
            pos=order[st[a]:st[a+1]];rr,c=np.divmod(pos,N)
            G=B.T@(sp.csr_matrix((sg.ravel()[pos],(rr,c)),shape=(N,N))@B);D[:,u[a]]=G[I,J]*f
        D[abs(D)<1e-13]=0;rows.append(sp.csr_matrix(D));ks.append(k)
    return rows,ks
def tsolve(n1,n2,maxX,verbose=False):
    t0=time.time();var,blocks=build(n1,n2,maxX);n=len(var);fb=[b for b in facial(blocks) if b[2].shape[1]]
    rows,ks=assemble(fb,n)
    tr=np.zeros(n+1)
    for R,k in zip(rows,ks):
        d=[j*(j+3)//2 for j in range(k)]; tr+=np.asarray(R[d].sum(0)).ravel()
    q=np.zeros(n+1);q[0]=r6;q[1]=-3;q[n]=3-r6
    A=sp.csc_matrix(sp.vstack([sp.csr_matrix(tr)]+[-R for R in rows]));b=np.zeros(A.shape[0]);b[0]=1
    cones=[clarabel.ZeroConeT(1)]+[clarabel.PSDTriangleConeT(k) for k in ks]
    st=clarabel.DefaultSettings();st.verbose=verbose;st.max_threads=4
    sol=clarabel.DefaultSolver(sp.csc_matrix((n+1,n+1)),q,A,b,cones,st).solve()
    print(n1,n2,maxX,'blocks (size, kernel)',[(x[0],k,x[5]) for x,k in zip(fb,ks)],sol.status,'t = %.3e'%sol.obj_val,'%.1fs'%(time.time()-t0),flush=True)
    return var,fb,ks,sol,rows,q
if __name__=='__main__':
    for a in sys.argv[1:]: tsolve(*map(int,a.split(',')))
