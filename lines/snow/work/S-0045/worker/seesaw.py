# largest F_e+F_o - (slope)(p_e+p_o) for real product models, see-saw; compare with the hand bounds of short.md
import numpy as np, sys
rng=np.random.default_rng(5); ev=[(-1,-1,-1),(-1,1,1),(1,-1,1),(1,1,-1)]; T=[0,2,1]; s6=6**.5
sgn=lambda m:(lambda e,v:(v*np.where(e>=0,1,-1))@v.T)(*np.linalg.eigh((m+m.T)/2))
def sq(m): e,v=np.linalg.eigh(m); return (v*np.sqrt(np.maximum(e,0)))@v.T
def go(dA,dC,mu,it=600):
    n=dA*dC; A=[sgn(rng.normal(size=(dA,dA))) for _ in range(3)]; C=[sgn(rng.normal(size=(dC,dC))) for _ in range(3)]
    f=lambda d:(lambda g:g@g.T/np.sum(g*g))(np.eye(d) if rng.random()<.5 else rng.normal(size=(d,d)))
    q=sq(np.kron(f(dA),f(dC))); Y=[np.split(np.linalg.qr(rng.normal(size=(5*n,n)))[0],5) for _ in range(2)]; old=-9
    for k in range(it):
        D=[]; val=0
        for z in range(2):
            x=[np.kron(A[i],C[i]) if z==0 else -np.kron(A[T[i]],C[i]) for i in range(3)]
            S=[q@(sum(s[i]*x[i] for i in range(3))-mu*np.eye(n))@q for s in ev]+[0*q]
            for _ in range(3): a,_,b=np.linalg.svd(np.concatenate([y@(h+6*q@q) for y,h in zip(Y[z],S)]),full_matrices=False); Y[z]=np.split(a@b,5)
            E=[y.T@y for y in Y[z]]; val+=sum(np.sum(e*h) for e,h in zip(E,S))
            D.append([sum(ev[b][i]*q@E[b]@q for b in range(4)).reshape(dA,dC,dA,dC) for i in range(3)])
        if k%40==39:
            if val-old<1e-10: break
            old=val
        A=[sgn(np.einsum('abcd,bd->ac',D[0][i],C[i])-np.einsum('abcd,bd->ac',D[1][T[i]],C[T[i]])) for i in range(3)]
        C=[sgn(np.einsum('abcd,ac->bd',D[0][i],A[i])-np.einsum('abcd,ac->bd',D[1][i],A[T[i]])) for i in range(3)]
    return val
dl=.7440249332831907
for mu,top,name in [(0,2*s6,'no loss, proved'),(s6-dl,2*dl,'loss, proved bound'),(2*s6-3,6-2*s6,'loss, statement 2')]:
    for d in [(1,4),(2,2),(2,3),(2,4)]: print(name,d,'best',max(go(*d,mu) for _ in range(25)),'bound',top,flush=True)
