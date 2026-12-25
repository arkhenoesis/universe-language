import sys,io,contextlib,numpy as np
sys.dont_write_bytecode=True;sys.path.insert(0,'.')
with contextlib.redirect_stdout(io.StringIO()):
    import converse as c
from fractions import Fraction
import mpmath as mp
mp.mp.dps=60
def exact_rank(L):
    "the same words in 60 digits: values of the diagonal words on each hidden state, columns scaled to 1"
    F=[mp.mpf(x) for x in np.linspace(-1.5,1.5,4)];cols=[]
    for u,d,a in L:
        u,d,a=map(mp.mpf,(u,d,a));U=lambda f:u*mp.e**(a*f);D=lambda f:d*mp.e**(-(1-a)*f)
        T=[D(g)*U(f) for f in F for g in F]+[U(g)-U(f) for f in F for g in F if f<g]+[D(k)*(D(g)-D(f))*U(k) for k in F[:2] for f in F for g in F if f<g]
        B=[T[0],T[5],T[16],T[21],T[22],T[-1]];S=[mp.mpf(1)]+T+[p*q for p in B for q in B]+[p*q*o for p in B[2:4] for q in B[2:4] for o in B]
        n=mp.sqrt(sum(x*x for x in S));cols.append([x/n for x in S])
    M=mp.matrix([[sum(x*y for x,y in zip(p,q)) for q in cols] for p in cols]);return mp.eigsy(M,eigvals_only=True)[0]
print("cases without full rank: hidden states, rank found, weight and label of each state, smallest eigenvalue in 60 digits (0 would mean: not separated)")
for i,(L,e) in enumerate(zip(c.L0,c.E)):
    if not e[0]:
        c.r=np.random.default_rng(i);k,_,_,_,p0=c.rebuild(len(L),L)
        ks=[]
        for j in range(20):c.r=np.random.default_rng(j);ks.append(c.rebuild(len(L),L)[0])
        print(len(L),"ranks over 20 other hidden tables",ks,[tuple(np.round(l,3)) for l in L],mp.nstr(exact_rank(L),5))
print("least of this number over all 400 cases:",mp.nstr(min(exact_rank(L) for L in c.L0),5))
