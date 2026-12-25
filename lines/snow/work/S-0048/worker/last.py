"""(a) hand route to S for one part; (b) simplest case with two different baths, both colder than p, and wrong sign; (c) swaps among the hidden parts."""
import sympy as sp, itertools, numpy as np
from extreme import exact
from pointwise import model, stat
g,R,G,p,r=sp.symbols('g R G p r',positive=True); a=G*(1-p);b=G*p; De=G*R+G*g+R*g
m=p-g*R*(p-r)/De; n=r+g*G*(p-r)/De; Y=(b*n+R*r*m)/(G+R)
S=g*(g*b*(1-m-n)+g**2*(n-m)+(a-b)*(b*n-g*m)-(a-b)*G*Y)
T=G**2*g**2*R*(p-r)*(2*G*p*(1-p)+R*(p+r-2*p*r))/((G+R)*De)
print('hand route - closed form =',sp.simplify(S-T))
q=sp.Rational; L=[]
for g in itertools.product((q(1,10),1,10),repeat=2):
    for R in itertools.product((q(1,10),1,10),repeat=2):
        for p,rr in ((q(1,2),(q(1,10),q(2,5))),(q(3,4),(q(1,4),q(1,2))),(q(9,10),(q(1,2),q(1,10)))):
            e=exact(list(g),list(R),list(rr),1,p)
            if e[0]<0: L.append((float(e[0])/float(e[3]*e[4])**.5,e[0],g,R,p,rr))
L.sort(key=lambda b:b[0]); print('both baths colder, wrong sign:',len(L),'of',81*3); [print('  ',b) for b in L[:3]]
def D(X):
    A,J,F=model([5.,.2],[1e-4,5.],[.9,.9],1.,.005,np.full((2,2),X)); p0,p1=stat(A,J);o=np.ones(4);Z=(p1@J[1]).sum();I=[np.linalg.inv(-x) for x in A]
    return (p1@I[1]@J[1]@I[0]@o-p0@I[0]@J[0]@I[1]@o)/Z
print('hidden swap rate and cov diff (r>p):',[(X,D(X)) for X in (0,1e-5,1e-4,1e-3,1e-2,1.)])
