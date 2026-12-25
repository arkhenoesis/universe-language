"""K for n contacts through ONE pair (a,b): put
 C_kl = (L_ak L_bl + L_bk L_al - L_ab L_kl) / (2 sqrt(L_ak L_bk L_al L_bl)).
C has ones on the diagonal. Claim: L (zero diagonal, positive off it) has one
positive eigenvalue exactly if C is positive semidefinite. (Take the 2x2 block of
a,b out of L: the Schur complement is -D C D with D positive.)"""
import numpy as np
rng=np.random.default_rng(9)
def C(L,a,b):
    k=[i for i in range(len(L)) if i not in(a,b)]
    p,q=L[a,k],L[b,k]; M=L[np.ix_(k,k)]
    return (np.outer(p,q)+np.outer(q,p)-L[a,b]*M)/(2*np.sqrt(np.outer(p*q,p*q)))
n_all=dis=close=yes=0
for n in(4,5,6,7,8):
    for _ in range(4000):
        x=np.sort(rng.normal(size=n)); y=rng.normal(size=(n,3))*rng.choice([.05,.3,1.])
        P=np.c_[x,y]; L=((P[:,None]-P[None])**2).sum(-1)
        E=rng.normal(size=(n,n))*rng.choice([.01,.1,.5]); L=L*np.exp(E+E.T); np.fill_diagonal(L,0)
        e=np.linalg.eigvalsh(L)[-2]/np.abs(L).max()
        a,b=rng.choice(n,2,replace=False); c=np.linalg.eigvalsh(C(L,a,b))[0]
        if min(abs(e),abs(c))<1e-9: close+=1; continue
        n_all+=1; yes+=e<0; dis+=(e<0)!=(c>0)
print("tables",n_all,"with one positive eigenvalue",yes,"disagree",dis,"too close to call",close)
r={(1,2):.5755,(1,3):1.0568,(1,4):1.0979,(1,5):.6378,(2,3):.6388,(2,4):1.0999,(2,5):1.0578,(3,4):1.2747,(3,5):1.9415,(4,5):1.2747}
d=np.zeros((5,5))
for (i,j),v in r.items(): d[i-1,j-1]=d[j-1,i-1]=v
L=d**2  # the table lists r = sqrt(L)
print("five-contact table: eigenvalues",np.linalg.eigvalsh(L).round(3))
for a in range(5):
    for b in range(a+1,5):
        c=C(L,a,b); t=np.degrees(np.arccos(np.clip([c[0,1],c[0,2],c[1,2]],-1,1)))
        s=np.sort(t); print("pair",a+1,b+1,"angles",t.round(2),"missing",round(max(s[2]-s[0]-s[1],t.sum()-360),2),"det",round(np.linalg.det(c),4))
