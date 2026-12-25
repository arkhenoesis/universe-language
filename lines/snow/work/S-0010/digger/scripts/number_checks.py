"""Small checks for the table of numbers."""
from itertools import combinations, product
from collections import defaultdict, Counter
from math import gcd, sqrt
# 1. smallest circle where equal triple counts do not fix the set up to a turn
def trip(S,n):
    f=[0]*n
    for s in S:f[s]=1
    return tuple(sum(f[(s+a)%n]*f[(s+b)%n] for s in S) for a in range(n) for b in range(a,n))
out=[]
for n in range(2,17):
    seen={}
    for m in range(1<<(n-1)):            # sets that contain 0
        S=(0,)+tuple(i+1 for i in range(n-1) if m>>i&1)
        c=min(sum(1<<((s+t)%n) for s in S) for t in range(n)); seen[c]=1
    d=defaultdict(set)
    for c in seen:
        S=[i for i in range(n) if c>>i&1]; d[trip(S,n)].add(c)
    if any(len(v)>1 for v in d.values()): out.append(n)
print("circles up to 16 with two different sets and equal triple counts:",out)
# 2. how many equal pulls in n even directions can balance (repeats allowed), up to 12
def balance(n,mx=12):
    from sympy import cyclotomic_poly, Poly, symbols
    x=symbols('x'); c=[int(a) for a in Poly(cyclotomic_poly(n,x),x).all_coeffs()][::-1]; d=len(c)-1
    red=[]
    for e in range(n):
        v=[0]*n; v[e]=1
        for i in range(n-1,d-1,-1):
            q=v[i]
            if q:
                for j in range(d+1): v[i-d+j]-=q*c[j]
        red.append(tuple(v[:d]))
    cur={(0,)*d}; good=[]
    for m in range(1,mx+1):
        cur={tuple(a+b for a,b in zip(u,r)) for u in cur for r in red}
        if (0,)*d in cur: good.append(m)
        if len(cur)>400000: good.append(f"stopped after {m}"); break
    return good
for n in(2,3,5,6,7,15): print("directions",n,"balance with",balance(n))
# 3. numbers n where every unit squares to 1
print("every unit squares to 1:",[n for n in range(1,2000) if all(a*a%n==1%n for a in range(n) if gcd(a,n)==1)])
# 4. planes q^2+q+1 for prime powers q
print("q^2+q+1:",[(q,q*q+q+1) for q in(2,3,4,5,7,8,9)])
# 5. two repunits
R=defaultdict(list)
for b in range(2,3000):
    v=1+b+b*b
    while v<9_000_000: R[v].append(b); v=v*b+1
print("all ones (3 or more digits) in two bases, below 9 million:",{v:b for v,b in R.items() if len(b)>1})
# 6. Koide: tau mass from electron and muon (MeV)
e,m=0.51099895,105.6583755; a=sqrt(e)+sqrt(m); s=2*a+sqrt(6*a*a-3*(e+m))
print("Koide tau mass",round(s*s,3),"MeV")
