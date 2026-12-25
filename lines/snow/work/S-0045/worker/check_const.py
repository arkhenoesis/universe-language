# C constant (part B of the proof): test of the key inequality with W, and of the end result, random rho, random partial decompositions
import numpy as np
rng=np.random.default_rng(1); a=2-2*(2/3)**.5; b=(2/3)**.5*2-1; ev=[(-1,-1,-1),(-1,1,1),(1,-1,1),(1,1,-1)]
def fun(M,f): e,v=np.linalg.eigh((M+M.T)/2); return (v*f(e))@v.T
def dec(q,n,k=5):
    if rng.random()<.5:
        o=np.linalg.qr(rng.normal(size=(n,n)))[0]; l=rng.integers(0,k,size=n); E=[(o*(l==j))@o.T for j in range(k)]
    else: Y=np.split(np.linalg.qr(rng.normal(size=(k*n,n)))[0],k); E=[y.T@y for y in Y]
    if rng.random()<.3: E[3]+=E[4]; E[4]=0*E[4]
    return [q@e@q for e in E]
m1=m2=m3=9
print('a+b',a+b,' 3a',3*a,'= 6-2sqrt6',6-2*6**.5,' 3b',3*b,'= 2sqrt6-3',2*6**.5-3)
for _ in range(20000):
    n=rng.integers(1,6); g=rng.normal(size=(n,n)); r=g@g.T; r/=np.trace(r); q=fun(r,np.sqrt); s=dec(q,n); z=dec(q,n)
    se=sum(s[:4]); so=sum(z[:4]); W=a*r+b*(se+so); M=fun(W,lambda e:1/np.sqrt(e)); T=np.trace(W); k=lambda X,Y:np.trace(M@X@M@Y)
    m1=min(m1,3*T-3*k(se,se)-3*k(so,so)-2*k(se,so))
    H=[sum(ev[j][i]*(s[j]-z[j]) for j in range(4)) for i in range(3)]   # odd part: signs -s_b
    m2=min(m2,3*T-sum(k(h,h) for h in H)); m3=min(m3,3*T-sum(abs(np.linalg.eigvalsh(h)).sum() for h in H))
print('smallest slack: key inequality',m1,' sum of squares',m2,' F below the line',m3)
