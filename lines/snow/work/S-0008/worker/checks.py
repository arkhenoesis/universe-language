# 1. The rule "a rest of one partner": Ar+Bs = {0} + {A u: u<=r} + {B u: u<=s}. Exact check of grouping, 3 and 5 kinds.
# 2. Four kinds: is openness below 1 possible? (triangle rule, whole sizes, opposites with equal sizes; UNSAT is a statement about all such worlds.)
# 3. Odds instead of sets, only rests of size <=1 for A1+B1: AB = p A + q B + g and so on. Partial fractions: A = 1 + la/(t-a), ...
import random
from fractions import Fraction as F
from itertools import product
def rule(K,M):
    V=[(0,0)]+[(k,r) for k in range(K) for r in range(1,M+1)]
    def S(x,y):
        if not x[1]:return {y}
        if not y[1]:return {x}
        if x[0]==y[0]:return {(x[0],x[1]+y[1])}
        return {(0,0)}|{(x[0],u) for u in range(1,x[1]+1)}|{(y[0],u) for u in range(1,y[1]+1)}
    n=bad=0
    for x,y,z in product(V,repeat=3):
        n+=1;bad+=set().union(*(S(w,z) for w in S(x,y)))!=set().union(*(S(x,w) for w in S(y,z)))
    print("rest of one partner, %d kinds, sizes to %d: %d triples, grouping fails in %d"%(K,M,n,bad))
rule(3,5);rule(5,3)
import open_tables as o,inspect
src=inspect.getsource(o.solve).replace("range(3):\n            for b","range(K):\n            for b")
src=src.replace("def solve(M,w,alls,least=None,show=False)","def solveK(K,opp,M,w,least=None)").replace("for k in range(3)","for k in range(K)").replace("for a in range(3)","for a in range(K)").replace("range(a+1,3)","range(a+1,K)").replace("((0,1),(0,2))+(((1,2),) if alls else ())"," opp")
exec(src,o.__dict__)
print("three kinds again with the general program:",["yes" if o.solveK(3,((0,1),(0,2)),3,w) else "NO" for w in(F(99,100),F(1))],"(expect NO, yes)")
print("two kinds, openness 0:","yes" if o.solveK(2,((0,1),),5,F(0)) else "NO","(expect yes: the signs)")
for nm,opp in(("A-B, C-D",((0,1),(2,3))),("A-B, A-C, A-D",((0,1),(0,2),(0,3)))):
    for M in(3,4,5):print("four kinds, opposites %s, table to %d: openness"%(nm,M)," ".join("%s:%s"%(w,"yes" if o.solveK(4,opp,M,w) else "NO") for w in(F(1,2),F(99,100),F(1))),flush=True)
r=random.Random(2);kept=outer=mid=0;asso=0
while kept<20000:
    p=sorted(r.sample(range(0,40),3));l=[F(r.randint(-40,40)) for _ in p]
    val=lambda i,j:1+l[i]/(p[j]-p[i])          # value of function i at the pole of j = weight of j in the product i*j
    if 0 in l or any(val(i,j)<0 for i in range(3) for j in range(3) if i!=j):continue
    c=lambda i,j:1-val(i,j)-val(j,i)
    if c(0,1)>=0 and c(1,2)>=0:mid+=1
    outer+=c(0,2)>0;kept+=1
    if kept%400==0:                             # the product rule itself, at a random place
        t=F(101+kept);f=[1+l[i]/(t-p[i]) for i in range(3)];asso+=any(f[i]*f[j]!=val(j,i)*f[i]+val(i,j)*f[j]+c(i,j) for i in range(3) for j in range(3) if i!=j)
print("odds, partial fractions: %d cases with all weights of kinds >= 0; weight of 0 for the two outer poles positive in %d; product rule wrong in %d of 50"%(kept,outer,asso))
