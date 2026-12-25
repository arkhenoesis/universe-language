"""Exact check of the sum of squares, in the free algebra of words.
Letters 1,2,3 stand for the paper's bracket [i] = (-1)^(d_ib+d_0b) sgn(eta) A_eta(i) C_i.
Rules used: [i][i] = 1, transpose = reversed word. Nothing else. Numbers in Q or Q(sqrt6)."""
from itertools import permutations
from collections import defaultdict
from sympy import symbols, sqrt, Rational as R, simplify, expand, radsimp
def red(w):
    o=[]
    for c in w:
        if o and o[-1]==c: o.pop()
        else: o.append(c)
    return tuple(o)
def sq(O):                       # O^T O
    r=defaultdict(int)
    for u,a in O.items():
        for v,b in O.items(): r[red(u[::-1]+v)]+=a*b
    return r
def add(*ts):
    r=defaultdict(int)
    for f,p in ts:
        for w,a in p.items(): r[w]+=f*a
    return {w:simplify(expand(a)) for w,a in r.items() if simplify(expand(a))!=0}
cyc=[(1,2,3),(2,3,1),(3,1,2)]; S3=list(permutations((1,2,3)))
# general family of the paper
t,x=symbols('t x',positive=True)
G=add((1,sq({():x,(1,):-1,(2,):-1,(3,):-1})),*[(1,sq({():t,(j,):t,(i,):-1/(2*t),(j,k):-1/(2*t)})) for i,j,k in cyc])
W={():3+x**2+6*t**2+3/(2*t**2),**{(i,):-2*(x+1-t**2) for i in (1,2,3)},**{p:1/(4*t**2) for p in S3}}
print("family identity exact:", add((1,G),(-1,W))=={})
# the member t^2=1/2, x=3
G=add((1,sq({():3,(1,):-1,(2,):-1,(3,):-1})),*[(R(1,2),sq({():1,(j,):1,(i,):-1,(j,k):-1})) for i,j,k in cyc])
print("t^2=1/2, x=3 :",{k:str(v) for k,v in sorted(G.items(),key=lambda z:(len(z[0]),z[0]))})
# the paper's second certificate (squares of words with up to three letters)
s=sqrt(6); L=[(R(1,11),sq({():s,(1,):-1,(2,):-1,(3,):-1}))]
f=R(1,2**5*3**3)
for i,j,k in cyc:
    L.append((f/11,sq({():36,(i,):-14*s,(i,j):3,(i,k):3,(k,j):-11,(j,k):-11})))
    L.append((3*f,sq({(i,j):1,(i,k):-1,(k,j):1,(j,k):-1})))
for i,j,k in S3: L.append((R(1,2**4*3**3),sq({(k,i):s,(i,j,i):-1,(k,):-3,(j,):2})))
G2=add(*L)
c=1/(36*s)
W2={():2,**{(i,):-s/3 for i in (1,2,3)},**{p:9*c for p in S3},**{(i,j,i,k,i):-c for i,j,k in S3}}
print("second certificate, printed squares give the printed sum:", add((1,G2),(-1,W2))=={})
print(" difference:",{k:str(v) for k,v in add((1,G2),(-1,W2)).items()})
# signs: words must not depend on b
sg=lambda i,b:(-1)**((i==b)+(b==0))
print("[ijk] sign for b=0..3:",[sg(1,b)*sg(2,b)*sg(3,b) for b in range(4)])
print("[ijiki] sign for b=0..3:",[sg(1,b)**3*sg(2,b)*sg(3,b) for b in range(4)])
