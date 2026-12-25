"""Critic 2: does 'closeness to a product state' (1 - largest eigenvalue) fail as a distance between cuts? fixed seed"""
import numpy as np
r=np.random.default_rng(7); im=lambda M:1-np.linalg.svd(M,compute_uv=False)[0]**2
def F(x):
    p=(x[:16]+1j*x[16:]).reshape(2,2,2,2); p=p/np.linalg.norm(p)
    a,b,c=(im(p.transpose(q).reshape(4,4)) for q in ((0,1,2,3),(1,2,0,3),(0,2,1,3)))
    return c-a-b,a,b,c
best=(-9,)
for _ in range(40):
    x=r.normal(size=32); f=F(x); s=.3
    for k in range(3000):
        y=x+s*r.normal(size=32)*(r.random(32)<.3); g=F(y)
        if g[0]>f[0]: x,f,s=y,g,s*1.2
        else: s*=.97
        if s<1e-7: break
    best=max(best,f)
print("c-a-b, a, b, c =",np.round(best,3))
