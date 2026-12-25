# Does the bound 2 sqrt6 survive if the state of the ends is only assumed invariant under partial transposition (not a product)?
# If not, no certificate  sqrt6 + X - S >= 0  with zero-mean words X can exist for the pair.
import numpy as np, cvxpy as cp, sys, time
rng=np.random.default_rng(int(sys.argv[1])); ev=[(-1,-1,-1),(-1,1,1),(1,-1,1),(1,1,-1)]; t=[0,2,1]
def sgn(m): e,v=np.linalg.eigh((m+m.T)/2); return (v*np.where(e>=0,1,-1))@v.T
def pt(R,dA,dC): return R.reshape(dA,dC,dA,dC).transpose(2,1,0,3).reshape(dA*dC,dA*dC)
def go(dA,dC,it=40):
    n=dA*dC; A=[sgn(rng.normal(size=(dA,dA))) for _ in range(3)]; C=[sgn(rng.normal(size=(dC,dC))) for _ in range(3)]; old=0
    r=cp.Variable((n,n),symmetric=True); s=[cp.Variable((n,n),PSD=True) for _ in range(4)]; z=[cp.Variable((n,n),PSD=True) for _ in range(4)]
    P=[cp.Parameter((n,n)) for _ in range(8)]
    pr=cp.Problem(cp.Maximize(sum(cp.sum(cp.multiply(p,x)) for p,x in zip(P,s+z))),[sum(s)==r,sum(z)==r,cp.trace(r)==1,cp.partial_transpose(r,[dA,dC],0)==r])
    for k in range(it):
        for j in range(4):
            P[j].value=sum(ev[j][i]*np.kron(A[i],C[i]) for i in range(3)); P[4+j].value=-sum(ev[j][i]*np.kron(A[t[i]],C[i]) for i in range(3))
        pr.solve(solver='CLARABEL'); v=pr.value
        if v-old<1e-7 and k>4: break
        old=v
        D=[sum(ev[j][i]*s[j].value for j in range(4)).reshape(dA,dC,dA,dC) for i in range(3)]; G=[-sum(ev[j][i]*z[j].value for j in range(4)).reshape(dA,dC,dA,dC) for i in range(3)]
        A=[sgn(np.einsum('abcd,bd->ac',D[i],C[i])+np.einsum('abcd,bd->ac',G[t[i]],C[t[i]])) for i in range(3)]
        C=[sgn(np.einsum('abcd,ac->bd',D[i],A[i])+np.einsum('abcd,ac->bd',G[i],A[t[i]])) for i in range(3)]
    return v,A,C,[x.value for x in s],[x.value for x in z],r.value
if __name__=="__main__":
    t0=time.time(); best={}
    while time.time()-t0<float(sys.argv[2]):
        for d in [(2,2),(2,3),(2,4),(3,3)]:
            o=go(*d)
            if o[0]>best.get(d,(0,))[0]+1e-6:
                best[d]=o; print(d,'F_e+F_o =',o[0],'(2 sqrt6 =',2*6**.5,') eig rho',np.round(np.linalg.eigvalsh(o[5]),4),flush=True)
    d=max(best,key=lambda x:best[x][0]); o=best[d]; print('best',d,o[0]); np.set_printoptions(precision=5,suppress=True)
    for i in range(3): print('A',i+1,o[1][i].tolist(),'C',i+1,o[2][i].tolist())
    print('rho',o[5])
