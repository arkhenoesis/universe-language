"""Critic 2, S-0002. Two roads that do not use the worker's or the orchestrator's programs.
1 Klyachko's printed list for 2 x 3 (quant-ph/0409113, A.3.1; klyachko_2x3.json, columns mu1 mu2 | lambda1..3 | nu1..6,
  mu.x + lambda.y <= nu.z) as a linear programme: which spectra can a whole have?
(climb.py: a third road, wholes made by operator scaling)
3 Characters of S6: (3,3) x (2,2,2)."""
import json, itertools, time
import numpy as np
from fractions import Fraction as F
from scipy.optimize import linprog
t0=time.time(); rng=np.random.default_rng(5); K=np.array(json.load(open('klyachko_2x3.json')),float)
Hb=lambda e:float(-(e[e>1e-12]*np.log2(e[e>1e-12])).sum())
order=np.zeros((6,6))
for i in range(5): order[i,i]=-1; order[i,i+1]=1
order[5,5]=-1
def poly(mu,la): return np.vstack([-K[:,5:],order]), np.concatenate([-(K[:,:2]@mu+K[:,2:5]@la),np.zeros(6)])
def spec(r): return np.sort(np.linalg.eigvalsh(r))[::-1]
def parts(r): t=r.reshape(2,3,2,3); return np.einsum('ajbj->ab',t),np.einsum('iaib->ab',t)
# is the list copied rightly? every random state must obey it, and it must be tight somewhere
low=np.full(len(K),9.)
for _ in range(6000):
    k=int(rng.integers(1,7)); g=(rng.normal(size=(6,k))+1j*rng.normal(size=(6,k)))*np.exp(-rng.exponential(1.5,k)); r=g@g.conj().T; r/=np.trace(r).real
    A,B=parts(r); low=np.minimum(low,K[:,5:]@spec(r)-K[:,:2]@spec(A)-K[:,2:5]@spec(B))
print("1 list: lines",len(K),"smallest slack over 6000 random wholes",round(low.min(),6))
mu,la=np.full(2,.5),np.full(3,1/3); A,b=poly(mu,la)
# corners of the set of possible spectra for both parts fully mixed
keep=list(range(len(A)))
for i in range(len(A)):                                  # drop lines that follow from the others
    k=[j for j in keep if j!=i]; r=linprog(-A[i],A_ub=A[k],b_ub=b[k],A_eq=np.ones((1,6)),b_eq=[1],bounds=(-9,9))
    if r.status==0 and -r.fun<=b[i]+1e-9: keep=k
A,b=A[keep],b[keep]; print("  lines that matter for fully mixed parts",len(A))
V=set(); C=np.array(list(itertools.combinations(range(len(A)),5)))
for ch in np.array_split(C,40):
    M=np.concatenate([A[ch],np.ones((len(ch),1,6))],1); R0=np.concatenate([b[ch],np.ones((len(ch),1))],1)
    ok=abs(np.linalg.det(M))>1e-6; x=np.linalg.solve(M[ok],R0[ok][...,None])[...,0]
    for y in x[(x@A.T<=b+1e-9).all(1)]: V.add(tuple(np.round(y,6)+0))
for v in sorted(V,key=lambda v:Hb(np.array(v)))[:4]: print("  corner",[str(F(x).limit_denominator(60)) for x in v],"entropy",round(Hb(np.array(v)),4))
print("  corners",len(V),"least entropy over all wholes",round(min(Hb(np.array(v)) for v in V),4))
def best(mu,la):
    A,b=poly(mu,la); m=[]
    for k in range(1,6):
        c=np.zeros(6); c[:k]=-1; r=linprog(c,A_ub=A,b_ub=b,A_eq=np.ones((1,6)),b_eq=[1],bounds=(0,1)); m.append(-r.fun)
    x=np.diff([0]+m+[1]); return (A@x<=b+1e-7).all(),x,m
print("  largest first, first two, ...:",np.round(best(mu,la)[2],4),"one whole reaches all:",best(mu,la)[0])
no=0; N=500; miss=[]
for _ in range(N):
    m0,l0=np.sort(rng.dirichlet([1,1]))[::-1],np.sort(rng.dirichlet([1,1,1]))[::-1]; ok,x,_m=best(m0,l0)
    A1,b1=poly(m0,l0); d=(A1@x-b1).max()
    if d>1e-6: no+=1; miss.append(d)
print("  random 2 x 3 spectra (flat draw):",N,"no best whole in",no,"smallest and largest violation there",round(min(miss),5),round(max(miss),3))
# 3 Murnaghan-Nakayama
from functools import lru_cache
from math import factorial
@lru_cache(None)
def chi(l,m):
    if not m: return 1
    n=len(l); beta=[l[i]+n-1-i for i in range(n)]; out=0
    for i,x in enumerate(beta):
        y=x-m[0]
        if y>=0 and y not in beta:
            s=sum(y<z<x for z in beta); nb=sorted(beta[:i]+beta[i+1:]+[y],reverse=True); out+=(-1)**s*chi(tuple(nb[j]-(n-1-j) for j in range(n)),m[1:])
    return out
def prt(n,m): 
    if n==0: yield (); return
    for a in range(min(n,m),0,-1):
        for r in prt(n-a,a): yield (a,)+r
P=list(prt(6,6))
def z(m):
    r=1
    for a in set(m): r*=a**m.count(a)*factorial(m.count(a))
    return r
print("3 (3,3) x (2,2,2) in S6 contains",{p:int(c) for p in P if (c:=sum(F(chi((3,3),m)*chi((2,2,2),m)*chi(p,m),z(m)) for m in P))})
print("seconds",round(time.time()-t0,1))
