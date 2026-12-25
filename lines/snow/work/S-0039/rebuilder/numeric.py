"""Complex values with loss, conditions switched off one by one, classical model, search over real models."""
import numpy as np, itertools, functools
rng=np.random.default_rng(39)
kron=lambda *a:functools.reduce(np.kron,a)
I=np.eye(2); X=np.array([[0,1],[1,0]],complex); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1,-1]).astype(complex)
s=[I.astype(complex),X,Y,Z]
perms=list(itertools.permutations((1,2,3)))
sgn=lambda p:round(np.linalg.det(np.eye(3)[[i-1 for i in p]]))
sg=lambda z,b:(-1)**((z==b)+(b==0))
R1=(s[0]-1j*(X+Y+Z))/2
Rot={(1,2,3):I+0j,(2,3,1):R1,(3,1,2):R1@R1,(1,3,2):(s[3]-s[2])/2**.5,(3,2,1):(s[1]-s[3])/2**.5,(2,1,3):(s[2]-s[1])/2**.5}
if __name__=='__main__':
    ok=True
    for p,r in Rot.items():
        for i in (1,2,3): ok&=np.allclose(r@s[i]@r.conj().T,sgn(p)*s[p[i-1]])
    print("rotations of the paper do what eq. (rot) says:",ok)
    psi=(1j*Y/2**.5).reshape(-1)                       # singlet
    def Bell(p,b): v=(Rot[p]@s[b]@Y/2**.5).reshape(-1); return np.outer(v,v.conj())
    # --- 1. complex value with explicit loss: P and Q are qutrits, level 2 = photon lost
    V=np.zeros((3,2)); V[0,0]=V[1,1]=1
    def lossy(eta,side):
        rho=np.outer(psi,psi.conj()); red=np.einsum('abcb->ac' if side=='AP' else 'babc->ac',rho.reshape(2,2,2,2))
        vac=np.zeros((3,3)); vac[2,2]=1
        if side=='AP': return eta*kron(I,V)@rho@kron(I,V).T+(1-eta)*kron(red,vac)
        return eta*kron(V,I)@rho@kron(V,I).T+(1-eta)*kron(vac,red)
    def score(eta,keep=(0,1,2,3)):
        rho=kron(lossy(eta,'AP'),lossy(eta,'QC')); F=P=0; VV=kron(V,V)
        for p in perms:
            for b in keep:
                B=VV@Bell(p,b)@VV.T
                P+=np.trace(rho@kron(I,B,I)).real/6
                for z in (1,2,3): F+=sgn(p)*sg(z,b)*np.trace(rho@kron(s[p[z-1]],B,s[z])).real
        return F,P
    for eta in (1,.9,.75,2**-.5,.6,0):
        F,P=score(eta); print(f"eta={eta:.4f}  P_acc={P:.4f}  F={F:.4f}  18eta^2={18*eta**2:.4f}  7F-90P-18={7*F-90*P-18:+.4f}")
    F,P=score(1,(1,2)); print(f"analyser that names only 2 of 4 Bell states, eta=1: P_acc={P:.4f} F={F:.4f} 7F-90P-18={7*F-90*P-18:+.4f}")
    # --- 2. real operators, but the sources share a flag: value 18, so independence is needed
    f=[np.array([1,1j])/2**.5,np.array([1,-1j])/2**.5]; pr=[np.outer(v,v.conj()) for v in f]
    enc=lambda M:kron(M,pr[0])+kron(M.conj(),pr[1])
    psi2=np.outer(psi,psi.conj())
    # order: A,P,Q,C, flagA, flagB, flagC
    rho=sum(.5*kron(psi2,psi2,pr[k],pr[k],pr[k]) for k in (0,1)); F=0; im=np.abs(rho.imag).max()
    def place(A,B,C): return sum(kron(*(m if k==0 else m.conj() for m in (A,B,C)),pr[k],pr[k],pr[k]) for k in (0,1))
    for p in perms:
        for b in range(4):
            im=max(im,np.abs(enc(Bell(p,b)).imag).max())
            for z in (1,2,3):
                # the flags agree in this state, so only equal-flag parts of the encoded operators count
                F+=sgn(p)*sg(z,b)*np.trace(rho@place(s[p[z-1]],Bell(p,b),s[z])).real
    im=max([im]+[np.abs(enc(m).imag).max() for m in s])
    print(f"all real, sources NOT independent (common flag): F={F:.4f}, largest imaginary entry {im:.1e}")
    # --- 3. classical models with failure, all sign choices
    best=-9; e=[]
    for a in itertools.product((1,-1),repeat=3):
        for c in itertools.product((1,-1),repeat=3):
            q=[max(sum(sgn(p)*sg(z,b)*a[p[z-1]-1]*c[z-1] for z in (1,2,3)) for b in range(4)) for p in perms]
            q=sorted(q,reverse=True)
            for n in range(7): e.append((n/6,sum(q[:n])))
    for n in range(7): print(f"classical, {n} of 6 settings accepted: best F={max(F for P,F in e if P==n/6)}  bound {(90*n/6+18)/7:.4f}  18P={3*n}")
