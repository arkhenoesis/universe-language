# numerical test of every step of the hand proof on random real models, any rho (not only maximally mixed)
import numpy as np
rng=np.random.default_rng(0); s6=6**.5; t=(2/3)**.5
sym=lambda m:(m+m.T)/2
def fun(M,f): e,v=np.linalg.eigh(sym(M)); return (v*f(e))@v.T
def refl(d): o=np.linalg.qr(rng.normal(size=(d,d)))[0]; return (o*np.sign(rng.normal(size=d)))@o.T
def rho(d): g=rng.normal(size=(d,rng.integers(1,d+1)))if rng.random()<.3 else rng.normal(size=(d,d)); r=g@g.T; return r/np.trace(r)
def povm(n,k): Y=np.split(np.linalg.qr(rng.normal(size=(k*n,n)))[0],k); return [y.T@y for y in Y]
def proj(n,k):
    o=np.linalg.qr(rng.normal(size=(n,n)))[0]; l=rng.integers(0,k,size=n); return [(o*(l==j))@o.T for j in range(k)]
ev=[(-1,-1,-1),(-1,1,1),(1,-1,1),(1,1,-1)]
w={k:9. for k in ('cross','U','V','step1','final','ellipse','loss','Cconst','W')}; eq=0
def gfun(u):
    R=np.maximum(2*t*(s6-abs(u)-np.sqrt(np.maximum(2-u*u,0)))-t*t,0); return np.sign(u)*np.maximum(1-np.sqrt(R),0)
g1=gfun(np.array(1.)); dl=t/2+g1**2/(2*t); print('g(1)',g1,'delta',dl)
for n in range(3000):
    dA,dC=rng.integers(1,5),rng.integers(1,5); A=[refl(dA) for _ in range(3)]; C=[refl(dC) for _ in range(3)]
    if rng.random()<.2: C=[np.eye(dC)*np.sign(rng.normal()) for _ in range(3)]
    r=np.kron(rho(dA),rho(dC)); q=fun(r,lambda e:np.sqrt(np.maximum(e,0))); N=dA*dC; ip=lambda X,Y:np.trace(q@X@q@Y)
    xe=[np.kron(A[i],C[i]) for i in range(3)]; xo=[-np.kron(A[[0,2,1][i]],C[i]) for i in range(3)]
    d=[]
    for x in (xe,xo):
        a=fun(x[1]-x[2],abs); b=fun(x[1]+x[2],abs); u=(a-b)/2; v=(a+b)/2
        E=proj(N,5) if rng.random()<.5 else povm(N,5)
        if rng.random()<.5: E[4]*=0; E=[fun(sum(E),lambda e:np.where(e>1e-9,1/np.sqrt(np.maximum(e,1e-9)),0))@e@fun(sum(E),lambda e:np.where(e>1e-9,1/np.sqrt(np.maximum(e,1e-9)),0)) for e in E]
        # sometimes a strong B: few polar steps
        if rng.random()<.7:
            S=[q@sum(s[i]*x[i] for i in range(3))@q for s in ev]; Y=[fun(e,lambda z:np.sqrt(np.maximum(z,0))) for e in E[:4]]
            Z=np.concatenate([y@(h+4*np.eye(N)*0+3*r) for y,h in zip(Y,S)]); a1,_,b1=np.linalg.svd(Z,full_matrices=False); Y=np.split(a1@b1,4); E=[y.T@y for y in Y]+[0*r]
        F=sum(ip(E[b],sum(ev[b][i]*x[i] for i in range(3))) for b in range(4)); B1=sum(ev[b][0]*E[b] for b in range(4)); P=sum(E[:4])
        d.append(dict(F=F,p=np.trace(q@P@q),x=x[0],u=u,v=v,B1=B1,P=P,E=E,U=np.trace(r@u@u),V=np.trace(r@v@v),k=ip(x[0],u),g=ip(x[0],fun(u,gfun))))
    e,o=d
    eq=max(eq,abs(e['k']+o['k']),abs(e['U']-o['U']),abs(e['V']-o['V']),abs(e['U']+e['V']-2),abs(e['g']+o['g']))
    for z in d: w['step1']=min(w['step1'],ip(z['B1'],z['x']+z['u'])+ip(z['P'],z['v'])-z['F'])
    s=e['p']+o['p']; w['loss']=min(w['loss'],(s6-dl)*s+2*dl-e['F']-o['F'])
    for z in d: w['V']=min(w['V'],t/2+z['g']+np.trace(q@z['P']@q@fun(z['u'],lambda y:0*y+s6))*1-0*z['F']+dl*(1-z['p'])-t/2-z['F'])  # F_e <= <x,g> + sqrt6 p + delta (1-p)
    for a,b in ((1,0),(1,1),(1,.3),(.2,1),(0,1)): w['ellipse']=min(w['ellipse'],(9*a*a+9*b*b+6*a*b)**.5-a*e['F']-b*o['F'])
    if all(abs(abs(np.trace(c)/dC)-1)<1e-12 for c in C): w['Cconst']=min(w['Cconst'],(2*s6-3)*s+6-2*s6-e['F']-o['F'])
print('identities, worst error',eq); print({k:v for k,v in w.items() if v!=9.})
