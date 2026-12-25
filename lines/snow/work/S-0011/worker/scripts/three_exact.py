# Three hidden states, three contacts, record without arrow, and the balance rule at every time for a push with share 1/2: exact fractions.
#   A0 = U + H Y0, A1 = D + U H U Y1 (Y symmetric, Y0 p0 = -u, Y1 p1 = -d), p0 = H 1, p1 = U H u, J = U p0 - D p1.
#   Push: (J;J) shall be an eigenvector of W: A1 J = -(lam+delta) J, A0 J = -(lam-delta) J, delta = u - d. Linear in Y0, Y1, lam.
import numpy as np,sympy as sp,time
from scipy.optimize import linprog
from engine import *
r=np.random.default_rng(2);t=time.time();Q=sp.Rational;best=None;ok=tries=0
E=[np.array(m,float) for m in([[0,1,0],[1,0,0],[0,0,0]],[[0,0,1],[0,0,0],[1,0,0]],[[0,0,0],[0,0,1],[0,1,0]])]
def parts(u,H,F=float):
    u=np.array(u);H=np.array(H);d=1/u;p0=H.sum(1);G=H*np.outer(u,u);p1=G.sum(1);return u,d,H,G,p0,p1,u*p0-d*p1
def system(u,d,H,G,p0,p1,J):
    "unknowns y0(3), y1(3), lam. returns base and directions of (A0,A1), and equations"
    def lin(K,p,b,V):
        base=np.diag(V)+K@np.diag(b/p);return base,[K@(e-np.diag(e@p/p)) for e in E]
    B0,L0=lin(H,p0,-u,u);B1,L1=lin(G,p1,-d,d);de=u-d
    A=np.zeros((6,7));A[:3,:3]=np.array([l@J for l in L0]).T;A[3:,3:6]=np.array([l@J for l in L1]).T;A[:3,6]=J;A[3:,6]=J
    return B0,L0,B1,L1,A,np.r_[de*J-B0@J,-de*J-B1@J]
off=[(i,j) for i in range(3) for j in range(3) if i!=j]
while time.time()-t<60:
    tries+=1;u=[Q(int(a),int(b)) for a,b in r.integers(1,7,(3,2))]
    if len(set(u))<3:continue
    h=[Q(int(v),10) for v in r.integers(-6,7,2)];D3=[v-1/v for v in u];g=lambda i,j:(u[i]-u[j])*(D3[i]-D3[j]);h12=-(h[0]*g(0,1)+h[1]*g(0,2))/g(1,2);dg=[Q(int(v),10) for v in r.integers(2,20,3)]
    Hs=sp.Matrix([[dg[0],h[0],h[1]],[h[0],dg[1],h12],[h[1],h12,dg[2]]]);P=parts([float(v) for v in u],np.array(Hs.tolist(),float))
    s=P[4].sum()+P[5].sum()
    if min(P[4].min(),P[5].min())<=.02*s or np.abs(P[6]).max()<.005*s:continue
    B0,L0,B1,L1,A,b=system(*P);Au=[];bu=[]
    for i,j in off:Au.append(np.r_[[-l[i,j] for l in L0],0,0,0,0,1]);bu.append(B0[i,j]);Au.append(np.r_[0,0,0,[-l[i,j] for l in L1],0,1]);bu.append(B1[i,j])
    z=linprog(np.r_[np.zeros(7),-1],A_eq=np.c_[A,np.zeros(6)],b_eq=b,A_ub=np.array(Au),b_ub=bu,bounds=[(-200,200)]*7+[(None,5)])
    if z.status==0 and z.x[-1]>0:
        ok+=1;v=z.x[-1]*np.abs(P[6]).max()/s
        if best is None or v>best[0]:best=(v,u,Hs,z.x)
print("tries %d, engines %d"%(tries,ok))
if best:
    v,u,H,x=best;d=[1/a for a in u];one=sp.ones(3,1);U,D=sp.diag(*u),sp.diag(*d);p0=H*one;G=U*H*U;p1=G*one;J=U*p0-D*p1;y=sp.symbols("y0:6");lam=sp.symbols("lam")
    def Y(a,p,b):
        M=sp.Matrix([[0,a[0],a[1]],[a[0],0,a[2]],[a[1],a[2],0]]);c=M*p;return M+sp.diag(*[(b[i]-c[i])/p[i] for i in range(3)])
    A0=U+H*Y(y[:3],p0,[-a for a in u]);A1=D+G*Y(y[3:],p1,[-a for a in d]);de=sp.diag(*[a-c for a,c in zip(u,d)])
    S=sp.solve(list(A0*J+(lam*sp.eye(3)-de)*J)+list(A1*J+(lam*sp.eye(3)+de)*J),list(y)+[lam],dict=True)[0];free=[q for q in list(y)+[lam] if q not in S];val={q:Q(round(x[(list(y)+[lam]).index(q)]*20),20) for q in free}
    f=lambda M:sp.simplify(M.subs(S).subs(val));A0,A1=f(A0),f(A1);tot=sum(p0)+sum(p1);W=sp.Matrix(sp.BlockMatrix([[A0-U,D],[U,A1-D]]).as_explicit());p=sp.Matrix(list(p0)+list(p1))/tot;J=J/tot;w=sp.Matrix(list(J)+list(J))
    print("u =",u,"\nA0 =",A0.tolist(),"\nA1 =",A1.tolist(),"\np =",list(p),"\nJ =",list(J),"\nexact: rest state",sp.simplify(W*p)==sp.zeros(6,1),"| columns",sum(A0)==0 and sum(A1)==0,"| W w = -lam w",sp.simplify(W*w+lam.subs(S).subs(val)*w)==sp.zeros(6,1),"| least hidden rate",min(float(A[i,j]) for A in(A0,A1) for i,j in off),"| symmetric tables (record): built in")
    F=lambda M:np.array(M.tolist(),float);uf,df=np.array(u,float),np.array(d,float);a0,a1=F(A0),F(A1);Wf=F(W);T=np.linspace(.05,20,30);q=(uf,df,a0,a1)
    print("heat %.4f, arrow in the record %.1e, largest misfit by share"%(heat(Wf,rest(Wf)),arrow(Wf,3,r)),["%.1f: %.1e"%(a,np.abs(answer_minus_rule(*q,a,T)).max()) for a in(.5,.2,0,1)],"| sum J u = %.4f (misfit of the up jumps right after a kick)"%(F(J)[:,0]@uf))
