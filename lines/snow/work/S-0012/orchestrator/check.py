# My own check of two numbers of worker/idea.md.
import numpy as np
from math import comb
from scipy.linalg import expm
p=.15/1.15;print("ClC-0, second row: chance of 9 or more of 17 loops against the drive, if every loop paid in full: 1 in %.0f"%(1/sum(comb(17,k)*p**k*(1-p)**(17-k) for k in range(9,18))))
def arrow(s,u=(2.,1.),d=(1.,.5),o0=(1.,3.),o1=(3.,1.)):
    "one hidden bit, products 2 and 0.5; hidden flips times s. Arrow = information per pair of neighbouring stays (closed, open) against the same read backwards"
    u,d=np.array(u),np.array(d);K=[np.array([[-o0[x],o1[x]],[o0[x],-o1[x]]])*s for x in(0,1)];G0,G1=K[0]-np.diag(u),K[1]-np.diag(d)
    W=np.block([[G0,np.diag(d)],[np.diag(u),G1]]);M=W.copy();M[-1]=1;q=np.linalg.solve(M,[0,0,0,1.]);p0,p1=q[:2],q[2:];J=u[0]*p0[0]-d[0]*p1[0]
    heat=sum((W[i,j]*q[j]-W[j,i]*q[i])*np.log(W[i,j]/W[j,i]) for i in range(4) for j in range(i) if W[i,j]>0);F=(u*p0).sum()
    # law of (stay a at 0, then stay b at 1) and of (stay b at 1, then stay a at 0); substitution on a grid fine near 0
    g=np.concatenate([[0],np.logspace(-3-np.log10(s),np.log10(25),260)]);w=np.gradient(g)
    E0=[expm(G0*a) for a in g];E1=[expm(G1*b) for b in g]
    A=np.array([np.diag(u)@e@(d*p1) for e in E0])/F;B=np.array([d@e for e in E1]);f=A@B.T                                   # f[a,b]
    C=np.array([np.diag(d)@e@(u*p0) for e in E1])/F;D=np.array([u@e for e in E0]);b=(C@D.T).T
    D_=((f*np.log(f/b))*w[:,None]*w[None,:]).sum();return J,heat/(2*F),D_,(f*w[:,None]*w[None,:]).sum()
r=None
for s in(1,10,100,1000):
    J,h,D_,n=arrow(s);print("flips x%-5d heat per jump %.3f  arrow per pair %.2e  pairs for 3 errors (18/arrow) %.1e  (sum of law %.4f)%s"%(s,h,D_,18/D_,n,"" if r is None else "  arrow fell by %.0f"%(r/D_)));r=D_
