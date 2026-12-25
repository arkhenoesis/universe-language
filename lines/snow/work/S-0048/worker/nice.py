"""Simple numbers for the counterexample: float scan, then exact fractions (lengths) and 60-digit arithmetic (logs)."""
import numpy as np, itertools, sympy as sp, mpmath as mp
from hunt2 import corrD
from extreme import exact
q=sp.Rational; res={'length':[],'log':[]}
for kind in res:
    for g1 in (2,5,10,20):
        for R1 in (q(1,10000),q(1,1000),q(1,100)):
            for g2 in (q(1,50),q(1,20),q(1,10),q(1,5),q(1,2)):
                for R2 in (2,5,10,20):
                    for p in (q(1,200),q(1,100),q(1,50),q(1,20),q(1,10)):
                        for r in (q(1,2),q(9,10),q(99,100)):
                            D=corrD([float(g1),float(g2)],[float(R1),float(R2)],float(r),1.,float(p),kind)
                            if D[0]>1e-9: res[kind].append((D[0],D[1],D[2],(g1,g2),(R1,R2),p,r))
    res[kind].sort(key=lambda x:-x[0]); print(kind,'wrong sign (r>p, D>0):',len(res[kind])); [print('  ',b) for b in res[kind][:4]]
    print('   with p>=1/20:',[b for b in res[kind] if b[5]>=q(1,20)][:2]); print('   with R1>=1/1000:',[b for b in res[kind] if b[4][0]>=q(1,1000)][:2])
b=res['length'][0]; e=exact(list(b[3]),list(b[4]),[b[6]]*2,1,b[5]); print('EXACT covariance difference, lengths:',b[3:],e[0],float(e[0]),' D =',float(e[0])/float(e[3]*e[4])**.5)
def mplog(g,R,r,G,p):
    mp.mp.dps=60; N=2; F=list(itertools.product((0,1),repeat=N)); n=4; ix={f:i for i,f in enumerate(F)}; f_=lambda z: mp.mpf(sp.Rational(z).p)/sp.Rational(z).q
    g=[f_(z) for z in g];R=[f_(z) for z in R];r=f_(r);G=f_(G);p=f_(p); A=[mp.zeros(n),mp.zeros(n)];J=[mp.zeros(n),mp.zeros(n)]
    for s in (0,1):
        for f in F:
            i=ix[f]
            for k in range(N):
                j=ix[f[:k]+(1-f[k],)+f[k+1:]]; a=R[k]*((1-r) if f[k] else r); A[s][i,j]+=a;A[s][i,i]-=a
                if f[k]!=s: J[s][i,j]+=g[k];A[s][i,i]-=g[k]
            a=G*((1-p) if s else p); J[s][i,i]+=a;A[s][i,i]-=a
    M=mp.zeros(8)
    for i in range(4):
        for j in range(4): M[j,i]=A[0][i,j];M[j+4,i]=J[0][i,j];M[j+4,i+4]=A[1][i,j];M[j,i+4]=J[1][i,j]
    for j in range(8): M[7,j]=1
    rhs=mp.zeros(8,1); rhs[7]=1; pi=mp.lu_solve(M,rhs); p0=pi[:4].T if False else mp.matrix([[pi[i] for i in range(4)]]); p1=mp.matrix([[pi[i+4] for i in range(4)]]); one=mp.ones(4,1)
    Z=(p1*J[1]*one)[0]; a=p1*J[1]/Z; b=p0*J[0]/Z
    def lg(X):
        w,V=mp.eig(-X); return V*mp.diag([mp.log(mp.re(z)) for z in w])*V**-1
    X1,X0=-lg(A[1]),-lg(A[0]); I1,I0=(-A[1])**-1,(-A[0])**-1
    m1=(b*X1*one)[0];m0=(a*X0*one)[0]; v1=(b*X1*X1*one)[0]-m1**2+mp.pi**2/6; v0=(a*X0*X0*one)[0]-m0**2+mp.pi**2/6
    return mp.re(((b*X1*I1*J[1]*X0*one)[0]-(a*X0*I0*J[0]*X1*one)[0])/mp.sqrt(v1*v0))
for b in res['log'][:1]: print('60 digits, logs:',b[3:],mp.nstr(mplog(b[3],b[4],b[6],1,b[5]),15))
b=res['length'][0]; print('60 digits, logs, at the length case:',mp.nstr(mplog(b[3],b[4],b[6],1,b[5]),15))
