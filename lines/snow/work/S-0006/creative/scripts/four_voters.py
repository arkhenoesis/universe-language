# Four voters, yes/no. Turning every vote around changes nothing. Invented data only.
# n = how often they split two against two: 12|34, 13|24, 14|23.
import numpy as np, itertools
r=np.random.default_rng(20261225)
# 1. what do the six pairwise disagreement rates leave open?
pats=[(0,)+p for p in itertools.product((0,1),repeat=3)]
A=[[1]*8]+[[int(p[i]!=p[j]) for p in pats] for i,j in itertools.combinations(range(4),2)]
u,s,v=np.linalg.svd(np.array(A,float));z=v[-1]/v[-1][0]
print("equations 7, unknowns 8, rank",int((s>1e-9).sum())," open direction:",{"".join(map(str,p)):int(round(x)) for p,x in zip(pats,z)})
# 2. four worlds, voters 1<2<3<4 on a line, 1,2 against 3,4
def splits(V):
    B=V^V[:,:1];c=lambda a:int((B==np.array(a)).all(1).sum());return np.array([c((0,0,1,1)),c((0,1,0,1)),c((0,1,1,0))])
def line(M,b=2.0,ends=0.0,x=np.array([-1.5,-.7,.7,1.5])):
    c=r.normal(0,1,(M,1))
    V=(r.random((M,4))<1/(1+np.exp(-b*(x-c)))).astype(int)
    e=r.random(M)<ends;V[e]=(np.abs(x)>1)^(r.random((e.sum(),4))<.1);return V
def camps(M,q=.12,q2=.12):
    a=r.integers(0,2,M);b=np.where(r.random(M)<.45,a,1-a)
    V=np.stack([a,a,b,b],1);return V^(r.random((M,4))<[q,q2,q,q2])
def plane(M):
    X=np.array([[-1,-.5],[-1,.5],[1,-.5],[1,.5]]);t=r.normal(0,1,(M,1))*.6;w=r.random((M,1))<.7
    s=np.where(w,X[:,0],X[:,1]);return (r.random((M,4))<1/(1+np.exp(-3*(s-t)))).astype(int)
W={"two camps + lone changes of mind":camps,"one line, noise near the cut":line,"line, 10% ends against middle":lambda M:line(M,ends=.10),"second issue 13|24":plane}
print("2-2 splits of 200000 votes, then with 900 votes: chance that |n2-n3| > 2*sqrt(n2+n3), sign +/-")
for k,f in W.items():
    n=splits(f(200000));R=np.array([splits(f(900)) for _ in range(1500)]);d=R[:,1]-R[:,2];e=2*np.sqrt(np.maximum(R[:,1]+R[:,2],1))
    print("  %-34s"%k,n,"  +%.2f -%.2f"%((d>e).mean(),(d<-e).mean()),"mean n2,n3 at 900: %.1f %.1f"%(R[:,1].mean(),R[:,2].mean()))
