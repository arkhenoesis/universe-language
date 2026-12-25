"""Critic 2: own counterexample search for theorems A, B, E, F, written from the statements only.
Method differs from the other programs: multiset rewriting (merge any two partial results), not trees by count vector."""
import itertools, random, sys, time
from fractions import Fraction as F
T0=time.time(); rng=random.Random(20261225)
def add(a,b):
    if a[1]==0: return b
    if b[1]==0: return a
    if a[0]==b[0]: return (a[0],a[1]+b[1])
    d=a[1]-b[1]
    return (0,0) if d==0 else ((a[0],d) if d>0 else (b[0],-d))
def norm(x): return (0,0) if x[1]==0 else x
def reach(items, memo):
    """all ends by merging any two members of the multiset"""
    key=tuple(sorted(items))
    if len(key)==1: return frozenset(key)
    if key in memo: return memo[key]
    out=set(); seen=set()
    for i,j in itertools.combinations(range(len(key)),2):
        if (key[i],key[j]) in seen: continue
        seen.add((key[i],key[j]))
        out|=reach(key[:i]+key[i+1:j]+key[j+1:]+(norm(add(key[i],key[j])),),memo)
    memo[key]=frozenset(out); return memo[key]
def fold(items):
    """one running total, every order"""
    out=set(); st={((0,0),tuple(sorted(items)))}
    while st:
        nx=set()
        for c,rest in st:
            if not rest: out.add(c); continue
            for i in range(len(rest)):
                if i and rest[i]==rest[i-1]: continue
                nx.add((norm(add(c,rest[i])),rest[:i]+rest[i+1:]))
        st=nx
    return out
def rec(v):
    """record.md, point 1, literally"""
    S=sum(v); out=set()
    for i in range(len(v)):
        for r in range(max(1,2*v[i]-S), S+1):
            if (r-S)%2==0 and r<=v[i] and all(r<=S-2*v[j] for j in range(len(v)) if j!=i): out.add((i+1,r))
    if S%2==0 and 2*max(v)<=S: out.add((0,0))
    return out
# A, unit items, with up to two explicit zero-amount items mixed in
memo={}; ok=bad=0; distinct=set(); triv=0
for n,cap in ((2,8),(3,8),(4,8),(5,8)):
    for v in itertools.product(range(cap+1),repeat=n):
        if not 0<sum(v)<=cap: continue
        if tuple(sorted(v))!=v: continue          # one per class of renamings
        items=[(i+1,1) for i,a in enumerate(v) for _ in range(a)]
        for z in (0,1):
            t=items+[(0,0)]*z
            a=reach(t,memo); b=fold(t); c=rec(v)
            if a==b==c: ok+=1
            else: bad+=1; print("A differs",v,z,set(a)^c,b^c)
print("A unit items (one per renaming, with and without a zero item): agree",ok,"differ",bad)
# how many of the 631 / 368 / 378 crowds are really different and not trivial (two kinds or fewer present)
def crowds(spec): return [v for n,top,cap in spec for v in itertools.product(range(top+1),repeat=n) if 0<sum(v)<=cap]
for name,spec in (("worker",[(2,5,10),(3,4,10),(4,3,9),(5,2,8)]),("orchestrator",[(2,5,9),(3,4,9),(4,3,8)]),("creative",[(2,4,9),(3,4,9),(4,3,9)])):
    c=crowds(spec); k={tuple(sorted(x for x in v if x)) for v in c}
    print(name,len(c),"crowds; different up to names and absent kinds",len(k),"; of these with three or more kinds",sum(len(x)>=3 for x in k))
# A, divisible items: cut every amount into pieces of 1/2 (= unit items of a doubled crowd): interval filled on the grid
memo={}; g=0
for v in ((1,1,1),(1,1,2),(1,2,2),(1,1,1,1),(1,1,3)):
    w=tuple(2*x for x in v); a=reach([(i+1,1) for i,x in enumerate(w) for _ in range(x)],memo); g+= set(a)==rec(w)
print("A cut into halves: agree",g,"of 5")
# B: all small lists, trees by rewriting and one-pass orders separately; zero met on the way is allowed
memo={}; nb=0; badB=0; yes=0
for m in range(1,5):
    for a in itertools.combinations_with_replacement(range(1,8),m):
        A=sum(a); it=[(1,x) for x in a]+[(2,A+1),(3,A+1)]
        part=any(2*sum(c)==A for r in range(m+1) for c in itertools.combinations(a,r))
        t=(0,0) in reach(it,memo); f=(0,0) in fold(it); nb+=1; yes+=part
        if not (t==f==part): badB+=1; print("B differs",a,part,t,f)
print("B lists",nb,"with a partition",yes,"differ",badB)
# is K = A+1 needed? the same with smaller K
memo={}; small=0
for a in itertools.combinations_with_replacement(range(1,6),3):
    A=sum(a)
    for K in range(1,A+1):
        part=any(2*sum(c)==A for r in range(4) for c in itertools.combinations(a,r))
        small+= ((0,0) in reach([(1,x) for x in a]+[(2,K),(3,K)],memo))!=part
print("B with K<=A: reduction fails in",small,"cases (so K>A is really used)")
# F: identification with known total, neutral states and all states, brute force on integer grids
def allstates(n,S):
    if n==1: yield (S,); return
    for x in range(S+1):
        for r in allstates(n-1,S-x): yield (x,)+r
def resp(v,B):   # full transcript of all probes with total <= B on a half-integer grid is equivalent to clipped deficits; here direct
    n=len(v); S=sum(v); out=[]
    for u in itertools.product(range(B+1),repeat=n):
        if sum(u)>B: continue
        w=[a+b for a,b in zip(v,u)]; m=max(w); q=2*m-sum(w); out.append((w.index(m),q) if q>0 else 0)
    return tuple(out)
for n,S,BS in ((2,8,range(0,3)),(3,8,range(0,10)),(4,6,range(0,8))):
    for neu in (True,False):
        st=[v for v in allstates(n,S) if not neu or 2*max(v)<=S]; good=[]
        for B in BS:
            if len({resp(v,B) for v in st})==len(st): good.append(B)
        print("F n",n,"S",S,"balanced only" if neu else "all states","whole-number states; identified for whole B in",good)
print("seconds",round(time.time()-T0,1))
