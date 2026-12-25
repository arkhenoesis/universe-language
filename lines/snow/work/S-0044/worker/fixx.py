"""X fixed to simple numbers; the two inequalities are solved one by one (max t: Gram >= t on the complement of the kernel)."""
import sys,pickle
from face import *
# coefficients in units 1/10000, one per S3-orbit (6 words each); coefficient of a0a1a2-type words fixed by 6*sum = 3-sqrt6
XI={'01020':-10,'0102101':-25,'010210212':-6,'012012012':-26,'012021201':-51,'012102120':-12,'012120201':-6,
 '01010121212':5,'01010210101':7,'01012012020':-9,'01021021020':8,'01201020120':23}
XF={tuple(map(int,k)):v/1e4 for k,v in XI.items()}
import json,os
if os.path.exists('x4.json'): XF.update({tuple(map(int,k)):v for k,v in json.load(open('x4.json')).items()})
def one(part,verbose=True,maxit=40):
    t0=time.time();var,blocks=build(6,6,11);n=len(var)
    fb=[b for b in facial(blocks) if b[2].shape[1] and b[0].startswith(part)]
    rows,ks=assemble(fb,n)
    q=np.zeros(n+1)
    if part=='acc':
        q[0]=r6;q[1]=-3
        for w,c in XF.items(): q[var[('L',o(w))]]+=6*c
    else:   # rows carry -L on allowed words, constant in column n
        q[n]=3-r6
        for w,c in XF.items(): q[var[('L',o(w))]]-=6*c
    use=np.unique(np.concatenate([np.unique(R.indices) for R in rows])); assert set(np.nonzero(q)[0])<=set(use)
    rows=[R[:,use] for R in rows]; q=q[use]; m=len(use)
    tr=np.zeros(m)
    for R,k in zip(rows,ks): tr+=np.asarray(R[[j*(j+3)//2 for j in range(k)]].sum(0)).ravel()
    A=sp.csc_matrix(sp.vstack([sp.csr_matrix(tr)]+[-R for R in rows]));b=np.zeros(A.shape[0]);b[0]=1
    st=clarabel.DefaultSettings();st.verbose=verbose;st.max_threads=4;st.max_iter=maxit
    sol=clarabel.DefaultSolver(sp.csc_matrix((m,m)),q,A,b,[clarabel.ZeroConeT(1)]+[clarabel.PSDTriangleConeT(k) for k in ks],st).solve()
    print(part,ks,sol.status,'t = %.4e'%sol.obj_val,'%.0fs'%(time.time()-t0),flush=True)
    pickle.dump((ks,np.array(sol.z),sol.obj_val,XI),open(f'num_fix_{part}.pkl','wb'))
if __name__=='__main__':
    for p in sys.argv[1:]: one(p)
