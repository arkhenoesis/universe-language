"""Critic 2, S-0002: the classical twin. Does every set of classical lists have a best (majorizing) joint table?
A best table exists iff one table reaches the largest possible sum of its k greatest cells for every k at once."""
import itertools, time
import numpy as np
from scipy.optimize import linprog
t0=time.time(); rng=np.random.default_rng(11)
def corners(ms):
    """all corners of the set of joint tables with margins ms (small sizes only)"""
    cells=list(itertools.product(*[range(len(m)) for m in ms])); rows=[];rhs=[]
    for i,m in enumerate(ms):
        for a in range(len(m)-(i>0)): rows.append([c[i]==a for c in cells]); rhs.append(m[a])
    A=np.array(rows,float); b=np.array(rhs); out=[]
    B=np.array(list(itertools.combinations(range(len(cells)),len(A)))); M=np.moveaxis(A[:,B],1,0)
    ok=abs(np.linalg.det(M))>1e-9; x=np.linalg.solve(M[ok],np.broadcast_to(b,(ok.sum(),len(b)))[...,None])[...,0]
    good=(x>-1e-12).all(1); full=np.zeros((good.sum(),len(cells))); full[np.arange(good.sum())[:,None],B[ok][good]]=x[good]
    return -np.sort(-full,axis=1)
def has_best(ms):
    s=np.cumsum(corners(ms),1); m=s.max(0)          # sums of the k greatest are convex, so the maxima sit at corners;
    return (s>=m-1e-9).all(1).any(), s                # a best table, if any, may be taken at a corner: a best inner point is a mean of corners, each then equally good
for name,d,N in (("2 x 2",(2,2),2000),("2 x 3",(2,3),2000),("3 x 3",(3,3),300),("2 x 2 x 2",(2,2,2),2000)):
    no=0; ex=None
    for _ in range(N):
        ms=[np.sort(rng.dirichlet(np.ones(k)))[::-1] for k in d]; ok,s=has_best(ms)
        if not ok: no+=1; ex=ex or ms
    print(name,"random lists",N,"without a best joint table",no, "" if ex is None else "example "+str([m.round(3).tolist() for m in ex]))
print("fully mixed 2 x 3 has a best table:",has_best([np.ones(2)/2,np.ones(3)/3])[0])
for ms in ([(.6,.4),(.6,.4),(.6,.4)],[(.5,.5),(.6,.2,.2)],[(.6,.4),(.5,.3,.2)],[(.7,.3),(.4,.3,.3)]):
    ok,s=has_best([np.array(m) for m in ms]); 
    if not ok: print("no best:",ms,"greatest cell",s[:,0].max().round(3),"greatest two",s[:,1].max().round(3))
print("seconds",round(time.time()-t0,1))
for n10 in itertools.combinations_with_replacement(range(5,0,-1),3):     # a round example with three two-state lists
    ms=[np.array([10-a,a])/10 for a in n10]; ok,s=has_best(ms)
    if not ok: print("three two-state lists, v =",np.array(n10)/10,"no best; greatest cell",s[:,0].max().round(2),"greatest two",s[:,1].max().round(2)); 
    if not ok:
        x=np.diff(np.insert(s,0,0,axis=1),axis=1); print("   tables that reach one of them:",sorted({tuple((y+0).round(2)) for y,c in zip(x,s) if any(abs(c-s.max(0))[:3]<1e-9)},reverse=True)[:6]); break
