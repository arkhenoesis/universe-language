# Invented rings of DNA. No real data. Everything in steps of 1000 letters (one step = one gene).
# "Lean" is always written in the direction of copying: + in both arms when nothing is disturbed.
# All sizes of noise are guesses, not measured.
import numpy as np
BASE=dict(size=(3500,.35),lean=(.05,.35),arm=.10,local=.04,patch=8,flips=.08,mark=.01,genelean=.02,lead=.62)
#  ring length and spread(ln); lean and spread(ln); ln-scatter between two arms; local ups and downs and their length (steps);
#  mean share turned round in small pieces; error of both marks (share of the ring); own lean of genes; share of genes on the leading strand
def smooth(r,n,sd,c):
    a=np.exp(-1/c);e=r.normal(size=n)*np.sqrt(1-a*a);e[0]=r.normal();x=np.empty(n);v=0.
    for i in range(n):v=a*v+e[i];x[i]=v
    return sd*x
def flips(r,n,share):
    "small pieces turned round inside an arm, median 20 steps"
    s=np.ones(n);q=min(.35,r.gamma(2,share/2))
    while (s<0).mean()<q:k=int(np.clip(20*np.exp(.8*r.normal()),3,200));i=r.integers(n);s[i:i+k]*=-1
    return s
def ring(r,m,world="habit",P=BASE,x=1.):
    """m = ln(L1/L2). Returns steps lean[], letters GC[], gene direction on the top strand[], marks (start, end) as read. Order: start, arm 1, end, arm 2 back to the start.
    x = strength of the world's own effect."""
    n=int(np.clip(P["size"][0]*np.exp(P["size"][1]*r.normal()),1200,9000));L1=int(round(n/(1+np.exp(-m))));A=P["lean"][0]*np.exp(P["lean"][1]*r.normal());arms=[]
    moved=0
    if world in("moved inside","moved at end"):                                 # share x of the inequality made by pieces carried over without turning
        moved=int(round(abs(L1-n/2)*x));L1=L1-moved if m>0 else L1+moved
    L=[L1,n-L1];half=n/2;w=(L[0]-L[1])/n
    for i in(0,1):
        k=L[i];d=np.arange(k)+.5;a=np.ones(k)
        if world=="falls from start":a=1-x*d/half
        if world=="falls from end":a=1-x*(k-d)/half
        if world=="falls from both":a=1-x*d/half-x*(k-d)/half
        if world=="falls inside arm":a=1-x*d/k
        a=np.maximum(a,0)
        if world=="meet in long arm":a=np.where(d>half*(1+.03*r.normal()),1-2*x,1.)
        lead=P["lead"]
        if world=="genes":lead=np.clip(P["lead"]+x*.5*(half-k)/half,.05,.95)       # short arm: more genes on the leading strand
        g=np.where(r.random(k)<lead,1,-1);s=flips(r,k,P["flips"])
        arms.append([a*A*np.exp(P["arm"]*r.normal()),smooth(r,k,P["local"],P["patch"]),g,s])
    gl=P["genelean"]*(4 if world=="genes" else 1);tot=[]
    for a,h,g,s in arms:tot.append(((a+gl*(g-(2*P["lead"]-1)))*s).sum())
    if world=="account":                                              # the leans are set so that the whole arms cancel
        T=np.sqrt(abs(tot[0]*tot[1]))
        for i in(0,1):
            a,h,g,s=arms[i];c=T/tot[i];want=1/L[i]*np.sqrt(L[0]*L[1])*1.;arms[i][0]=a*c if 0<c<4 else a*want
    y=[(a+gl*(g-(2*P["lead"]-1))+h)*s for a,h,g,s in arms];G=[g*s for _,_,g,s in arms]
    top=np.r_[y[0],-y[1][::-1]];gt=np.r_[G[0],-G[1][::-1]];e=L[0]
    if moved:
        big=0 if m>0 else 1;left=moved
        while left>0:                                                 # pieces of 50 to 300 steps
            k=min(left,int(r.integers(50,300)));left-=k
            src=(e+(0 if world=="moved at end" else r.integers(0,max(1,n-e-k)))) if big==0 else (e-k if world=="moved at end" else r.integers(0,max(1,e-k)))
            piece,pg=top[src:src+k].copy(),gt[src:src+k].copy();T2=np.delete(top,slice(src,src+k));G2=np.delete(gt,slice(src,src+k))
            e2=e if big==0 else e-k
            if world=="moved at end":at=e2
            else:at=r.integers(1,e2) if big==0 else r.integers(e2+1,n-k)
            top=np.insert(T2,at,piece);gt=np.insert(G2,at,pg);e=e2+k if big==0 else e2
    gc=r.binomial(1000,.5,n);top=top+r.normal(size=n)/np.sqrt(gc)
    es,ee=r.normal(size=2)*P["mark"]*n
    if world=="wrong marks":                                          # one ring in x*0.3: the end mark is off by 5 to 20 percent of the ring; one in x*0.15: the start mark by 3 to 10
        if r.random()<.3*x:ee+=r.choice([-1,1])*r.uniform(.05,.2)*n
        if r.random()<.15*x:es+=r.choice([-1,1])*r.uniform(.03,.1)*n
    return top,gt,int(round(es)),int(np.clip(round(e+ee),.1*n,.9*n))
def arms_of(top,gt,s,e):
    t=np.roll(top,-s);g=np.roll(gt,-s);e=e-s;return [t[:e],-t[e:][::-1]],[g[:e],-g[e:][::-1]]
def mix(z1,z2):
    "size m of the lean in two sets of pieces when signs may be turned: z = +m or -m plus normal scatter (one scatter for both arms, turned share free in each); by EM"
    zz=(z1,z2);m=[max(np.median(abs(z)),1e-3) for z in zz];sd=np.sqrt(np.mean(np.r_[abs(z1)-m[0],abs(z2)-m[1]]**2))+1e-6;p=[min(max((z>0).mean(),.05),.95) for z in zz]
    for _ in range(60):
        S=0
        for i,z in enumerate(zz):
            q=1/(1+(1-p[i])/p[i]*np.exp(np.clip(-2*z*m[i]/sd**2,-50,50)));m[i]=max(((2*q-1)*z).mean(),1e-4);S+=(q*(z-m[i])**2+(1-q)*(z+m[i])**2).sum();p[i]=min(max(q.mean(),.02),.98)
        sd=np.sqrt(S/(len(z1)+len(z2)))+1e-6
    return m
def own_lean(ys,gs,piece):
    "own lean of genes, from differences between the two gene directions inside one piece only (a turned piece turns both, so this is not moved by turned pieces)"
    a=b=0
    for y,g in zip(ys,gs):
        k=len(y)//piece*piece;Y=y[:k].reshape(-1,piece);H=g[:k].reshape(-1,piece).astype(float);H=H-H.mean(1)[:,None];a+=(H*Y).sum();b+=(H*H).sum()
    return a/b if b else 0
def readings(top,gt,s,e,piece=20,lo=.25,hi=.75):
    y,g=arms_of(top,gt,s,e);L=[len(v) for v in y];k=min(L);o={}
    share=lambda a,b:(a-b)/(a+b) if a+b>0 else np.nan
    A=[v[int(lo*l):int(hi*l)] for v,l in zip(y,L)];o["middle"]=share(A[0].mean(),A[1].mean())
    i,j=int(lo*k),int(hi*k);B=[v[i:j] for v in y];H=[v[i:j] for v in g];o["from start"]=share(B[0].mean(),B[1].mean())
    E=[v[::-1][i:j] for v in y];o["from end"]=share(E[0].mean(),E[1].mean())
    Z=[b[:len(b)//piece*piece].reshape(-1,piece).mean(1) for b in B];o["size median"]=share(*[np.median(abs(z)) for z in Z]);o["size mixed"]=share(*mix(*Z))
    c=own_lean(y,g,piece);C=[v-c*h for v,h in zip(y,g)]                  # lean without the own lean of genes
    cut=lambda v:v[i:j][:(j-i)//piece*piece].reshape(-1,piece).mean(1)
    o["S"]=share(*mix(*[cut(v) for v in C]));o["E"]=share(*mix(*[cut(v[::-1]) for v in C]))
    c=np.cumsum(np.roll(top,-s));n=len(top);turn=np.argmax(c-c[-1]*np.arange(1,n+1)/n);o["turn off"]=abs(turn-(e-s))/n
    o["w"]=(L[0]-L[1])/n;o["mean lean"]=(y[0].sum()+y[1].sum())/n;return o
KEYS=("middle","from start","from end","size median","size mixed","S","E")
# S, E: size in small pieces, own lean of genes taken out, at the same distance from the start (S) or the end (E)
def slope(w,u):
    "line through 0 with least sum of sizes of misfits: weighted middle of u/w; not moved by a few wild rings"
    k=np.isfinite(u)&(abs(w)>1e-9);r=u[k]/w[k];o=np.argsort(r);c=np.cumsum(abs(w[k])[o]);return r[o][np.searchsorted(c,c[-1]/2)]
def many(world,n,seed,P=BASE,x=1.,spread=(.2,.8),**kw):
    r=np.random.default_rng(seed);R=[]
    for _ in range(n):R.append(readings(*ring(r,r.choice([-1,1])*r.uniform(*spread),world,P,x),**kw))
    return {k:np.array([q[k] for q in R]) for k in R[0]}
