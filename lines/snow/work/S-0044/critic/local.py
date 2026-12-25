"""First-order test at the no-failure end. For fixed halves the best B without failure has the dual Y_h = sum_b B_hb K_hb.
Failure starts to pay at slope kap as soon as Y_h - kap/6 rho has a negative eigenvalue. Critical slope = 6 min eig(rho^-1/2 Y rho^-1/2).
The conjecture needs critical slope >= 12 sqrt6 - 18 = 11.3939 at every real model with F = 6 sqrt6."""
from starts import *
import pickle
def crit(p,v):
    F,P,(a,c,A,C,X,B,rho,K)=p.fg(v,False); w,V=np.linalg.eigh(rho); k=w>1e-7; T=V[:,k]/np.sqrt(w[k]); out=[]; gap=0
    for h in range(len(p.on)):
        Y=(B[h]@K[h]).sum(0); Y=(Y+Y.T)/2; out.append(6*np.linalg.eigvalsh(T.T@Y@T)); gap=max(gap,max(-np.linalg.eigvalsh(T.T@(Y-K[h][b])@T)[0] for b in range(4)))
    return F,np.array(out),gap
n=0; lo=99; res=[]
for f in ('controls.pkl','pattern.pkl'):
    for nm,(kw,js,b,_) in pickle.load(open(f,'rb')).items():
        if b[2]>1-1e-9 and not kw.get('cx') and not kw.get('kap'):
            F,e,g=crit(Prob(**kw),b[3]); print(f"{nm:26s} F={F:.7f} critical slope={e.min():.6f} (values of 6 eig: {sorted(set(e.round(3).ravel()))[:6]}) dual gap={g:.0e}")
