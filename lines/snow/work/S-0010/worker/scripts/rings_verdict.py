# The verdict rule of plan_draft.md on invented samples. For S and for E: slope with a 95 percent range (300 redraws of the rings).
# ACCOUNT: both ranges below -0.5.  NO ACCOUNT: the range of S or of E lies above -0.5.  else UNDECIDED.  "flat": both slopes also within +-0.25
import time
from rings import *
from multiprocessing import Pool
W=[("habit",1,{}),("account",1,{}),("falls from start",.5,{}),("falls from end",.5,{}),("falls from start",.8,{}),("falls from end",.8,{}),("falls inside arm",.5,{}),("moved inside",.7,{}),("moved at end",.7,{}),("wrong marks",1,{}),("meet in long arm",1,{}),("genes",1,{}),
("falls from both",.25,{}),("falls from both",.5,{}),("habit",1,dict(lean=(.025,.35),local=.08,flips=.2,arm=.25)),("account",1,dict(lean=(.025,.35),local=.08,flips=.2,arm=.25))]
def one(a):
    i,(w,x,P)=a;o="%-17s %.2f %-6s"%(w,x,"noisy" if P else "")
    for spread in((.2,.8),(.1,.4)):
        R=many(w,400,2000+i+100*(spread[0]<.2),P={**BASE,**P},x=x,spread=spread);k=(R["mean lean"]>=.01);R={q:v[k] for q,v in R.items()};n=len(R["w"]);r=np.random.default_rng(5)
        o+=" | S %5.2f E %5.2f"%(slope(R["w"],R["S"]),slope(R["w"],R["E"]))
        for N in(40,100,200):
            c=[0,0,0]
            for _ in range(40):
                j=r.choice(n,min(N,n),replace=False) if N<n else r.integers(0,n,N);hi=[];lo=[]
                for q in("S","E"):b=np.quantile([slope(R["w"][z],R[q][z]) for z in r.choice(j,(150,len(j)))],[.025,.975]);lo.append(b[0]);hi.append(b[1])
                c[0 if max(hi)<-.5 else 1 if max(lo)>-.5 else 2]+=1
            o+="  %3d:%3d/%3d/%3d"%(N,*[round(v*100/40) for v in c])
    return o
if __name__=="__main__":
    t=time.time();print("percent ACCOUNT / NO ACCOUNT / UNDECIDED for 40, 100, 200 rings; first block arms ln 0.2 to 0.8, second block 0.1 to 0.4")
    with Pool(2) as P:
        for l in P.imap(one,list(enumerate(W))):print(l,flush=True)
    print("%.0f s"%(time.time()-t))
