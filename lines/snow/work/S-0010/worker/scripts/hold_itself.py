# Light trial. 12 (or 24) equal light bodies on one even circle each, placed by the turns of a tetrahedron (cube).
# Bodies of equal round time: slow motion of the places along the circles is  l_i'' = -3 mu n^2 dU/dl_i,
# U = sum over pairs of the mean over one round of ( 1/distance - cos(angle) ).  (1/distance has the sign of a REPULSION.)
# The start frame (x0, v0, p = x0 x v0) matters only through p: a common shift in time changes nothing. So scan p.
# Printed: how many p give growth rate zero in all 12 directions, and how far these bodies stay apart.
import numpy as np
from itertools import permutations, product
def group(cube):
    G=[]
    for p in permutations(range(3)):
        for s in product([1,-1],repeat=3):
            M=np.zeros((3,3))
            for i in range(3):M[i,p[i]]=s[i]
            if np.linalg.det(M)>0 and (cube or np.prod(s)==1):G.append(M)
    return np.array(G)
t=np.arange(720)*2*np.pi/720
def frame(p):
    p=p/np.linalg.norm(p);a=np.cross(p,[.123,.456,.789]);a/=np.linalg.norm(a);return a,np.cross(p,a)
def hessian(G,p):
    "second derivatives of U in the 12 places; also least distance"
    a,b=frame(p);X=np.einsum('gij,jt->git',G,np.outer(a,np.cos(t))+np.outer(b,np.sin(t)));V=np.einsum('gij,jt->git',G,np.outer(b,np.cos(t))-np.outer(a,np.sin(t)))
    N=len(G);H=np.zeros((N,N));g=np.zeros(N);dm=9
    c=np.einsum('it,jit->jt',X[0],X)[1:];D=np.sqrt(np.maximum(2-2*c,1e-12));dm=D.min()
    # f(c) = 1/sqrt(2-2c) - c ; derivatives along both places
    f1=D**-3-1;f2=3*D**-5
    ci=np.einsum('it,jit->jt',V[0],X)[1:];cj=np.einsum('it,jit->jt',X[0],V)[1:];cij=np.einsum('it,jit->jt',V[0],V)[1:]
    row=np.r_[0,(f2*ci*cj+f1*cij).mean(1)];g0=(f1*ci).mean()*(N-1);row[0]=(f2*ci*ci-f1*c).mean(1).sum()
    # H(g,h) depends only on g^-1 h
    key={tuple(np.round(M).astype(int).ravel()):k for k,M in enumerate(G)};i0=[k for k,M in enumerate(G) if np.allclose(M,np.eye(3))][0]
    return row,key,i0,g0,dm
def full(G,p):
    # put the identity first
    k=[i for i,M in enumerate(G) if np.allclose(M,np.eye(3))][0];G=np.concatenate([G[k:k+1],np.delete(G,k,0)])
    row,key,_,g0,dm=hessian(G,p);N=len(G)
    H=np.array([[row[key[tuple(np.round(G[a].T@G[b]).astype(int).ravel())]] for b in range(N)] for a in range(N)])
    return H,g0,dm
if __name__=="__main__":
    r=np.random.default_rng(1)
    for nm,cube,n in(("12 bodies, tetrahedron",0,1500),("24 bodies, cube",1,500)):
        G=group(cube);R=[]
        for z in range(n):
            p=r.normal(size=3);p/=np.linalg.norm(p);H,g0,dm=full(G,p);w=np.linalg.eigvalsh((H+H.T)/2);R.append((w[0],w[-1],dm,abs(g0),np.abs(H-H.T).max(),*p))
        R=np.array(R);ok=R[(R[:,2]>.05)]
        print(nm,": directions tried",n,", least distance > 0.05 in",len(ok))
        print("   largest |mean push along the circle|/scale %.1e, asymmetry %.1e (checks, among those)"%((ok[:,3]/ok[:,1]).max(),(ok[:,4]/ok[:,1]).max()))
        st=ok[ok[:,0]>-1e-6*ok[:,1]];print("   self-holding (no growing direction):",len(st))
        for q in ok[np.argsort(-ok[:,2])][:4]:print("   widest apart %.3f: least and largest curvature %.2f %.2f, growth rate / (n sqrt(mu)) = %.2f, p = %s"%(q[2],q[0],q[1],np.sqrt(max(0,-3*q[0])),np.round(q[5:],3)))
        for q in st[np.argsort(-st[:,2])][:4]:print("   HOLDS: apart %.3f curvature %.2e %.2f p = %s"%(q[2],q[0],q[1],np.round(q[5:],4)))
        print("   growth rate / (n sqrt(mu)), middle half of cases:",np.round(np.quantile(np.sqrt(np.maximum(0,-3*ok[:,0])),[.25,.5,.75]),2))
