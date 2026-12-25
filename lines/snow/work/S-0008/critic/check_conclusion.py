"""Critic 2, on the conclusion of S-0008. Exact, whole sizes.
1 "remainder world": different kinds give every value (any kind) of size <= total with size = total modulo m (0 has size 0). Equal kinds add.
2 rest rule, whole partner left out ("part" read as a true part).
3 plain arrows on a grid with Euclidean length: no answer larger than the total, every value cancels, one sure answer, endlessly many kinds."""
from itertools import product
import math
def world(rule,kinds,M):
    V=[0]+[(k,r) for k in range(kinds) for r in range(1,M+1)]
    def add(x,y):
        if x==0:return {y}
        if y==0:return {x}
        return {(x[0],x[1]+y[1])} if x[0]==y[0] else rule(x,y,kinds)
    bad=0;n=0;ex=None;empty=0
    for x,y in product(V,V): empty+=not add(x,y)
    for x,y,z in product(V,repeat=3):
        n+=1;l=set().union(*[add(u,z) for u in add(x,y)]);r=set().union(*[add(x,u) for u in add(y,z)])
        if l!=r: bad+=1;ex=ex or(x,y,z,sorted(map(str,l)),sorted(map(str,r)))
    opp=all(any(0 in add(x,(k,s)) for k in range(kinds) for s in range(1,60)) for x in V[1:])
    return n,bad,empty,opp,ex,add
def rem(m):
    def f(x,y,K):
        t=x[1]+y[1];o=set()
        for u in range(t%m,t+1,m): o|={0} if u==0 else {(k,u) for k in range(K)}
        return o
    return f
for K in(3,4):
    for m in(2,3,5,7):
        n,b,e,o,ex,add=world(rem(m),K,5);print("remainder world, kinds",K,"m",m,"triples",n,"grouping fails",b,"empty sums",e,"all have opposites",o,"| A1+B1 =",sorted(map(str,add((0,1),(1,1)))))
true=lambda x,y,K:{0}|{(x[0],u) for u in range(1,x[1])}|{(y[0],u) for u in range(1,y[1])}
print("rest rule, whole partner left out:",world(true,3,4)[:5])
