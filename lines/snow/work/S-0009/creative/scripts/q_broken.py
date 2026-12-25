# Is the failure of Q real, or the grid? Pattern fixed on b x b blocks, mesh refined below it; then the full v, not the series.
import sys,numpy as np
sys.path.insert(0,"../../../S-0006/creative/scripts")
from sheet import Sheet
from q_second_order import forms,corner
print("1. second order, patterns on b x b blocks, finer mesh n below: smallest H/Var (Q: >= -0.5)")
keep={}
for name,ts in(("corners",(0,1,2,3)),("middles",(.5,1.5,2.5,3.5)),("two close",(.5,.75,2,3))):
    for b,ns in((4,(8,16,32)),(8,(8,16,32)),(16,(16,32))):
        out=[]
        for n in ns:
            k=n//b;w,H,S,v,X=forms(n,lambda I,q:corner(I,ts[q]));idx=(np.arange(n)//k)[:,None]*b+(np.arange(n)//k)[None];Z=np.zeros((n*n,b*b));Z[np.arange(n*n),idx.ravel()]=1
            wb=w@Z;Hb=Z.T@H@Z;ok=wb>0;q=1/np.sqrt(wb[ok]);u=1/q;u/=np.linalg.norm(u);P=np.eye(ok.sum())-np.outer(u,u);e,V=np.linalg.eigh(P@(q[:,None]*Hb[np.ix_(ok,ok)]*q[None])@P)
            h=np.zeros(b*b);h[ok]=q*V[:,0];out.append("n=%d: %+.4f"%(n,e[0]))
        keep[name,b]=(ts,h/abs(h).max());print("  %-10s b=%2d "%(name,b),"  ".join(out))
print("2. full value on finer meshes: ln[ v * mean(1/sigma) ], negative = Q broken. Weights from the even sheet on the same mesh.")
for(name,b),(ts,h)in keep.items():
    if b==16:continue
    for a in(.1,.3,1,2,3):
        r=[]
        for n in(32,64,128):
            S=Sheet(n);C=[int(S.node(t))for t in ts];v0,g=S.solve(np.ones((n,n)),C,True);w=(g/g.sum()).ravel();hh=np.kron(a*h.reshape(b,b),np.ones((n//b,n//b)))
            r.append(np.log(S.solve(np.exp(hh),C)/v0*(w@np.exp(-hh).ravel())))
        print("  %-10s b=%d ln sigma up to %.1f:"%(name,b,a)," ".join("%+.3e"%x for x in r))
np.set_printoptions(precision=2,suppress=True,linewidth=150);print("pattern 'middles', b=8 (rows = y):");print(keep["middles",8][1].reshape(8,8))
np.savez("/tmp/claude-1000/s/056069657856/scratchpad/keep.npz",**{n.replace(" ","_")+str(b):h for(n,b),(t,h)in keep.items()})
