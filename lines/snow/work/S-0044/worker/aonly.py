"""Slice C=1: only words in A. Settings even (sign +) and odd; Z+ = X, Z- must satisfy X + Z- ~ 0 modulo reversal.
Conditions: sqrt6+Z± - S_s >=0 (s product -+), c+Z± >=0."""
import sys,numpy as np,scipy.sparse as sp,clarabel,time
from collections import defaultdict
from sdp import words,red,par,rel,P3,sgn
cyc=[p for p in P3 if sgn[p]==1]
def o1(v): # cyclic relabelling, joint reversal (real symmetric operator)
    return min((len(x),x) for p in cyc for x in (rel(p,v),rel(p,v)[::-1]))[1]
odd=(1,0,2)
def solve(n1,n2,maxX=99,verbose=False):
    t0=time.time();var={}
    V=lambda k:var.setdefault(k,len(var))
    blocks=[]
    # accepted functional L (words, invariant under cyc and reversal), s=(-1,-1,-1): only parity-free
    # flips V4 permute b, so L for b=0 has no flip symmetry. Use one full block; cyc symmetry only.
    W=words(n1); ent=[]
    for j,v in enumerate(W):
        for i in range(j+1): ent.append([(V(('1',o1(red(W[i][::-1]+v)))),1.)])
    blocks.append((len(W),ent))
    # failed functional: L2(w) = t(w) - L(w) on V4-invariant words w. t is symmetric under w->reversal and (odd perm, A->-A)
    def t(w):
        im={}
        for p in P3:
            sg=sgn[p]**(len(w)%2)
            for x in (rel(p,w),rel(p,w)[::-1]):
                if im.setdefault(x,sg)!=sg: return None,0
        k=min(im); return k,im[k]
    cl=defaultdict(list)
    for w in words(n2):
        a=par(w); cl[min(a,tuple(1-x for x in a))].append(w)
    for k,ms in cl.items():
        if k not in ((0,0,0),(0,0,1)): continue
        ent=[]
        for j,v in enumerate(ms):
            for i in range(j+1):
                g=red(ms[i][::-1]+v); e=[]
                if len(g)<=maxX: 
                    e.append((V(('1',o1(g))),-1.)); T,s=t(g)
                    if s:e.append((V(('t',T)),float(s)))
                else: e.append((V(('2',o1(g))),1.))
                ent.append(e)
        blocks.append((len(ms),ent))
    n=len(var);q=np.zeros(n);q[var[('1',())]]+=np.sqrt(6);q[var[('1',(0,))]]+=3
    I=[0,0];J=[var[('t',())],var[('1',())]];D=[1.,-1.];b=[1.];r=1;cones=[clarabel.ZeroConeT(1)]
    for N,ent in blocks:
        c=0
        for j in range(N):
            for i in range(j+1):
                f=1. if i==j else np.sqrt(2)
                for vv,co in ent[c]: I.append(r);J.append(vv);D.append(-f*co)
                b.append(0.);r+=1;c+=1
        cones.append(clarabel.PSDTriangleConeT(N))
    A=sp.csc_matrix((D,(I,J)),shape=(r,n));st=clarabel.DefaultSettings();st.verbose=verbose;st.max_threads=4
    st.tol_gap_abs=st.tol_gap_rel=st.tol_feas=1e-9
    sol=clarabel.DefaultSolver(sp.csc_matrix((n,n)),q,A,np.array(b),cones,st).solve()
    print(n1,n2,maxX,'vars',n,'blocks',[N for N,_ in blocks],sol.status,'6c = %.6f %.6f'%(-6*sol.obj_val,-6*sol.obj_val_dual),'%.1fs'%(time.time()-t0),flush=True)
    return var,blocks,sol
if __name__=='__main__':
    for n1,n2 in ((2,2),(3,3),(4,4),(5,5),(6,6)): solve(n1,n2)
