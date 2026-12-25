"""Counterexample for logarithms, simple numbers; two ways: 60-digit matrix log, and cov difference = int int K(t,u)/(t u) dt du."""
import numpy as np, sympy as sp
from scipy.linalg import expm
from hunt2 import corrD
from nice_mp import mplog
from pointwise import model, stat
q=sp.Rational; res=[]
for g1 in (5,10,15,20,40):
  for g2 in (q(1,100),q(1,50),q(1,20)):
    for R1 in (0,q(1,10**6),q(1,10**5),q(1,10**4)):
      for R2 in (5,10,15,20):
        for p,r in ((q(1,200),q(1,2)),(q(1,100),q(9,10)),(q(1,100),q(99,100)),(q(1,20),q(9,10)),(q(1,10),q(9,10)),(q(1,4),q(3,4))):
          D=corrD([float(g1),float(g2)],[float(R1),float(R2)],float(r),1.,float(p),'log')
          if D[0]>1e-10: res.append((D[0],(g1,g2),(R1,R2),p,r))
res.sort(key=lambda b:-b[0]); print('logs, wrong sign (r>p, D>0):',len(res)); [print('  ',b) for b in res[:3]]
def quad(g,R,r,G,p):
    g,R=[float(x) for x in g],[float(x) for x in R]; A,J,F=model(g,R,[float(r)]*2,G,float(p)); p0,p1=stat(A,J); o=np.ones(4); Z=(p1@J[1]).sum()
    h=.08; x=np.arange(-26,13,h); E1=[expm(A[1]*np.exp(s)) for s in x]; E0=[expm(A[0]*np.exp(s)) for s in x]
    a=np.array([p1@e@J[1] for e in E1]); b=np.array([e@o for e in E0]); c=np.array([p0@e@J[0] for e in E0]); d=np.array([e@o for e in E1])
    return ((a@b.T).T-(c@d.T)).sum()*h*h/Z
pos=[b for b in res if b[2][0]!=0]
for b in (res[0],pos[0]):
    g,R,p,r=b[1:]; D=mplog(g,R,r,1,p); A=corrD([float(x) for x in g],[float(x) for x in R],float(r),1.,float(p),'log'); sc=A[0]
    print('g',g,'R',R,'p',p,'r',r,'D 60 digits',sp.N(D,12),'cov diff 60 digits',sp.N(mplog(g,R,r,1,p,True),12),'cov diff by integral',quad(g,R,r,1.,p))
