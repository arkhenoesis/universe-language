"""Critic 2: the two gates of plan_draft.md on invented rings.
1. Arms as they would be if the share of an arm is normal with spread 0.061 (then 10 percent of rings have an arm below 40 percent, as in Morton and Morton: 31 of 326), long arm 0.55 to 0.70.
2. Gate 2 played through: equal calm rings, one arm cut shorter at its far end, an account planted by a constant extra lean per letter in each arm; the same rings unplanted."""
import time
from worlds import *
import rings as W
def share(r,sd=.061,a=.05,b=.2):
    while True:
        x=abs(r.normal())*sd
        if a<x<b:return np.log((.5+x)/(.5-x))
def rep(R,Ns,border=-.5,rep=40,seed=3,cut=.02):
    k=R["mean lean"]>=cut;R={q:v[k] for q,v in R.items()};n=len(R["w"]);r=np.random.default_rng(seed);o="kept %3.0f%% S %5.2f E %5.2f"%(100*k.mean(),slope(R["w"],R["S"]),slope(R["w"],R["E"]))
    for N in Ns:
        c=[0,0,0]
        for _ in range(rep):
            j=r.choice(n,min(N,n),replace=False);h=[];l=[]
            for q in("S","E"):b=np.quantile([slope(R["w"][z],R[q][z]) for z in r.choice(j,(150,len(j)))],[.025,.975]);l.append(b[0]);h.append(b[1])
            c[0 if max(h)<border else 1 if max(l)>border else 2]+=1
        o+=" | %d: %3d/%3d/%3d"%(N,*[round(v*100/rep) for v in c])
    return o
mid=dict(lean=(.035,.45),local=.06,flips=.14,arm=.18);noisy=dict(lean=(.025,.35),local=.08,flips=.2,arm=.25)
def one(a):
    kind,nm,o,P=a;r=np.random.default_rng(abs(hash(nm))%1 +len(nm)*17+sum(map(ord,nm)));R=[]
    if kind=="arms":
        for _ in range(330):R.append(ring(r,r.choice([-1,1])*share(r),{**BASE,**P},**o))
    else:
        for _ in range(260):
            n0,m=0,r.uniform(-.06,.06);top,gt,s,e=W.ring(r,m,"habit",{**BASE,**P});y,g=W.arms_of(top,gt,s,e);i=r.integers(2);want=share(r);k=int(len(y[1-i])*np.exp(-want));y[i]=y[i][:k];g[i]=g[i][:k]
            if o["plant"]:
                t=[v.sum() for v in y];T=np.mean(np.abs(t));y=[v+(T-q)/len(v) for v,q in zip(y,t)]
            top=np.r_[y[0],-y[1][::-1]];gt=np.r_[g[0],-g[1][::-1]];R.append(readings(top,gt,0,len(y[0])))
    R={k:np.array([q[k] for q in R]) for k in R[0]};x=R["w"]
    return "%-52s spread of w %.3f  %s"%(nm,np.sqrt((x**2).mean()),rep(R,(40,60,100)))+("  || border -0.3: "+rep(R,(60,100),-.3).split("|",1)[1] if "noisy" in nm or "middling" in nm else "")
J=[("arms",n+" "+q,o,P) for q,P in(("calm",{}),("middling noise",mid),("noisy",noisy)) for n,o in(("account",dict(acct=1)),("habit",{}))]+[("arms","H inserts 15, calm",dict(insert=1),{}),("arms","H inserts 15 half, middling noise",dict(insert=.5),mid)]
J+=[("gate","Gate 2, planted, "+q,dict(plant=1),P) for q,P in(("calm",{}),("middling noise",mid),("noisy",noisy))]+[("gate","Gate 2, unplanted, calm",dict(plant=0),{}),("gate","Gate 2, planted, genes' lean x4, calm",dict(plant=1),dict(genelean=.08))]
if __name__=="__main__":
    r=np.random.default_rng(1);x=abs(r.normal(size=10**6))*.061;print("share of rings with an arm below 40%%: %.3f, long arm 55 to 70%%: %.3f, 60 to 70%%: %.3f; half of the main group lies below %.3f"%((x>.1).mean(),((x>.05)&(x<.2)).mean(),((x>.1)&(x<.2)).mean(),.5+np.median(x[(x>.05)&(x<.2)])))
    t=time.time();print("percent ACCOUNT / NO ACCOUNT / UNDECIDED")
    with Pool(2) as p:
        for l in p.imap(one,J):print(l,flush=True)
    print("%.0f s"%(time.time()-t))
