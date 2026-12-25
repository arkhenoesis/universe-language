"""Critic 2, S-0003. Finite tables of sums that are SETS, n kinds, whole sizes, everything with total size <= N.
SAT, every table is covered. Conditions: 0 changes nothing; equal kinds give the one added value; sums are non-empty;
(x+y)+z = x+(y+z) as sets for all triples with total <= N; "0 in x+y" exactly if "0 in y+x"; no value has two opposites;
every value of size <= M has an opposite y with |x|+|y| <= N.   Extra (needed to stay inside the table): sizes in x+y are <= |x|+|y|.
wide=True: sizes in x+y may be anything up to N; a grouping that leaves the table is then not judged.
free=True: opposites need not be unique (control, must be possible for three kinds)."""
import itertools, sys, time
from pysat.solvers import Cadical153
def solve(n,N,M,free=False,wide=False):
    vals=[(0,0)]+[(k,r) for k in range(n) for r in range(1,N+1)]
    c=itertools.count(1); S=Cadical153(); add=S.add_clause; T=next(c); add([T]); F=-T; V={}
    for x in vals:
        for y in vals:
            t=x[1]+y[1]
            if t>N: continue
            ws=[w for w in vals if w[1]<=(N if wide else t)]
            if x[1]==0: d={w:T if w==y else F for w in ws}
            elif y[1]==0: d={w:T if w==x else F for w in ws}
            elif x[0]==y[0]: d={w:T if w==(x[0],t) else F for w in ws}
            else: d={w:next(c) for w in ws}; add(list(d.values()))
            V[x,y]=d
    z0=(0,0); nz=vals[1:]
    for x in nz:
        ys=[y for y in nz if x[1]+y[1]<=N]
        for y in ys: add([-V[x,y][z0],V[y,x][z0]])
        if x[1]<=M: add([V[x,y][z0] for y in ys] or [F])
        if not free:
            for y,q in itertools.combinations(ys,2): add([-V[x,y][z0],-V[x,q][z0]])
    memo={}
    def both(a,b):
        if a==F or b==F: return F
        if a==T: return b
        if b==T: return a
        k=(min(a,b),max(a,b))
        if k not in memo:
            m=memo[k]=next(c); add([-m,a]); add([-m,b]); add([m,-a,-b])
        return memo[k]
    for x,y,z in itertools.product(nz,repeat=3):
        t=x[1]+y[1]+z[1]
        if t>N or x[0]==y[0]==z[0]: continue
        for w in vals:
            if w[1]>(N if wide else t): continue
            L=[both(a,V[u,z][w]) for u,a in V[x,y].items() if w in V.get((u,z),())]; R=[both(a,V[x,u][w]) for u,a in V[y,z].items() if w in V.get((x,u),())]
            oL=[a for u,a in V[x,y].items() if (u,z) not in V and a!=F]; oR=[a for u,a in V[y,z].items() if (x,u) not in V and a!=F]
            for P,Q in ((L,R+oR),(R,L+oL)):
                for p in P:
                    if p!=F: add([-p]+Q)
    ok=S.solve(); opp=None
    if ok:
        m=set(S.get_model()); opp={x:[y for y in nz if x[1]+y[1]<=N and V[x,y][z0] in m] for x in nz}
    S.delete(); return ok,opp
f=lambda v:'ABCDEF'[v[0]]+str(v[1])
t0=time.time()
print('n kinds, totals up to N; largest M so that all values of size <= M can have an opposite in the table (M <= N-1)')
for wide,plan in ((False,((2,range(2,8)),(3,range(2,9)),(4,range(2,6)),(5,range(2,4)))),(True,((3,range(2,7)),))):
    print('sizes in x+y '+('up to N, groupings that leave the table not judged' if wide else 'at most |x|+|y|'))
    for n,Ns in plan:
      for N in Ns:
        best=0; bo=None
        for M in range(1,N):
            ok,o=solve(n,N,M,wide=wide)
            if not ok: break
            best,bo=M,o
        print('n=%d N=%d  largest M = %d   '%(n,N,best),' '.join(f(x)+'~'+'/'.join(map(f,y)) for x,y in (bo or {}).items() if y),'  %.0fs'%(time.time()-t0),flush=True)
print('control, opposites not unique, n=3:',[(N,M,solve(3,N,M,True)[0]) for N in (4,5) for M in (1,N//2,N-1)])
