"""Linear (dual) SDP for the line. Letters A1..A3, C1..C3, squares 1, A commutes with C.
Find X (same for all settings up to relabelling and sign), zero mean for real independent sources, with
   sqrt6 + X - S0 >= 0   (accepted; S0 = -(A1C1+A2C2+A3C3), outcome b=0, setting h=identity)
   c     + X      >= 0   (failed)
and smallest c. Solved in moment form (functionals L1 accepted, L2 failed, L1+L2 has the symmetric form)."""
import sys, itertools, numpy as np, scipy.sparse as sp, clarabel, time, pickle
from collections import defaultdict
P3=list(itertools.permutations((0,1,2)))
sgn={p:round(np.linalg.det(np.eye(3)[list(p)])) for p in P3}
def red(w):
    o=[]
    for c in w:
        if o and o[-1]==c: o.pop()
        else: o.append(c)
    return tuple(o)
def words(n):
    out=[()];last=[()]
    for _ in range(n):
        last=[w+(c,) for w in last for c in range(3) if not w or w[-1]!=c]; out+=last
    return out
def par(w): return tuple(w.count(c)%2 for c in range(3))
def rel(p,w): return tuple(p[c] for c in w)
from functools import lru_cache
@lru_cache(None)
def orb1(v,w):   # orbit rep: diagonal S3, joint reversal, swap
    best=None
    for p in P3:
        a,b=rel(p,v),rel(p,w)
        for x,y in ((a,b),(a[::-1],b[::-1]),(b,a),(b[::-1],a[::-1])):
            k=(len(x)+len(y),x,y)
            if best is None or k<best: best=k
    return best[1:]
@lru_cache(None)
def orbT(v,w):   # rep and sign under S3 x S3 (sign for odd words), separate reversals, swap; sign 0 if it cancels
    s=len(v)%2; im={}
    for p in P3:
        for q in P3:
            sg=(sgn[p]*sgn[q]) if s else 1
            a,b=rel(p,v),rel(q,w)
            for a2 in (a,a[::-1]):
                for b2 in (b,b[::-1]):
                    for k in ((a2,b2),(b2,a2)):
                        if im.setdefault(k,sg)!=sg: return None,0
    k=min(im,key=lambda z:(len(z[0])+len(z[1]),z)); return k,im[k]
def inv2(v,w):   # invariant under the larger sign group
    a,b=par(v),par(w); return a==b and a in((0,0,0),(1,1,1))
def problem(mons1,mons2,wt=np.sqrt(6)):
    """variables: L1(orbits), t(orbits)."""
    var={}
    def V(k): return var.setdefault(k,len(var))
    V(('1',orb1((),()))); 
    blocks=[]
    cl=defaultdict(list)
    for v,w in mons1: cl[tuple((np.array(par(v))+par(w))%2)].append((v,w))
    for k in ((0,0,0),(1,1,1),(1,0,0),(1,1,0)):
        ms=cl.get(k,[])
        if ms:
            ent=[]
            for j,(v,w) in enumerate(ms):
                for i in range(j+1):
                    a,b=ms[i]; g=(red(a[::-1]+v),red(b[::-1]+w)); ent.append([(V(('1',orb1(*g))),1.)])
            blocks.append(('acc',k,ms,ent))
    cl=defaultdict(list)
    for v,w in mons2:
        a=np.array(par(v));b=np.array(par(w))
        # flips group: V4 x V4 x joint: class = (a mod 111, b mod 111, total parity)
        f=lambda a:min(tuple(a),tuple(1-a))
        s=(tuple(a)!=f(a))^(tuple(b)!=f(b))
        cl[(f(a),f(b),bool(s))].append((v,w))
    # reps under diagonal S3 and swap
    seen=set()
    for k in sorted(cl):
        ims=[]
        for p in P3:
            q=lambda t:tuple(t[p[i]] for i in range(3)); ims+= [(q(k[0]),q(k[1]),k[2]),(q(k[1]),q(k[0]),k[2])]
        r=min(ims)
        if r in seen: continue
        seen.add(r); ms=cl[k]; ent=[]
        for j,(v,w) in enumerate(ms):
            for i in range(j+1):
                a,b=ms[i]; g=(red(a[::-1]+v),red(b[::-1]+w)); assert inv2(*g)
                e=[(V(('1',orb1(*g))),-1.)]; o,s=orbT(*g)
                if s: e.append((V(('t',o)),float(s)))
                ent.append(e)
        blocks.append(('fail',k,ms,ent))
    return var,blocks
def solve(mons1,mons2,wt=np.sqrt(6),verbose=False,tol=1e-9):
    t0=time.time(); var,blocks=problem(mons1,mons2,wt); n=len(var)
    print('vars',n,'blocks',[(b[0],len(b[2])) for b in blocks],flush=True)
    # maximise L1(S0) - wt L1(1), L2(1)=1.   s = M(x) in PSD
    q=np.zeros(n); q[var[('1',orb1((),()))]]+=wt
    q[var[('1',orb1((0,),(0,)))]]+=3    # -L1(S0)= 3 L1(A1C1)
    I,J,D=[],[],[]; r=0; b=[1.]; 
    I+= [0,0];J+=[var[('t',((),()))],var[('1',((),()))]];D+=[1.,-1.]; r=1; cones=[clarabel.ZeroConeT(1)]
    for typ,k,ms,ent in blocks:
        N=len(ms);c=0
        for j in range(N):
            for i in range(j+1):
                f=1. if i==j else np.sqrt(2)
                for vv,co in ent[c]: I.append(r);J.append(vv);D.append(-f*co)
                b.append(0.);r+=1;c+=1
        cones.append(clarabel.PSDTriangleConeT(N))
    A=sp.csc_matrix((D,(I,J)),shape=(r,n))
    st=clarabel.DefaultSettings(); st.verbose=verbose; st.max_threads=4
    st.tol_gap_abs=st.tol_gap_rel=st.tol_feas=tol
    sol=clarabel.DefaultSolver(sp.csc_matrix((n,n)),q,A,np.array(b),cones,st).solve()
    print(sol.status,'c =',-sol.obj_val,'dualobj',-sol.obj_val_dual,'6c =',-6*sol.obj_val,'time %.1f'%(time.time()-t0),flush=True)
    return var,blocks,sol
def pairs(f,n=4): 
    W=words(n); return [(v,w) for v in W for w in W if f(v,w)]
SETS={'2x2':lambda v,w:max(len(v),len(w))<=2,'3x3':lambda v,w:max(len(v),len(w))<=3,
 'sum3':lambda v,w:len(v)+len(w)<=3,'sum4':lambda v,w:len(v)+len(w)<=4,'sum5':lambda v,w:len(v)+len(w)<=5,
 'diag2':lambda v,w:v==w and len(v)<=2,'diag3':lambda v,w:v==w and len(v)<=3,'diag4':lambda v,w:v==w,
 'sum6':lambda v,w:len(v)+len(w)<=6}
if __name__=='__main__':
    print('target',3-np.sqrt(6),18-6*np.sqrt(6))
    for a in sys.argv[1:]:
        print(a); m=pairs(SETS[a]); solve(m,m)
