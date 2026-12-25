from fixx import *
from scipy.sparse.linalg import lsqr
var,blocks=build(6,6,11);n=len(var)
fb=[b for b in facial(blocks) if b[0].startswith('acc')]
rows,ks=assemble(fb,n)
R=sp.csr_matrix(sp.vstack(rows))
use=np.unique(R.indices); R=R[:,use]
G=(R.T@R).toarray(); w,U=np.linalg.eigh(G); print('eigs',w[:6]); N=U[:,w<1e-9]
inv={v:k for k,v in var.items()}
q=np.zeros(n+1);q[0]=r6;q[1]=-3
for x,c in XF.items(): q[var[('L',o(x))]]+=6*c
print('range defect with X:',N.T@q[use])
q0=np.zeros(n+1);q0[0]=r6;q0[1]=-3; print('without X',N.T@q0[use])
pos={a:i for i,a in enumerate(use)}
for x in ['012','01020','0102101','010210212','012012012','012021201','012102120','012120201','01010121212','01010210101','01012012020','01012101212','01021021020','01201020120','01202010120','01210121012','01212101012']:
    x=tuple(map(int,x)); print(x,6*N[pos[var[('L',o(x))]]])
W4=['012','01020','0102101']; key=lambda s:6*N[pos[var[('L',o(tuple(map(int,s))))]]]
A=np.array([key(s) for s in W4]).T; print('cond',np.linalg.cond(A),np.linalg.svd(A)[1])
rest=sum(key(s)*v/1e4 for s,v in XI.items() if s not in W4)
x4,rs,_,_=np.linalg.lstsq(A,-N.T@q0[use]-rest,rcond=None); print('res',A@x4+N.T@q0[use]+rest); print(dict(zip(W4,x4)))
import json; json.dump(dict(zip(W4,x4)),open('x4.json','w'))
