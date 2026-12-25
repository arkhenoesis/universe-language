"""Critic 2: the plainest reading. An account of the letters says: the sum of G - C over one whole strand is zero, however unequal the arms. No middle halves, no pieces, no genes.
q = (sum of arm 1 - sum of arm 2)/(sum of arm 1 + sum of arm 2). The upper part does not see the marks at all. Against w: account 0, habit +1.
Rule tried here: NO ACCOUNT if the 95 percent range of the slope lies above +0.3; else NOTHING SAID. It never says 'account'. Same worlds as worlds.py, and the main worker's own."""
import time
import worlds as V, rings as W
from worlds import *
from gates import share,mid,noisy
base=V.readings
def withq(top,gt,s,e,**k):
    o=base(top,gt,s,e,**k);y,_=W.arms_of(top,gt,s,e);a,b=y[0].sum(),y[1].sum();o["q"]=(a-b)/(a+b);return o
V.readings=withq
def line(R):
    k=R["mean lean"]>=.02;w,q=R["w"][k],R["q"][k];n=len(w);r=np.random.default_rng(4);o="n %3d slope %5.2f"%(n,slope(w,q))
    for N in(60,100):
        c=0
        for _ in range(40):
            j=r.choice(n,min(n,N),replace=False);c+=np.quantile([slope(w[z],q[z]) for z in r.choice(j,(150,len(j)))],.025)>.3
        o+=" | %d: NO ACCOUNT %3d %%"%(N,round(c*2.5))
    return o
def one(a):
    kind,nm,o,P=a;r=np.random.default_rng(sum(map(ord,nm)));R=[]
    for _ in range(260):
        m=r.choice([-1,1])*share(r)
        R.append(V.ring(r,m,{**BASE,**P},**o) if kind=="own" else withq(*W.ring(r,m,o["world"],{**BASE,**P},o["x"])))
    return "%-52s %s"%(nm,line({k:np.array([q[k] for q in R]) for k in R[0]}))
A=[("own",*j) for j in J]+[("own","A middling noise",dict(acct=1),mid),("own","H middling noise",{},mid),("own","A noisy",dict(acct=1),noisy),("own","H noisy",{},noisy)]
A+=[("his","A (main worker) account",dict(world="account",x=1),{})]+[("his","H (main worker) "+w,dict(world=w,x=x),{}) for w,x in(("falls from start",.5),("falls from end",.5),("falls from both",.5),("moved inside",.7),("wrong marks",1),("meet in long arm",1),("genes",1))]
if __name__=="__main__":
    t=time.time()
    with Pool(2) as p:
        for l in p.imap(one,A):print(l,flush=True)
    print("%.0f s; long arm 55 to 70 percent, shares as in gates.py"%(time.time()-t))
