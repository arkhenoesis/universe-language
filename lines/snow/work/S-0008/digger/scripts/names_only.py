"""Kinds without sizes: a+a={a}; a+b={0,a,b} for different kinds; 0 changes nothing.
Is grouping free?  Second rule (sizes that keep the larger one, as in tropical sums):
a_r+a_s=a_max; different kinds, r>s: a_r; r=s: 0 and all values of the two kinds up to r
 or (wide) 0 and all values of every kind up to r (strictly smaller for other kinds)."""
from itertools import product
def free(V,add):
    def S(X,Y): return frozenset().union(*(add(x,y) for x in X for y in Y))
    bad=0
    for x,y,z in product(V,repeat=3): bad+= S(add(x,y),{z})!=S({x},add(y,z))
    return bad,len(V)**3
for n in(2,3,4,5):
    V=[0]+[(k,1) for k in range(n)]
    f=lambda x,y: frozenset([y]) if x==0 else frozenset([x]) if y==0 or x==y else frozenset([0,x,y])
    print("names only, kinds",n,"failures",free(V,f))
def trop(n,N,wide):
    V=[0]+[(k,s) for k in range(n) for s in range(1,N+1)]
    def f(x,y):
        if x==0: return frozenset([y])
        if y==0: return frozenset([x])
        (a,r),(b,s)=x,y
        if a==b: return frozenset([(a,max(r,s))])
        if r!=s: return frozenset([x if r>s else y])
        R={0,x,y}|{(k,u) for k in(range(n) if wide else(a,b)) for u in range(1,r)}
        return frozenset(R)
    return free(V,f)
for n in(2,3,4): print("larger one wins, kinds",n,"two kinds only",trop(n,4,False),"| every kind below",trop(n,4,True))
