"""World "the larger one wins": equal kinds a_r+a_s=a_max(r,s); different sizes: the larger one alone;
different kinds of the same size r: 0, both partners, and every value of size below r.
Checks: grouping, order, neutral 0, opposites, reach max d(x, z) for z in x+y against 2|y|, condition (K)."""
from itertools import product
def world(n,N):
    V=[(0,0)]+[(k,s) for k in range(1,n+1) for s in range(1,N+1)]
    def add(x,y):
        if x[1]!=y[1]: return frozenset([max(x,y,key=lambda v:v[1])])
        if x[0]==y[0]: return frozenset([x])
        return frozenset([x,y]+[v for v in V if v[1]<x[1]])
    d=lambda x,y: abs(x[1]-y[1]) if x[0]==y[0] else x[1]+y[1]
    S=lambda X,Y: frozenset().union(*(add(a,b) for a in X for b in Y))
    o=(0,0)
    g=sum(S(add(x,y),[z])!=S([x],add(y,z)) for x,y,z in product(V,repeat=3))
    c=sum(add(x,y)!=add(y,x) for x,y in product(V,repeat=2))
    e=sum(add(x,o)!={x} for x in V); opp=all(any(o in add(x,y) for y in V) for x in V)
    reach=max(d(x,z)-2*y[1] for x,y in product(V,repeat=2) for z in add(x,y))
    K=all(add((k,r),y)=={(k,r)} for y in V for k in range(1,n+1) for r in range(y[1]+1,N+1))
    return len(V)**3,g,c,e,opp,reach,K
print("kinds sizes | triples, grouping failures, order failures, 0 failures, all have opposites, max(reach-2|y|), (K)")
for n,N in((2,5),(3,5),(4,5),(5,4)): print(n,N,"|",*world(n,N))
