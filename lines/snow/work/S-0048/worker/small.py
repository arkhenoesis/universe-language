"""Smallest counterexample: part 1 without a bath (R1=0) as a limit; exact fractions; then small R1>0; second construction; lead's arrow.py."""
import numpy as np, sympy as sp, sys, os
from fractions import Fraction as Fr
from hunt2 import corrD
from extreme import exact
q=sp.Rational; out={'length':[]}   # logs: see logs.py (at r=1 the matrix logarithm in floats is not reliable)
vals=[q(1,20),q(1,10),q(1,5),q(1,4),q(1,3),q(1,2),1,2,3,4,5,10,20]
for kind in out:
  for g1 in vals:
    for g2 in vals:
      for R2 in (q(1,2),1,2,3,5,10,20):
        for p,r in ((0,1),(0,q(1,2)),(q(1,10),1),(q(1,10),q(9,10)),(q(1,4),q(3,4)),(q(1,5),q(1,2))):
          try: D=corrD([float(g1),float(g2)],[0.,float(R2)],float(r),1.,float(p),kind)
          except Exception: continue
          if np.isfinite(D[0]) and D[0]>1e-9: out[kind].append((D[0],(g1,g2),(0,R2),p,r))
  out[kind].sort(key=lambda b:-b[0]); print(kind,'R1=0: wrong sign (r>p, D>0):',len(out[kind])); seen=set()
  for b in out[kind]:
    if b[3:] not in seen: seen.add(b[3:]); print('   best for p,r =',b[3:],':',b[:3])
  ints=[b for b in out[kind] if all(sp.Integer(v)==v for v in b[1]+b[2])]; print('   whole-number rates:',ints[:3])
# second construction: Kronecker products and the reversed chain, Fractions, own elimination
def solve(M,B):
    n=len(M); M=[r[:]+s[:] for r,s in zip(M,B)]
    for i in range(n):
        j=next(k for k in range(i,n) if M[k][i]!=0); M[i],M[j]=M[j],M[i]; d=M[i][i]; M[i]=[x/d for x in M[i]]
        for k in range(n):
            if k!=i and M[k][i]!=0: c=M[k][i]; M[k]=[x-c*y for x,y in zip(M[k],M[i])]
    return [r[n:] for r in M]
def second(g,R,r,G,p):
    S=range(8); rate=[[Fr(0)]*8 for _ in S]     # state = q + 2 f1 + 4 f2
    for s in S:
        b=[s&1,s>>1&1,s>>2&1]
        rate[s][s^1]+=G*(1-p) if b[0] else G*p
        for k in (1,2):
            rate[s][s^(1<<k)]+=R[k-1]*((1-r) if b[k] else r)
            if b[k]!=b[0]: rate[s][s^1^(1<<k)]+=g[k-1]
    M=[[rate[j][i]-(sum(rate[i]) if i==j else 0) for j in S] for i in S]; M[7]=[Fr(1)]*8; pi=[x[0] for x in solve(M,[[Fr(0)]]*7+[[Fr(1)]])]
    rev=[[pi[j]*rate[j][i]/pi[i] for j in S] for i in S]
    def e10(w):   # flux * E(stay in 1 * next stay in 0)
        one=[s for s in S if s&1]; zero=[s for s in S if not s&1]
        def green(X,rhs): return solve([[ (sum(w[i]) if i==j else 0)-w[i][j] for j in X] for i in X],rhs)
        y=green(zero,[[Fr(1)]]*4); z=green(one,[[sum(w[i][j]*y[a][0] for a,j in enumerate(zero))] for i in one])
        return sum(pi[i]*z[a][0] for a,i in enumerate(one))
    flux=sum(pi[i]*rate[i][j] for i in S for j in S if i&1 and not j&1)
    return (e10(rate)-e10(rev))/flux
b=out['length'][0]; F=lambda z: Fr(sp.Rational(z).p,sp.Rational(z).q)
cases=[((5,q(1,5)),(q(1,10000),5),q(1,200),q(9,10))]
for b in out['length'][:1]+[x for x in out['length'] if x[3]>0][:1]+[x for x in out['length'] if x[3]==q(1,4)][:1]:
    for e in (0,q(1,10**6),q(1,10**5),q(1,10**4)): cases.append((b[1],(e,b[2][1]),b[3],b[4]))
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','orchestrator')); import arrow
for g,R,p,r in cases:
    e=exact(list(g),list(R),[r,r],1,p); D=float(e[0])/float(e[3]*e[4])**.5
    try: s=second([F(x) for x in g],[F(x) for x in R],F(r),Fr(1),F(p)); same=(Fr(int(sp.fraction(e[0])[0]),int(sp.fraction(e[0])[1]))==s)
    except ZeroDivisionError: same='(edge case, some state never visited)'
    try: L=arrow.arrow([float(x) for x in g],[float(x) for x in R],[float(r)]*2,1.,float(p),False)[0]
    except Exception as x: L=x
    print('g',g,'R',R,'p',p,'r',r,'| cov diff',e[0] if len(str(e[0]))<90 else float(e[0]),'| D',D,'| second way equal:',same,'| lead arrow.py:',L)
