"""Harder tests: (1) every defect has its own bath: does sign(D) show the NET heat flow? (2) second calculation of D by direct
integration over the stays, to check arrow.py; (3) defects that also swap with each other."""
import numpy as np, itertools, sys, os
sys.path.insert(0,os.path.dirname(__file__)); import arrow as a
from scipy.linalg import expm
r=np.random.default_rng(4801)
def flow(g,R,rr,G,p):
    A,J=a.model(g,R,rr,G,p); n=len(A[0]); Q=np.block([[A[0],J[0]],[J[1],A[1]]]); w,v=np.linalg.eig(Q.T); s=np.real(v[:,np.argmin(abs(w))]); s/=s.sum()
    return G*p*s[:n].sum()-G*(1-p)*s[n:].sum()       # energy taken from the own bath and given to the defects
for N in (2,3):
    for log in (True,False):
        tot=bad=0; ex=[]
        for _ in range(8000 if N==2 else 3000):
            g=10**r.uniform(-1.5,1.5,N); R=10**r.uniform(-1.5,1.5,N); G=10**r.uniform(-1.5,1.5); p=r.uniform(.05,.95); h=r.uniform(.05,.95,N)
            D=a.arrow(g,R,list(h),G,p,log)[0]; f=flow(g,R,list(h),G,p)
            if abs(D)>1e-6 and abs(f)>1e-6:
                tot+=1
                if D*f<0: bad+=1; ex.append((abs(D),round(D,5),round(f,5),g.round(3),R.round(3),round(G,3),round(p,3),h.round(3)))
        ex.sort(key=lambda x:-x[0]); print(f"own baths, {N} defects, {'log' if log else 'length'}: {tot} cases, sign differs from net heat flow in {bad}"); print("    largest:",ex[0][1:] if ex else None)
# second way: integrate over a fine grid
g,R,h,G,p=[1.,.3],[.4,1.5],[.2,.2],.6,.7
A,J=a.model(g,R,h,G,p); n=4; one=np.ones(n); x,wx=np.polynomial.legendre.leggauss(200); tt=(x+1)/2; T=np.exp(-14+18*tt); W=wx/2*18*T
def mom(q): 
    P=[expm(A[q]*t) for t in T]; f=np.log(T)
    return sum(w*P_ for w,P_ in zip(W,P))@J[q],sum(w*l*P_ for w,l,P_ in zip(W,f,P))@J[q],sum(w*l*l*P_ for w,l,P_ in zip(W,f,P))@J[q]
m={q:mom(q) for q in (0,1)}; M=m[1][0]@m[0][0]; w,v=np.linalg.eig(M.T); s=np.real(v[:,np.argmin(abs(w-1))]); s/=s.sum(); st={1:s,0:s@m[1][0]}; c=[]
for q in (1,0):
    S=st[q]; N_=st[1-q]; e=S@m[q][1]@one; e2=N_@m[1-q][1]@one; c.append((S@m[q][1]@m[1-q][1]@one-e*e2)/np.sqrt((S@m[q][2]@one-e*e)*(N_@m[1-q][2]@one-e2*e2)))
print("second way D =",c[0]-c[1]," first way D =",a.arrow(g,R,h,G,p)[0])
