# How many message values erase a record with three contents? Signs of modulus one:
# need weights p_m and signs x_i(m) with sum_m p_m x_i x_j* = 0 for i != j.
import numpy as np,itertools
w=np.exp(2j*np.pi/3)
F=np.array([[1,1,1],[1,w,w*w],[1,w*w,w]]);print("three signs 1,w,w^2, three messages: largest leftover %.1e"%abs(F@F.conj().T-3*np.eye(3)).max())
from fractions import Fraction
best=None
rows=[(1,a,b) for a in(1,-1) for b in(1,-1)]
def least(M):
    # minimise max |pair sum| over weights by a fine grid
    b=9
    N=60
    for c in itertools.product(range(N+1),repeat=M-1):
        if sum(c)>N: continue
        p=[*c,N-sum(c)]
        for R in itertools.combinations(rows,M):
            e=max(abs(sum(q*x[i]*x[j] for q,x in zip(p,R))) for i,j in((0,1),(0,2),(1,2)))/N
            b=min(b,e)
    return b
for M in(2,3,4): print("two signs, messages",M,"least leftover",round(least(M),4))
