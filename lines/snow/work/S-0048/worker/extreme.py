"""Two hidden parts, p=0, r=1 (edge of the model): exact D for lengths, G=1."""
import sympy as sp, itertools
def exact(g,R,rr,G,p):
    N=len(g); F=list(itertools.product((0,1),repeat=N)); n=len(F); ix={f:i for i,f in enumerate(F)}
    A=[sp.zeros(n),sp.zeros(n)]; J=[sp.zeros(n),sp.zeros(n)]
    for q in (0,1):
        for f in F:
            i=ix[f]
            for k in range(N):
                j=ix[f[:k]+(1-f[k],)+f[k+1:]]; a=R[k]*((1-rr[k]) if f[k] else rr[k]); A[q][i,j]+=a; A[q][i,i]-=a
                if f[k]!=q: J[q][i,j]+=g[k]; A[q][i,i]-=g[k]
            a=G*((1-p) if q else p); J[q][i,i]+=a; A[q][i,i]-=a
    Q=sp.Matrix(sp.BlockMatrix([[A[0],J[0]],[J[1],A[1]]])); M=Q.T; M[2*n-1,:]=sp.ones(1,2*n); b=sp.zeros(2*n,1); b[2*n-1]=1
    pi=M.LUsolve(b).applyfunc(sp.cancel); p0=pi[:n,:].T; p1=pi[n:,:].T; one=sp.ones(n,1)
    z=sp.cancel((p1*J[1]*one)[0]); y0=(-A[0]).LUsolve(one); y1=(-A[1]).LUsolve(one)
    c10=(p1*(-A[1]).LUsolve(J[1]*y0))[0]/z; c01=(p0*(-A[0]).LUsolve(J[0]*y1))[0]/z
    m1=sum(p1)/z; m0=sum(p0)/z; v1=2*(p1*y1)[0]/z-m1**2; v0=2*(p0*y0)[0]/z-m0**2
    return sp.cancel(c10-c01),c10-m1*m0,c01-m1*m0,v1,v0
if __name__=='__main__':
    q=sp.Rational; best=[]
    for g1 in (1,2,3,5,10):
      for R1 in (q(1,100),q(1,10),q(1,1000)):
        for g2 in (q(1,10),q(1,5),q(1,2),1):
          for R2 in (2,5,10):
            for p,r in ((0,1),(q(1,10),q(9,10)),(q(1,4),q(3,4))):
              e=exact([g1,g2],[R1,R2],[r,r],1,p); D=float(e[0])/float(e[3]*e[4])**.5
              if D>1e-9: best.append((D,g1,g2,R1,R2,p,r,e[0]))
    best.sort(key=lambda x:-x[0]); print('wrong sign (r>p but D>0):',len(best)); [print(' ',b) for b in best[:12]]
    print('least extreme baths:',[b for b in best if b[5]!=0][:5])
