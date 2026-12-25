"""One hidden part: K(t,u)=beta1(t) beta0(u) S. Closed form of S by sympy."""
import sympy as sp
g,R,G,p,r=sp.symbols('g R G p r',positive=True); a=G*(1-p); b=G*p
J1=sp.Matrix([[a,g],[0,a]]); J0=sp.Matrix([[b,0],[g,b]]); u=R*r; d=R*(1-r)
A1=sp.Matrix([[-u-a-g,u],[d,-d-a]]); A0=sp.Matrix([[-u-b,u],[d,-d-b-g]]); one=sp.ones(2,1)
assert sp.simplify(A1*one+J1*one)==sp.zeros(2,1) and sp.simplify(A0*one+J0*one)==sp.zeros(2,1)
Q=sp.Matrix(sp.BlockMatrix([[A0,J0],[J1,A1]]))
x=sp.symbols('x0:4'); X=sp.Matrix([x]); s=sp.solve(list(X*Q)[:3]+[sum(x)-1],x,dict=True)[0]
pi=[sp.factor(s[v]) for v in x]; print('pi(q f = 00,01,10,11):'); [print('  ',v) for v in pi]
pi0=sp.Matrix([pi[:2]]); pi1=sp.Matrix([pi[2:]])
S=sp.factor((pi1*A1*J1*A0*one-pi0*A0*J0*A1*one)[0]); print('S =',S)
n,den=sp.fraction(S); print('S/(p-r) at r=p:',sp.factor(sp.cancel(S/(p-r)).subs(r,p)))
