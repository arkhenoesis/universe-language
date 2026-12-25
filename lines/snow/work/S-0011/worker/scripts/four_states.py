# A silent engine with four hidden states that all touch the switch differently. Exact fractions, then floating checks.
# Contacts u = 1/2, 2/3, 3/2, 2 ; d = 1/u. Built symmetric: turning the switch over and the order of the hidden states gives the same engine.
#   p0 = d + eps*n, p1 = the same backwards, n at right angles to 1, u, u^2. Then sum J = sum J u = sum J d = 0 but J is not 0.
#   A0: columns add to 0; sum_j (u_j-u_h) A0_jh = u_h^2 - (7/6)(1+rho) u_h + rho ; A0 p0 = J. Linear, solved for the largest least rate.
import sympy as sp,numpy as np
from scipy.optimize import linprog
from engine import *
Q=sp.Rational;u=[Q(1,2),Q(2,3),Q(3,2),Q(2)];d=[1/v for v in u];n=4;rho=Q(2);N=[1/sp.prod([u[i]-u[j] for j in range(4) if j!=i]) for i in range(4)];N=[v/max(map(abs,N)) for v in N]
pairs=[(j,h) for h in range(4) for j in range(4) if j!=h]
def solve(eps):
    p0=[d[h]+eps*N[h] for h in range(4)];p1=p0[::-1];J=[u[h]*p0[h]-d[h]*p1[h] for h in range(4)];M=sp.zeros(8,12);b=sp.zeros(8,1)
    for c,(j,h) in enumerate(pairs):M[h,c]=u[j]-u[h];M[4+j,c]+=p0[h];M[4+h,c]-=p0[h]
    for h in range(4):b[h]=u[h]**2-Q(7,6)*(1+rho)*u[h]+rho;b[4+h]=J[h]
    m=np.array(M.tolist(),float);z=linprog(np.r_[np.zeros(12),-1],A_eq=np.c_[m,np.zeros(8)],b_eq=np.array(b.tolist(),float)[:,0],A_ub=np.c_[-np.eye(12),np.ones(12)],b_ub=np.zeros(12),bounds=[(0,50)]*12+[(None,None)]);return p0,p1,J,M,b,z
for eps in(Q(1,20),Q(1,10),Q(1,5),Q(3,10)):
    s=solve(eps);print("eps",eps,"least p0 %.3f"%min(s[0]),"least hidden rate","%.4f"%s[5].x[-1] if s[5].status==0 else "none")
    if s[5].status==0 and s[5].x[-1]>.02 and min(s[0])>0:best=(eps,s)
eps,(p0,p1,J,M,b,z)=best;_,piv=M.rref();free=[c for c in range(12) if c not in piv];x=[None]*12
for c in free:x[c]=Q(round(z.x[c]*20),20)
y=(M[:,list(piv)]).gauss_jordan_solve(b-M[:,free]*sp.Matrix([x[c] for c in free]))[0]
for i,c in enumerate(piv):x[c]=y[i]
assert min(x)>0,x
A0=sp.zeros(4)
for c,(j,h) in enumerate(pairs):A0[j,h]=x[c];A0[h,h]-=x[c]
A1=sp.Matrix(4,4,lambda i,j:A0[3-i,3-j]);U,D=sp.diag(*u),sp.diag(*d);W=sp.Matrix(sp.BlockMatrix([[A0-U,D],[U,A1-D]]).as_explicit());p=sp.Matrix(p0+p1);tot=sum(p);p=p/tot;J=[v/tot for v in J]
R=sp.zeros(4,8)
for h in range(4):R[0,h]=1;R[1,h]=u[h];R[2,4+h]=1;R[3,4+h]=d[h]
L=(R*W)*R.T*(R*R.T).inv()
print("eps",eps,"\nA0 =",A0.tolist(),"\nexact: rest state",W*p==sp.zeros(8,1),"| closed law for (P0, sum u p0, P1, sum d p1):",R*W-L*R==sp.zeros(4,8),"| sums J, Ju, Jd:",sum(J),sum(a*b for a,b in zip(J,u)),sum(a*b for a,b in zip(J,d)))
print("p0 =",list(p[:4]),"p1 = the same backwards; J =",J)
f=lambda M:np.array(M.tolist(),float);uf,df=np.array(u,float),np.array(d,float);a0,a1,pf=f(A0),f(A1),f(p)[:,0];Wf=f(W);r=np.random.default_rng(1);T=np.linspace(.05,12,30)
print("heat %.4f"%heat(Wf,pf),"arrow in the record %.1e"%arrow(Wf,4,r))
print("largest misfit of the answer, by share:",["%.1f: %.1e"%(a,np.abs(answer_minus_rule(uf,df,a0,a1,a,T)).max()) for a in(0,.2,.5,1)],"| shares that differ (.3 .6 .5 .8): %.1e"%np.abs(answer_minus_rule(uf,df,a0,a1,np.array([.3,.6,.5,.8]),T)).max())
for F in(.1,.5,1.,2.):print("arrow in the record while a steady push %.1f lasts: share 1/2: %.1e, share 1: %.1e"%(F,arrow(pushed(uf,df,a0,a1,F,.5),4,r),arrow(pushed(uf,df,a0,a1,F,1.),4,r)))
q=two([2,1],[1,2],[[1,3],[1,1]]);print("for comparison, two hidden states, blind record, push 1, share 1/2 and 1: %.1e %.1e"%tuple(arrow(pushed(*q,1.,a),2,r) for a in(.5,1.)))
