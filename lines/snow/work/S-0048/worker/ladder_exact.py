"""3-level ladder n=0,1,2 with one bath r: exact D for lengths, simple numbers; r=p must give 0."""
import sympy as sp, itertools
q=sp.Rational
def D(g,R,r,G,p):
    A=[sp.zeros(3),sp.zeros(3)];J=[G*p*sp.eye(3),G*(1-p)*sp.eye(3)]
    for k in (0,1):
        J[1][k,k+1]=g[k];J[0][k+1,k]=g[k]
        for s in (0,1): A[s][k,k+1]=R[k]*r;A[s][k+1,k]=R[k]*(1-r)
    for s in (0,1):
        for i in range(3): A[s][i,i]=-sum(A[s][i,j] for j in range(3) if j!=i)-sum(J[s][i,:])
    Q=sp.Matrix(sp.BlockMatrix([[A[0],J[0]],[J[1],A[1]]]));v=Q.T.nullspace()[0];v=v/sum(v);p0=v[:3,:].T;p1=v[3:,:].T;o=sp.ones(3,1);z=(p1*J[1]*o)[0]
    y0=(-A[0]).LUsolve(o);y1=(-A[1]).LUsolve(o);m1=sum(p1)/z;m0=sum(p0)/z
    c=(p1*(-A[1]).LUsolve(J[1]*y0))[0]/z;d=(p0*(-A[0]).LUsolve(J[0]*y1))[0]/z;return sp.cancel(c-d),float(c-d)/float((2*(p1*y1)[0]/z-m1**2)*(2*(p0*y0)[0]/z-m0**2))**.5
print('balance:',D([1,2],[3,1],q(1,3),1,q(1,3))[0]); L=[]
for g in itertools.product((q(1,10),1,10),repeat=2):
    for R in itertools.product((q(1,10),1,10),repeat=2):
        for p,r in ((q(1,10),q(1,5)),(q(1,4),q(1,2)),(q(1,4),q(3,4)),(q(2,3),q(1,3))):
            d=D(g,R,r,1,p)
            if d[0]*(p-r)<0: L.append((abs(d[1]),d[1],d[0],g,R,p,r))
L.sort(key=lambda b:-b[0]);print('wrong sign in',len(L),'of',81*4);[print('  ',b[1:]) for b in L[:3]];print('  with g=(1,1):',[b[1:] for b in L if b[3]==(1,1)][:2])
