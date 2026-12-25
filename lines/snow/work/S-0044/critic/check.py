"""Second evaluation, written without lab.py: full state on A P Q C, plain traces, all conditions tested."""
import numpy as np, itertools
def check(a,c,A,C,B,on):
    """a[A,P], c[C,Q], A[x], C[z], B[h,b] effects for b=0..3 on P(x)Q, settings in `on` (index into itertools order below)"""
    perms=[(1,2,3),(2,3,1),(3,1,2),(3,2,1),(2,1,3),(1,3,2)]
    parity=lambda p:(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
    psi=np.einsum('ap,cq->apqc',a,c); da,dp,dq,dc=psi.shape; psi=psi.reshape(-1)
    F=0;P=0;bad=0
    for M in (*A,*C): bad=max(bad,abs(M-M.conj().T).max(),abs(M@M-np.eye(len(M))).max())
    for i,h in enumerate(on):
        tot=np.zeros((dp*dq,)*2,complex)
        for b in range(4):
            E=(B[i][b]+B[i][b].conj().T)/2; bad=max(bad,-np.linalg.eigvalsh(E)[0],abs(B[i][b]-E).max()); tot+=E
            for z in (1,2,3):
                Ax=A[perms[h][z-1]-1]; ph=np.einsum('ab,pqrs,cd,brsd->apqc',Ax,E.reshape(dp,dq,dp,dq),C[z-1],psi.reshape(da,dp,dq,dc),optimize=True)
                F+=parity(perms[h])*(-1)**(int(z==b)+int(b==0))*np.vdot(psi,ph.reshape(-1)).real
        bad=max(bad,np.linalg.eigvalsh(tot)[-1]-1); t=psi.reshape(da,dp*dq,dc); P+=np.einsum('axc,xy,ayc->',t.conj(),tot,t,optimize=True).real/6
    im=max(abs(np.imag(M)).max() for M in (a,c,A,C,B)); nrm=abs(np.vdot(psi,psi)-1)
    return F,P,bad,im,nrm
