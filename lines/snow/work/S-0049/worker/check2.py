"""Checks for part 1b of proof.md (|00> and |11> labelled separately). python3 check2.py > check2.txt"""
import numpy as np, itertools
from scipy.optimize import minimize
from fine_labels import Xs, sq, ball, ob, tn, pr
rng=np.random.default_rng(50); I=np.eye(2); bad=-9; bad2=-9; mx=-9; mixed=-9; R=0
for g in itertools.product(range(4),repeat=2):
    XX=Xs(*g)
    for k in (1,2):                       # norm of the 4x4 table of X in the Pauli basis
        B=[I,np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
        M=np.array([[np.trace(np.kron(s,t)@XX[k])/2 for t in B] for s in B]); R=max(R,np.linalg.norm(M,2))
    def one(p,tr=(None,)*3):
        a,b=ball(p[:3]),ball(p[3:6]); s1,s2=sq(a),sq(b); U=[]
        for k in range(3):
            h=s1@ob(p[6+3*k:9+3*k],tr[k])@s1; U.append(s2@np.einsum('ij,jaib->ab',h,XX[k].reshape(2,2,2,2))@s2)
        return a,b,U
    for _ in range(1500):
        tr=[None if rng.random()<.8 else rng.choice([-1,1]) for _ in range(3)]
        a,b,U=one(rng.normal(size=15)*1.3,tr); d=np.sqrt((1-a@a)*(1-b@b))/4
        size=np.sqrt((1+a@a)*(1+b@b))/2
        bad=max(bad,tn(U[1])-size,tn(U[2])-size); T=pr(U[0],U[1])+pr(U[0],U[2])+pr(U[1],U[2])
        bad2=max(bad2,T-6-12*(2**.5-1)*d); mx=max(mx,T)
        n=ob(rng.normal(size=3)); Q=(I+n)/2
        for i,j in ((0,1),(0,2),(1,2)): mixed=max(mixed,abs(np.trace(U[i]@Q))+abs(np.trace(U[j]@(I-Q)))-1)
    for _ in range(6):
        f=lambda p:(lambda a,b,U: tn(U[1])-np.sqrt((1+a@a)*(1+b@b))/2)(*one(p))
        bad=max(bad,-minimize(lambda p:-f(p),rng.normal(size=15),method='BFGS').fun)
print(f"table norm of the swap-like X: {R:.12f} (must be 1)")
print(f"size of U minus half sqrt((1+a^2)(1+b^2)): largest {bad:+.2e}; mixed case minus 1: {mixed:+.2e}")
print(f"T minus 6-12(sqrt2-1)d bound: largest {bad2:+.2e}; largest random T {mx:.4f}")
g=np.linspace(0,1,2001); P,Q=np.meshgrid(g,g); ok=(1-P)*(1-Q)>=4/9
print(f"(1+P)(1+Q) under (1-P)(1-Q) >= 4/9: grid maximum {((1+P)*(1+Q))[ok].max():.6f}, claimed 16/9 = {16/9:.6f}")
print(f"end value 4 sqrt(13)/3 + 2 = {4*13**.5/3+2:.6f} < 4+2 sqrt2 = {4+2*2**.5:.6f}")
