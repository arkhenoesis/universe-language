"""All pieces of the smallest case g=(5,1/10), R=(0,5), G=1, p=0, r=1, for a check by hand. Order of (f1,f2): 00,01,10,11."""
import sympy as sp
q=sp.Rational; g1,g2,R,G=5,q(1,10),5,1
s=g1+g2
# stay in 0: exit at g1 f1 + g2 f2 ; f2 goes 0->1 at R. stay in 1: exit at G+g1(1-f1)+g2(1-f2).
A0=sp.Matrix([[-R,R,0,0],[0,-g2,0,0],[0,0,-g1-R,R],[0,0,0,-s]]); J0=sp.Matrix([[0,0,0,0],[g2,0,0,0],[g1,0,0,0],[0,g1,g2,0]])
A1=sp.Matrix([[-G-s-R,R,0,0],[0,-G-g1,0,0],[0,0,-G-g2-R,R],[0,0,0,-G]]); J1=sp.Matrix([[G,g2,g1,0],[0,G,0,g1],[0,0,G,g2],[0,0,0,G]])
Q=sp.Matrix(sp.BlockMatrix([[A0,J0],[J1,A1]])); o=sp.ones(4,1); v=Q.T.nullspace()[0]; v=v/sum(v); p0=v[:4,:].T;p1=v[4:,:].T
y0=(-A0).LUsolve(o);y1=(-A1).LUsolve(o); z=(p1*J1*o)[0]
print('pi0',list(p0));print('pi1',list(p1));print('flux',z);print('mean stay left in 0',list(y0));print('mean stay left in 1',list(y1))
a=(p1*(-A1).LUsolve(J1*y0))[0]/z; b=(p0*(-A0).LUsolve(J0*y1))[0]/z
print('E(stay1*next stay0) =',a,float(a),' E(stay0*next stay1) =',b,float(b),' difference',a-b,float(a-b))
