"""60-digit D for logarithms (routine of nice.py, no scan)."""
import itertools, sympy as sp, mpmath as mp
def mplog(g,R,r,G,p,cov=False):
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
    d=(b*X1*I1*J[1]*X0*one)[0]-(a*X0*I0*J[0]*X1*one)[0]
    return mp.re(d) if cov else mp.re(d/mp.sqrt(v1*v0))
