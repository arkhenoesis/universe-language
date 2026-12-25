"""Second checker for the certificate of S-0044, written from proof.md and the JSON files alone
(the first checker, worker/verify.py, was not opened before).
Exact numbers r + s*sqrt6 with fractions. Identity: every word is compared, after a full average over the six
relabellings; no sorting into classes under reversal. Positivity: interval Cholesky with 80 digits, all pivots > 0.
Usage: second_checker.py FOLDER [spoil]"""
import json,sys,itertools
from fractions import Fraction as Q
from collections import defaultdict
from mpmath import iv
iv.dps=80
folder=sys.argv[1]; spoil=len(sys.argv)>2
PERM=[dict(zip('012',p)) for p in itertools.permutations('012')]
def red(w):
    o=[]
    for c in w:
        if o and o[-1]==c:o.pop()
        else:o.append(c)
    return ''.join(o)
def rel(w,p): return ''.join(p[c] for c in w)
def num(x): return (Q(x[0]),Q(x[1]))
def add(d,k,a):
    r,s=d.get(k,(0,0)); r+=a[0]; s+=a[1]
    if r==0 and s==0: d.pop(k,None)
    else: d[k]=(r,s)
def mul(a,b): return (a[0]*b[0]+6*a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def cls(w): return min(rel(v,p) for v in (w,w[::-1]) for p in PERM)
TABLE={'012':('4589/9000','-1/6'),'01020':('-36727/90000','1/6'),'0102101':('911/2250','-1/6'),'010210212':('-6/10000','0'),
 '012012012':('-26/10000','0'),'012021201':('-51/10000','0'),'012102120':('-12/10000','0'),'012120201':('-6/10000','0'),
 '01010121212':('5/10000','0'),'01010210101':('7/10000','0'),'01012012020':('-9/10000','0'),'01021021020':('8/10000','0'),'01201020120':('23/10000','0')}
X={}
for w,x in TABLE.items():
    for p in PERM: add(X,rel(w,p),num(x))
# properties (a), (b) of every word of X
for w in X:
    assert red(w)==w and all(w.count(c)%2==1 for c in '012'),w
    assert any(rel(w,dict(zip('012',t)))==w[::-1] for t in ('102','210','021')),w
print("X:",len(X),"words, all with odd letter counts and reversal = swap of two letters")
def interval_pd(M):
    n=len(M); s6=iv.sqrt(iv.mpf(6)); f=lambda q:iv.mpf(q.numerator)/iv.mpf(q.denominator)
    A=[[f(M[i][j][0])+f(M[i][j][1])*s6 for j in range(i+1)] for i in range(n)]; low=None
    for k in range(n):
        d=A[k][k]
        if not d.a>0: return False,k
        low=d.a if low is None or d.a<low else low
        for i in range(k+1,n):
            m=A[i][k]/d
            for j in range(k+1,i+1): A[i][j]-=m*A[j][k]
    return True,float(low)
ok=True
for part in ('acc','fail'):
    d=json.load(open(f'{folder}/cert_{part}.json')); assert {k:num(v) for k,v in d['X'].items()}=={k:num(v) for k,v in TABLE.items()}
    delta={k:num(v) for k,v in d['delta'].items()}; assert all(cls(k)==k for k in delta); U=d['unit']; total={}
    for nb,b in enumerate(d['blocks']):
        W,P,C,Y0=b['words'],b['pivots'],b['C'],b['Y0']; n=len(W)
        if spoil and nb==0: Y0[5][2]+=1
        full=[[None]*(i+1) for i in range(n)]
        for i in range(n):
            for j in range(i+1):
                e=delta.get(cls(red(W[i][::-1]+W[j])),(Q(0),Q(0))); full[i][j]=(Q(Y0[i][j],U)+e[0],e[1])
        vec=[]                                    # p_u = u - sum C_uj j
        for u,row in zip(W,C):
            v={}; add(v,u,(Q(1),Q(0)))
            for j,c in zip(P,row): a=num(c); add(v,j,(-a[0],-a[1]))
            vec.append(v)
        for i in range(n):
            for j in range(n):
                y=full[max(i,j)][min(i,j)]
                for u,a in vec[i].items():
                    ya=mul(y,a)
                    for v,c in vec[j].items(): add(total,red(u[::-1]+v),mul(ya,c))
        good,info=interval_pd(full); ok&=good
        print(f"{part}: block {n}x{n}: positive definite = {good}, least pivot {info}")
    avg={}
    for w,a in total.items():
        for p in PERM: add(avg,rel(w,p),(a[0]/6,a[1]/6))
    goal=dict(X); add(goal,'',(Q(0),Q(1)) if part=='acc' else (Q(3),Q(-1)))
    if part=='acc':
        for c in '012': add(goal,c,(Q(-1),Q(0)))
    diff=dict(avg)
    for w,a in goal.items(): add(diff,w,(-a[0],-a[1]))
    print(f"{part}: words on the square side {len(avg)}, words that differ from the goal: {len(diff)}"); ok&=not diff
print("RESULT:", "BOTH INEQUALITIES PROVED" if ok else "FAILS")
