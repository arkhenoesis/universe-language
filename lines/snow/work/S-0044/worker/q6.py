"""Exact numbers r + s*sqrt6 with rational r, s."""
from fractions import Fraction as Fr
class Q:
    __slots__=('r','s')
    def __init__(self,r=0,s=0): self.r=Fr(r);self.s=Fr(s)
    def __add__(a,b): return Q(a.r+b.r,a.s+b.s)
    def __sub__(a,b): return Q(a.r-b.r,a.s-b.s)
    def __neg__(a): return Q(-a.r,-a.s)
    def __mul__(a,b):
        if not isinstance(b,Q): return Q(a.r*b,a.s*b)
        if not a.s and not b.s: return Q(a.r*b.r)
        return Q(a.r*b.r+6*a.s*b.s,a.r*b.s+a.s*b.r)
    def inv(a): n=a.r*a.r-6*a.s*a.s; return Q(a.r/n,-a.s/n)
    def __bool__(a): return bool(a.r) or bool(a.s)
    def __eq__(a,b): return a.r==b.r and a.s==b.s
    def __float__(a): return float(a.r)+float(a.s)*6**.5
    def js(a): return [str(a.r),str(a.s)]
def solve_exact(A,b):
    """Gauss elimination; free unknowns are set to 0; raises if inconsistent."""
    n=len(A);m=len(A[0]);M=[list(r)+[x] for r,x in zip(A,b)];piv=[];r=0
    for c in range(m):
        best=None
        for i in range(r,n):
            if M[i][c]:
                k=abs(float(M[i][c]))
                if best is None or k>best[0]: best=(k,i)
        if best is None: continue
        i=best[1];M[r],M[i]=M[i],M[r]; d=M[r][c].inv(); M[r]=[x*d if x else x for x in M[r]]
        for i in range(r+1,n):
            f=M[i][c]
            if f: M[i]=[x-f*y if y else x for x,y in zip(M[i],M[r])]
        piv.append(c);r+=1
    for i in range(r,n):
        if M[i][m]: raise ValueError('inconsistent %g'%float(M[i][m]))
    x=[Q(0)]*m
    for k in range(r-1,-1,-1):
        c=piv[k];v=M[k][m]
        for j in range(c+1,m):
            if M[k][j] and x[j]: v=v-M[k][j]*x[j]
        x[c]=v
    return x,[c for c in range(m) if c not in piv]
