"""The main number of S-0025 with one knob: r = correlation of the errors of NVSS, RACS-low, RACS-mid, VLASS (LoTSS-DR2 gets r/5).
No masks, no counts, no code of the worker; the seven printed rows are the same. Units 1e-2.
Model: row = shared leftover + survey scatter (tau) + error. Chance: 2000 invented sets with scatter tau0 and nothing shared."""
import os; os.environ['OMP_NUM_THREADS']='4'
import numpy as np
from scipy.stats import norm
def u(ra,de): ra,de=np.radians([ra,de]); return np.array([np.cos(de)*np.cos(ra),np.cos(de)*np.sin(ra),np.sin(de)])
S=u(167.94,-6.94)
vec={'NVSS':(1.54,.36,148.1,13.5,-9.5,15.8,.435),'RACS-low':(1.80,.29,191.1,10.8,6.,14.2,.454),'CatWISE':(1.51,.16,141,5,-6,6,.72),'MALS':(.67,.30,176,30,20,36,.40)}
pro={'LoTSS-DR2':(1.39,.44,.405),'RACS-mid':(1.15,.33,.443),'VLASS':(.55,.32,.456)}
radio={'NVSS':1,'RACS-low':1,'RACS-mid':1,'VLASS':1,'LoTSS-DR2':.2,'CatWISE':0,'MALS':0}
y=[];R=[];M=[];nm=[]     # R: square root of each error block, rows act on a common 3-vector of noise
for k,(D,s,ra,sr,de,sd,ex) in vec.items():
    n=u(ra,de); a,d=np.radians([ra,de]); e1=np.array([-np.sin(a),np.cos(a),0]); e2=np.cross(n,e1)
    y+=list(D*n-ex*S); R.append(s*np.outer(n,n)+D*np.radians(sr)*np.cos(d)*np.outer(e1,e1)+D*np.radians(sd)*np.outer(e2,e2)); M.append(np.eye(3)); nm.append(k)
for k,(D,s,ex) in pro.items(): y.append(D-ex); R.append(s*S[None]); M.append(S[None]); nm.append(k)
y=np.array(y); X=np.vstack(M); idx=np.concatenate([[i]*len(m) for i,m in enumerate(M)])
T=np.zeros((len(y),)*2)
for i in range(7): p=np.where(idx==i)[0]; T[np.ix_(p,p)]=np.eye(len(p))
def cov(r):
    C=np.zeros((len(y),)*2)
    for i in range(7):
        for j in range(7):
            f=1 if i==j else r*radio[nm[i]]*radio[nm[j]]
            C[np.ix_(idx==i,idx==j)]=f*R[i]@R[j].T
    return C
grid=np.linspace(0,1.6,81)
def prep(C):
    out=[]
    for t in grid:
        W=np.linalg.inv(C+t*t*T); ld=np.linalg.slogdet(C+t*t*T)[1]; F=np.linalg.inv(X.T@W@X); out.append((W,ld,W@X@F@X.T@W,F))
    return out
def fit(Y,P):
    q0=np.array([np.einsum('ij,jk,ik->i',Y,W,Y)+ld for W,ld,H,F in P]); q1=np.array([np.einsum('ij,jk,ik->i',Y,W-H,Y)+ld for W,ld,H,F in P])
    return q0.min(0)-q1.min(0),grid[q0.argmin(0)],grid[q1.argmin(0)]
rng=np.random.default_rng(25)
print("knob r | size of shared leftover | scatter with, without shared part | chi2 without scatter (12) | chance in % at null scatter 0.3, 0.45, 0.6, fitted | in errors (fitted)")
for r in (0,.3,.5,.6,.7,.8):
    C=cov(r); assert np.linalg.eigvalsh(C).min()>-1e-9; P=prep(C); L,t0,t1=fit(y[None],P); k=np.argmin(abs(grid-t1[0])); W,ld,H,F=P[k]; b=F@X.T@W@y; se=np.sqrt(b@F@b/(b@b))
    W0=P[0][0]; c0=y@(W0-P[0][2])@y; ch=[]
    for t in (.3,.45,.6,t0[0]):
        Z=rng.multivariate_normal(np.zeros(len(y)),C+t*t*T,size=2000); ch.append((fit(Z,P)[0]>=L[0]).mean()*100)
    print("%.1f | %.2f +- %.2f | %.2f %.2f | %.0f | %s | %.1f"%(r,np.linalg.norm(b),se,t1[0],t0[0],c0," ".join("%.1f"%c for c in ch),norm.isf(ch[-1]/200)))
