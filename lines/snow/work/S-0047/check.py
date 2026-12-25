"""Test of the bound T <= 3 + 3 sqrt2 for a station that names psi+, psi- and merges phi+-: see-saw over sources (two-qubit pure
states) and qubit observables; also the single steps of the proof on random sources."""
import numpy as np, itertools
r=np.random.default_rng(47); s2=2**.5
ket=lambda v:np.array(v,complex)/s2
phi=[ket([1,0,0,1]),ket([1,0,0,-1])]; psi=[ket([0,1,1,0]),ket([0,1,-1,0])]
E=[np.outer(psi[0],psi[0].conj()),np.outer(psi[1],psi[1].conj()),sum(np.outer(p,p.conj()) for p in phi)]
def terms(b1,b2):                # (A setting, C setting, sign)
    p,q=(-1)**b1,(-1)**b2
    return [(0,0,q),(0,1,q),(1,0,p),(1,1,-p),(0,2,q),(0,3,q),(2,2,-p*q),(2,3,p*q),(1,4,p),(1,5,p),(2,4,-p*q),(2,5,p*q)]
LAB=[(0,0),(0,1),(1,0),(1,1)]
def sgn(M):
    M=(M+M.conj().T)/2; w,v=np.linalg.eigh(M); return (v*np.where(w>=0,1,-1))@v.conj().T
def ends(K1,K2):                 # sources as matrices K (end x middle); state of the ends for each event, order A C
    return [np.kron(K1,K2)@e.conj()@np.kron(K1,K2).conj().T for e in E]
def rand():
    m=r.normal(size=(2,2))+1j*r.normal(size=(2,2)); return m/np.linalg.norm(m)
def value(st,A,C,lab): return sum(s*np.trace(st[k]@np.kron(A[x],C[z])).real for k in range(3) for x,z,s in terms(*lab[k]))
best=0; top=3+3*s2
for lab in itertools.product(LAB,repeat=3):
    for _ in range(4):
        K1,K2=rand(),rand(); A=[sgn(rand()) for _ in range(3)]; C=[sgn(rand()) for _ in range(6)]
        for it in range(60):
            st=ends(K1,K2); MA=[np.zeros((2,2),complex) for _ in range(3)]
            for k in range(3):
                R=st[k].reshape(2,2,2,2)
                for x,z,s in terms(*lab[k]): MA[x]+=s*np.einsum('acbd,dc->ab',R,C[z])
            A=[sgn(m) for m in MA]; MC=[np.zeros((2,2),complex) for _ in range(6)]
            for k in range(3):
                R=st[k].reshape(2,2,2,2)
                for x,z,s in terms(*lab[k]): MC[z]+=s*np.einsum('acbd,ba->cd',R,A[x])
            C=[sgn(m) for m in MC]
            for which in (0,1):  # best source = top eigenvector of a quadratic form
                H=np.zeros((4,4),complex); basis=np.eye(4).reshape(4,2,2)
                W=[sum(s*np.kron(A[x],C[z]) for x,z,s in terms(*lab[k])) for k in range(3)]
                V=[[np.kron(B,K2) if which==0 else np.kron(K1,B) for B in basis]][0]
                for k in range(3):
                    for i in range(4):
                        for j in range(4): H[i,j]+=np.trace(V[i].conj().T@W[k]@V[j]@E[k].conj())
                w,v=np.linalg.eigh((H+H.conj().T)/2); K=v[:,-1].reshape(2,2)
                if which==0:K1=K
                else:K2=K
        best=max(best,value(ends(K1,K2),A,C,lab))
print(f"see-saw, 64 labels x 4 starts: best T = {best:.6f}; bound {top:.6f}; real limit 7.6605")
worst=[9]*4
for _ in range(20000):
    K1,K2=rand(),rand(); k1,k2=(K.T@K.conj() for K in (K1,K2)); d=np.sqrt(abs(np.linalg.det(k1)*np.linalg.det(k2))); n=[]
    for p in psi:
        v=(np.kron(K1,K2)@p.conj()).reshape(2,2); n.append(np.linalg.norm(v)**2); worst[0]=min(worst[0],1e-12-abs(2*abs(np.linalg.det(v))-d))
    worst[1]=min(worst[1],min(n)-d); worst[2]=min(worst[2],.25-d)
    R=ends(K1,K2)[2].reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4); worst[3]=min(worst[3],np.linalg.eigvalsh(R)[0]+1e-12)
print("steps on 20,000 random sources (all must be >= 0): concurrence = d, n >= d, d <= 1/4, phi part separable:",[f"{x:.1e}" for x in worst])
