"""Critic 2: worlds the readings S and E of plan_draft.md have not seen. Invented rings only, no real data. Own ring maker; the readings, slope and noise helpers are the
main worker's (rings.py), unchanged. Lean is written in the direction of copying. All sizes are guesses.
insert: share of the inequality made by foreign pieces put into the long arm, without the lean of their new place (heal = share of it they have taken on).
fs, fe: fall from the start, from the end (on half a ring). gtie: own lean of genes grows like (half/length)^gtie; gsd: ln-scatter of it between arms. rich: short arm richer in genes.
acct: whole arms (genes and all) made to cancel by scaling the lean that is not of genes, as in rings.py. turn: one large piece of this share of the ring turned inside the arm named by turnin."""
import sys,time;sys.path.insert(0,'../worker/scripts')
import numpy as np
from rings import BASE,smooth,flips,readings,slope
from multiprocessing import Pool
def ring(r,m,P,insert=0,size=15,spread=.8,heal=0,fs=0,fe=0,gl=1,gtie=0,gsd=0,rich=0,acct=False,turn=0,turnin='long',halfmeet=0):
    n=int(np.clip(P["size"][0]*np.exp(P["size"][1]*r.normal()),1200,9000));L1=int(round(n/(1+np.exp(-m))));L=[L1,n-L1];half=n/2;A=P["lean"][0]*np.exp(P["lean"][1]*r.normal());arms=[]
    add=int(round(insert*abs(L[0]-L[1])));lg=int(L[1]>L[0])
    for i in(0,1):
        k=L[i];d=np.arange(k)+.5;own=np.ones(k)
        if i==lg and add:                                   # pieces of ln-normal size at random places
            left=add;cuts=[]
            while left>0:c=min(left,int(np.clip(size*np.exp(spread*r.normal()),2,2000)));cuts.append(c);left-=c
            at=np.sort(r.integers(0,k-add+1,len(cuts)));own=[];p=0
            for a,c in zip(at,cuts):own+=[1]*(a-p)+[0]*c;p=a
            own=np.array(own+[1]*(k-add-p),float)
        a=np.maximum(1-fs*d/half-fe*(k-d)/half,0)*np.where(own>0,1,heal)
        if halfmeet:a=np.where(d>half,a*(1-2*halfmeet),a)
        lead=np.clip(P["lead"]+rich*.5*(half-k)/half,.05,.95);g=np.where(r.random(k)<np.where(own>0,lead,.5+(lead-.5)*heal),1,-1);s=flips(r,k,P["flips"])
        if turn and i==(lg if turnin=='long' else 1-lg):c=int(min(turn*n,.8*k));j=r.integers(0,k-c+1);s[j:j+c]*=-1
        G=P["genelean"]*gl*(half/k)**gtie*np.exp(gsd*r.normal());arms.append([a*A*np.exp(P["arm"]*r.normal()),G*(g-(2*P["lead"]-1)),smooth(r,k,P["local"],P["patch"]),g,s])
    if acct:                                                  # total of arm i -> T, by scaling the non-gene lean
        T=np.sqrt(np.prod([abs(((a+q)*s).sum()) for a,q,h,g,s in arms]))
        for v in arms:
            a,q,h,g,s=v;v[0]=a*np.clip((T-(q*s).sum())/(a*s).sum(),-4,4)
    y=[(a+q+h)*s for a,q,h,g,s in arms];gg=[g*s for a,q,h,g,s in arms]
    top=np.r_[y[0],-y[1][::-1]];gt=np.r_[gg[0],-gg[1][::-1]];gc=r.binomial(1000,.5,n);top=top+r.normal(size=n)/np.sqrt(gc);es,ee=r.normal(size=2)*P["mark"]*n
    R=lambda s,e:readings(top,gt,s,e)
    o=R(int(round(es)),int(np.clip(round(L[0]+ee),.1*n,.9*n)));return o
def many(n,seed,o,P,lo=.2,hi=.8):
    r=np.random.default_rng(seed);R=[ring(r,r.choice([-1,1])*r.uniform(lo,hi),{**BASE,**P},**o) for _ in range(n)];return {k:np.array([q[k] for q in R]) for k in R[0]}
def verdicts(R,Ns=(60,100),rep=30,seed=5):
    k=R["mean lean"]>=.02;R={q:v[k] for q,v in R.items()};n=len(R["w"]);r=np.random.default_rng(seed);o="n %3d S %5.2f E %5.2f middle %5.2f"%(n,slope(R["w"],R["S"]),slope(R["w"],R["E"]),slope(R["w"],R["middle"]))
    for N in Ns:
        c=[0,0,0]
        for _ in range(rep):
            j=r.choice(n,min(N,n),replace=False);h=[];l=[]
            for q in("S","E"):b=np.quantile([slope(R["w"][z],R[q][z]) for z in r.choice(j,(150,len(j)))],[.025,.975]);l.append(b[0]);h.append(b[1])
            c[0 if max(h)<-.5 else 1 if max(l)>-.5 else 2]+=1
        o+=" | %d: %3d/%3d/%3d"%(N,*[round(v*100/rep) for v in c])
    return o
J=[("control: habit",{},{}),("control: account",dict(acct=1),{}),
("H inserts, small (median 6)",dict(insert=1,size=6),{}),("H inserts, median 15",dict(insert=1),{}),("H inserts, median 60",dict(insert=1,size=60),{}),("H inserts 15, half healed",dict(insert=1,heal=.5),{}),("H inserts 15, half of the inequality",dict(insert=.5),{}),
("H inserts 15 half + falls from start .3 + end .3",dict(insert=.5,fs=.3,fe=.3),{}),("H one large insert",dict(insert=1,size=900,spread=.1),{}),("H large turned piece, long arm",dict(turn=.12),{}),("H large turned piece, short arm",dict(turn=.12,turnin='short'),{}),
("H genes' lean differs, scatter .7, x3",dict(gl=3,gsd=.7),{}),("H genes' lean ~ 1/length, x3",dict(gl=3,gtie=1),{}),("H copying meets opposite start half the time",dict(halfmeet=.5),{}),
("A short arm richer in genes, x4",dict(acct=1,gl=4,rich=1),{}),("A genes' lean differs, scatter .7, x3",dict(acct=1,gl=3,gsd=.7),{}),("A falls from start .8",dict(acct=1,fs=.8),{}),("A falls from end .8",dict(acct=1,fe=.8),{}),("A inserts 60",dict(acct=1,insert=1,size=60),{}),("A large turned piece, short arm",dict(acct=1,turn=.12,turnin='short'),{})]
def one(a):
    i,(nm,o,P)=a;return "%-46s %s"%(nm,verdicts(many(260,7000+i,o,P)))
if __name__=="__main__":
    t=time.time();print("H = no account in the world, A = an account. percent ACCOUNT / NO ACCOUNT / UNDECIDED by the rule of the plan, samples of 60 and 100 rings, mean lean >= 0.02, arms ln 0.2 to 0.8")
    with Pool(2) as p:
        for l in p.imap(one,list(enumerate(J))):print(l,flush=True)
    print("%.0f s, 260 rings each"%(time.time()-t))
