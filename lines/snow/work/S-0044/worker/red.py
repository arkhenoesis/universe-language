"""Reduced problem, one free algebra: letters a0,a1,a2 (squares 1), S=a0+a1+a2.
Find X = sum of words v with odd counts of every letter and v reversed = (transposition of letters)(v), S3-symmetric, with
  sqrt6 + X - S >= 0,   c + X >= 0 (then also c - X >= 0),   c minimal.   (By sign flips the first holds for all 4 outcomes b.)
Moment form, reduced by S3."""
import sys,numpy as np,scipy.sparse as sp,clarabel,time,pickle
from sdp import words,red,par,rel,P3,sgn
def o(v): return min((len(x),x) for p in P3 for x in (rel(p,v),rel(p,v)[::-1]))[1]
def allowed(v):
    return len(v)%2==1 and par(v)==(1,1,1) and any(sgn[p]==-1 and rel(p,v)==v[::-1] for p in P3)
def s3basis(W):
    """symmetry-adapted bases (columns) for S3 acting on list of words: trivial, sign, and one partner of the 2-dim irrep"""
    idx={w:i for i,w in enumerate(W)}; seen=set(); T=[];Sg=[];E=[]
    n=len(W)
    for w in W:
        if w in seen: continue
        orb=[rel(p,w) for p in P3]; seen|=set(orb)
        if len(set(orb))==1: v=np.zeros(n);v[idx[w]]=1;T.append(v);continue
        def comb(c): 
            v=np.zeros(n)
            for q,x in zip(orb,c): v[idx[q]]+=x
            return v
        # right regular action: group element g sends w_p -> w_{gp}
        T.append(comb([1]*6))
        s=comb([sgn[p] for p in P3])
        if np.linalg.norm(s)>1e-9: Sg.append(s)
        # 2-dim irrep, matrix elements D(p)[0,j], partner 0 fixed by swapping letters 0,1
        B=np.array([[1,-1,0],[1,1,-2]])/np.array([[2**.5],[6**.5]])
        L=[]
        for j in range(2):
            c=[(B@np.eye(3)[:,list(p)]@B.T)[1,j] for p in P3]  # partner symmetric under swap 0,1
            L.append(comb(c))
        M=np.array(L)
        U,s,V=np.linalg.svd(M,full_matrices=False)
        E+= [V[i] for i in range(2) if s[i]>1e-9]
    f=lambda L:np.array([v/np.linalg.norm(v) for v in L]).T if L else np.zeros((n,0))
    return f(T),f(Sg),f(E)
def build(n1,n2,maxX):
    var={};V=lambda k:var.setdefault(k,len(var)); V(('L',()));V(('L',(0,)))
    blocks=[]
    W=words(n1); N=len(W); keys=np.array([[V(('L',o(red(u[::-1]+v)))) for v in W] for u in W]); sg=np.ones((N,N))
    for nm,B in zip('TSE',s3basis(W)): blocks.append(('acc'+nm,W,B,keys,sg))
    cl={}
    for w in words(n2): a=par(w); cl.setdefault(min(a,tuple(1-x for x in a)),[]).append(w)
    ONE=-1
    for k in ((0,0,0),(0,0,1)):
        W=cl.get(k,[]);N=len(W)
        if not N: continue
        keys=np.zeros((N,N),int);sg=np.ones((N,N))
        for i,u in enumerate(W):
            for j,v in enumerate(W):
                g=red(u[::-1]+v)
                if g==(): keys[i,j]=ONE
                elif allowed(g) and len(g)<=maxX: keys[i,j]=V(('L',o(g)));sg[i,j]=-1
                else: keys[i,j]=V(('F',o(g)))
        if k==(0,0,0): bs=list(zip('TSE',s3basis(W)))
        else:
            idx={w:i for i,w in enumerate(W)};sw=(1,0,2);P=np.zeros((N,N))
            for w in W:P[idx[rel(sw,w)],idx[w]]=1
            w_,U=np.linalg.eigh(P); bs=[('+',U[:,w_>0]),('-',U[:,w_<0])]
        for nm,B in bs: 
            if B.shape[1]: blocks.append(('fail%d'%k[2]+nm,W,B,keys,sg))
    return var,blocks
def solve(n1,n2,maxX,tol=1e-10,verbose=False,wt=np.sqrt(6),quiet=False):
    t0=time.time();var,blocks=build(n1,n2,maxX);n=len(var)
    q=np.zeros(n);q[0]=wt;q[1]=-3
    rows=[];b=[];cones=[]
    for nm,W,B,keys,sg in blocks:
        N,k=B.shape;iu=[(i,j) for j in range(k) for i in range(j+1)]
        I=np.array([i for i,j in iu]);J=np.array([j for i,j in iu]);f=np.where(I==J,1.,np.sqrt(2))
        # sum_{u,v} B[u,i]B[v,j] M[u,v]
        R=sp.lil_matrix((len(iu),n)); BB=np.zeros(len(iu))
        ks=keys.ravel(); order=np.argsort(ks,kind='stable'); u,st=np.unique(ks[order],return_index=True); st=list(st)+[len(order)]
        D=np.zeros((len(iu),len(u)))
        for a in range(len(u)):
            pos=order[st[a]:st[a+1]]; r,c=np.divmod(pos,N)
            M=sp.csr_matrix((sg.ravel()[pos],(r,c)),shape=(N,N)); G=B.T@(M@B); D[:,a]=G[I,J]*f
        D[abs(D)<1e-13]=0
        m=u>=0; BB+=D[:,~m].sum(1); C=sp.coo_matrix(D[:,m]); rows.append(sp.coo_matrix((-C.data,(C.row,u[m][C.col])),shape=(len(iu),n)))
        b.append(BB);cones.append(clarabel.PSDTriangleConeT(k))
    A=sp.csc_matrix(sp.vstack(rows));b=np.concatenate(b)
    st=clarabel.DefaultSettings();st.verbose=verbose;st.max_threads=4;st.tol_gap_abs=st.tol_gap_rel=st.tol_feas=tol
    sol=clarabel.DefaultSolver(sp.csc_matrix((n,n)),q,A,b,cones,st).solve()
    if not quiet: print(n1,n2,maxX,'vars',n,'blocks',[(x[0],x[2].shape[1]) for x in blocks],sol.status,'6c = %.8f %.8f'%(-6*sol.obj_val,-6*sol.obj_val_dual),'%.1fs'%(time.time()-t0),flush=True)
    return var,blocks,sol,A,b,q
if __name__=='__main__':
    print('target',18-6*np.sqrt(6))
    for a in sys.argv[1:]: solve(*map(int,a.split(',')))
