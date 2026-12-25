"""Computer only, no proof: the station with separate labels for |00> and |11>. Labels relative to psi+; psi- has label 1.
Printed: largest T, and the pair bounds of proof.md (D = Delta), all found <= 0. Usage: python3 fine_labels.py > fine_labels.txt"""
import numpy as np, itertools, time
from scipy.optimize import minimize
rng=np.random.default_rng(3)
X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1.,-1]).astype(complex);I=np.eye(2)
P=np.array([X,Y,Z])
def ball(p): r=np.linalg.norm(p); return p/(r+1e-300)*np.sin(r)
def sq(v):
    w,u=np.linalg.eigh((I+np.einsum('i,ijk',v,P))/2); return (u*np.sqrt(np.clip(w,0,None)))@u.conj().T
def tn(M): return np.abs(np.linalg.eigvalsh(M)).sum()
def ob(p,triv=None): return np.einsum('i,ijk',p/np.linalg.norm(p),P) if triv is None else triv*I
O=np.zeros((4,4));O[1,2]=O[2,1]=1
def Xs(g0,g1):  # labels relative to b+; order of characters: chi0, chi, chi'
    ch={0:(1,1,1),1:(1,-1,-1),2:(-1,1,-1),3:(-1,-1,1)}   # 1 = delta
    r=[np.diag([ch[g0][0],1,1,ch[g1][0]]).astype(float)]
    r+=[O+np.diag([ch[g0][k],0,0,ch[g1][k]]) for k in (1,2)]
    return r
def us(p,XX,tr):
    a,b=ball(p[:3]),ball(p[3:6]); s1,s2=sq(a),sq(b); D=(1-a@a)*(1-b@b)/4
    U=[]
    for k in range(3):
        h=s1@ob(p[6+3*k:9+3*k],tr[k])@s1
        t=np.einsum('ij,jaib->ab',h,XX[k].reshape(2,2,2,2)); U.append(s2@t@s2)
    return U,D
pr=lambda u,v: tn(u+v)+tn(u-v)
def go(f,n=25):
    b=-9;arg=None
    for _ in range(n):
        r=minimize(lambda p:-f(p),rng.normal(size=15)*1.3,method='BFGS',options=dict(maxiter=300))
        if -r.fun>b:b=-r.fun;arg=r.x
    return b,arg
if __name__=='__main__':
  t0=time.time()
  for g in itertools.combinations_with_replacement(range(4),2):
    XX=Xs(*g); res=[-9]*5
    for tr in [(None,)*3,(1,None,None),(None,1,None),(None,None,1),(1,1,None),(1,-1,None),(1,None,1)]:
        def F(k):
            def f(p):
                U,D=us(p,XX,tr); a,b,c=pr(U[0],U[1]),pr(U[0],U[2]),pr(U[1],U[2])
                return [a+b+c, a-2-D, b-2-D, c-2+2*D, a+b-4-2*D][k]
            return f
        for k in range(5): res[k]=max(res[k],go(F(k),8 if k else 12)[0])
    print(g,'T %.6f  p0i-(2+D) %.6f  p0j-(2+D) %.6f  pij-(2-2D) %.6f  sum0 %.6f'%tuple(res),round(time.time()-t0),flush=True)
