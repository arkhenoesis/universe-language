# Engines with J_h = 0 in every hidden state: the push misfit vanishes for every split, also when shares differ from state to state.
# A: three different contacts, record without arrow through a symmetric table H (not diagonal). B: mirror engine, states 1 and 2 with equal contact.
import sympy as sp,numpy as np
from scipy.optimize import linprog
from engine import *
Q=sp.Rational;r=np.random.default_rng(4);T=np.linspace(.05,12,30);F=lambda M:np.array(sp.Matrix(M).tolist(),float)
off=[(i,j) for i in range(3) for j in range(3) if i!=j]
def report(nm,u,d,A0,A1,p):
    U,D=sp.diag(*u),sp.diag(*d);W=sp.Matrix(sp.BlockMatrix([[A0-U,D],[U,A1-D]]).as_explicit());p=sp.Matrix(p)/sum(p);J=[u[h]*p[h]-d[h]*p[3+h] for h in range(3)]
    print("\n"+nm,"\nu =",u,"d =",d,"\nA0 =",A0.tolist(),"\nA1 =",A1.tolist(),"\np =",list(p))
    print("exact: rest state",W*p==sp.zeros(6,1),"| columns",all(sum(A0[:,h])==0 and sum(A1[:,h])==0 for h in range(3)),"| J =",J,"| least hidden rate",min(A[i,j] for A in(A0,A1) for i,j in off))
    print("exact: loop currents 1->2 in x=0, x=1:",A0[1,0]*p[0]-A0[0,1]*p[1],A1[1,0]*p[3]-A1[0,1]*p[4])
    q=(F(u)[:,0],F(d)[:,0],F(A0),F(A1));w=F(W);print("heat %.4f, arrow in the record %.1e"%(heat(w,rest(w)),arrow(w,3,r)))
    for s in(0,.5,1,np.array([.3,.3,.8]),np.array([.1,.6,.9])):print("  share",s,"largest misfit %.1e"%np.abs(answer_minus_rule(*q,s,T)).max(),end=";")
    print();
    for f in(.1,.5,1.,2.):print("  arrow in the record while a steady push %.1f lasts: share 1/2 %.1e, 1 %.1e, 0 %.1e"%(f,*[arrow(pushed(*q,f,a),3,r,m=9,k=25) for a in(.5,1.,0.)]))
    print("  eigenvalues of W",np.round(np.sort_complex(np.linalg.eigvals(w)),4))
    for nm,B,s in(("x=0",q[2]-np.diag(q[0]),q[1]*rest(w)[3:]),("x=1",q[3]-np.diag(q[1]),q[0]*rest(w)[:3])):                      # completely monotone would need signs + - + - ...
        out=q[0] if nm=="x=0" else q[1];g=[(-1)**k*np.array([out@np.linalg.matrix_power(B,k)@expm(B*t)@s for t in np.linspace(0,6,61)]) for k in range(7)]
        print("  stay lengths at",nm,": exponents",np.round(np.linalg.eigvals(B),3),"signs as in a balanced system up to 6th derivative:",all(v.min()>-1e-9 for v in g))
# A
u=[Q(1,2),Q(1),Q(2)];d=[1/v for v in u];best=None
for a in[Q(k,100) for k in range(-40,41,2) if k]:
  for w0 in([1,1,1],[2,1,Q(1,2)],[4,2,1],[4,1,Q(1,4)]):
    p0=[Q(v) for v in w0];h12=a/(u[0]-u[1]);h13=-a/(u[0]-u[2]);h23=a/(u[1]-u[2]);H=sp.Matrix([[p0[0]-h12-h13,h12,h13],[h12,p0[1]-h12-h23,h23],[h13,h23,p0[2]-h13-h23]])
    G=sp.diag(*u)*H*sp.diag(*u);p1=[u[i]**2*p0[i] for i in range(3)];assert list(G*sp.ones(3,1))==p1
    E=[sp.Matrix(3,3,lambda i,j:int({i,j}=={x,y})) for x,y in((0,1),(0,2),(1,2))]
    def lin(K,p,V):b=K*sp.diag(*[-V[i]/p[i] for i in range(3)])+sp.diag(*V);return b,[K*(e-sp.diag(*[(e*sp.Matrix(p))[i]/p[i] for i in range(3)])) for e in E]
    sol=[]
    for K,p,V in((H,p0,u),(G,p1,d)):
        B,L=lin(K,p,V);b=F(B);l=[F(m) for m in L];z=linprog([0,0,0,-1],A_ub=[[-m[i,j] for m in l]+[1] for i,j in off],b_ub=[b[i,j] for i,j in off],bounds=[(-8,8)]*3+[(None,1)])
        if z.status or z.x[-1]<=.02:break
        y=[Q(round(v*50),50) for v in z.x[:3]];A=B+sum((y[i]*L[i] for i in range(3)),sp.zeros(3));sol.append(A)
    if len(sol)<2 or min(A[i,j] for A in sol for i,j in off)<=0:continue
    A0,A1=sol;w=build(F(u)[:,0],F(d)[:,0],F(A0),F(A1));pd=np.linalg.eigvalsh(F(H)).min();s=heat(w,rest(w))
    if pd>0 and(best is None or s>best[0]):best=(s,pd,A0,A1,p0+p1,H,a)
print("A: engines found:",best is not None)
if best:s,pd,A0,A1,p,H,a=best;report("ENGINE A (three contacts), H = %s, least eigenvalue of H %.3f"%(H.tolist(),pd),u,d,A0,A1,p)
# B
def cyc(kp,km):M=sp.zeros(3);[M.__setitem__(((h+1)%3,h),kp) or M.__setitem__(((h-1)%3,h),km) for h in range(3)];return M-sp.diag(*[kp+km]*3)
u=[Q(2),Q(2),Q(1,2)];d=[1/v for v in u];p1=[a/b for a,b in zip(u,d)];S=sp.Matrix([[0,1,1],[1,0,1],[1,1,0]]);A1=sp.Matrix(3,3,lambda i,j:S[i,j]/p1[j] if i!=j else 0);A1=A1-sp.diag(*[sum(A1[:,h]) for h in range(3)])
report("ENGINE B (mirror, drive only at x=0)",u,d,cyc(Q(2),Q(1,10)),A1,[1,1,1]+p1)
