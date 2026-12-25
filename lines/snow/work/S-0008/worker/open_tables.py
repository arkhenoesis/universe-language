# First look for S-0008. Three kinds A,B,C, whole sizes. x+y is a non-empty SET of values. Equal kinds: the one value with the added size.
# Order free, grouping free (sets equal), 0 neutral. "Triangle": no member of x+y is larger than |x|+|y|.
# Table: all sums with total <= M. With the triangle rule every inner sum of a triple with total <= M is again in the table, so
#   UNSAT here  =>  no such world with whole sizes at all;   SAT here  =>  nothing about whole worlds.
# Opposites asked for: 0 in A1+B1 and 0 in A1+C1 (and 0 in B1+C1 if "all"). Openness: diameter of x+y <= w*(|x|+|y|), distance |r-s| in one kind, r+s across.
import sys,time
from fractions import Fraction as F
from itertools import combinations_with_replacement as cwr
from pysat.solvers import Cadical153
from pysat.card import CardEnc
def world():
    "the rule 'every value up to the total': exact check of grouping on a table"
    M=6;V=[(0,0)]+[(k,r) for k in range(3) for r in range(1,M+1)]
    def S(x,y):
        if not x[1]:return {y}
        if not y[1]:return {x}
        if x[0]==y[0]:return {(x[0],x[1]+y[1])}
        return {v for v in V if v[1]<=x[1]+y[1]}
    bad=n=0
    for x in V:
        for y in V:
            for z in V:
                if x[1]+y[1]+z[1]<=M:n+=1;bad+=set().union(*(S(w,z) for w in S(x,y)))!=set().union(*(S(x,w) for w in S(y,z)))
    print("rule 'every value up to the total', 3 kinds, total <= %d: %d triples, grouping fails in %d"%(M,n,bad))
def solve(M,w,alls,least=None,show=False):
    V=[(0,0)]+[(k,r) for k in range(3) for r in range(1,M+1)];d=lambda a,b:abs(a[1]-b[1]) if a[0]==b[0] or not a[1] or not b[1] else a[1]+b[1]
    n=[0];s=Cadical153();nv=lambda:(n.__setitem__(0,n[0]+1),n[0])[1];X={}
    for a in range(3):
        for b in range(a+1,3):
            for r in range(1,M):
                for t in range(1,M-r+1):
                    z=[v for v in V if v[1]<=r+t];ids={v:nv() for v in z};X[(a,r),(b,t)]=ids;s.add_clause(list(ids.values()))
                    for i,p in enumerate(z):
                        for q in z[:i]:
                            if d(p,q)>w*(r+t):s.add_clause([-ids[p],-ids[q]])
    T=nv();s.add_clause([T])
    def m(z,x,y):
        if not x[1]:return T if z==y else -T
        if not y[1]:return T if z==x else -T
        if x[0]==y[0]:return T if z==(x[0],x[1]+y[1]) else -T
        if x>y:x,y=y,x
        return X[x,y].get(z,-T)
    An={}
    def AND(p,q):
        if -T in(p,q):return None
        if p==T:return q
        if q==T:return p
        k=(min(p,q),max(p,q))
        if k not in An:c=nv();An[k]=c;s.add_clause([-c,p]);s.add_clause([-c,q]);s.add_clause([c,-p,-q])
        return An[k]
    N=V[1:]
    for x,y,z in cwr(N,3):
        t=x[1]+y[1]+z[1]
        if t>M:continue
        L=[]
        for(p,q,r)in((x,y,z),(x,z,y),(y,z,x)):L.append({v:[c for c in(AND(m(w0,p,q),m(v,w0,r)) for w0 in V if w0[1]<=p[1]+q[1]) if c] for v in V if v[1]<=t})
        for v in L[0]:
            for i in range(3):
                for c in L[i][v]:s.add_clause([-c]+L[(i+1)%3][v])
    for a,b in((0,1),(0,2))+(((1,2),) if alls else ()):s.add_clause([X[(a,1),(b,1)][0,0]])
    if least is not None:
        al=[v for i in X.values() for v in i.values()];ce=CardEnc.atmost(al,least,top_id=n[0]);[s.add_clause(c) for c in ce.clauses]
    ok=s.solve()
    if not ok:return None
    mo=set(l for l in s.get_model() if l>0);return {k:[v for v in i if i[v] in mo] for k,i in X.items()}
nm=lambda v:"0" if not v[1] else "ABC"[v[0]]+str(v[1])
if __name__=="__main__":
    world()
    for alls in(0,1):
        for M in(3,4,5):
            t=time.time();res=[]
            for w in(F(1,2),F(99,100),F(1),F(5,4),F(4,3),F(3,2),F(8,5),F(5,3),F(199,100),F(2)):
                if time.time()-t>40:break
                res.append("%s:%s"%(w,"yes" if solve(M,w,alls) else "NO"))
            print("opposites %s, table to %d, openness at most w possible? %s"%("in all pairs" if alls else "A-B, A-C",M," ".join(res)),flush=True)
    for alls in(0,1):
        for M in(3,4):
            hi=sum(map(len,solve(M,F(2),alls).values()));best=None;t=time.time()
            while time.time()-t<30:
                q=solve(M,F(2),alls,hi)
                if not q:break
                best=q;hi=sum(map(len,q.values()))-1
            print("\nfewest members in all sums, opposites %s, table to %d%s:"%("in all pairs" if alls else "A-B, A-C",M,"" if not q else " (search cut)"));print("; ".join(nm(k[0])+"+"+nm(k[1])+"={"+" ".join(map(nm,v))+"}" for k,v in best.items()),flush=True)
