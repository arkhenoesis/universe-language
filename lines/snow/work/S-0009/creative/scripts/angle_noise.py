# Invented data. Square of side 1, conductance 1, one fault. n contacts evenly spread. Each neighbour reading has an independent relative error e
# plus a floor of 2e-4 (one thousandth of a typical reading). Claim: "some spot <= t", t = min over sets of (q* + 4 standard errors).
# Q: sets = quartets only (S-0006). K: quartets, fives and all contacts together. Median of t over draws; "false" = share of draws with t below the truth.
import sys;from anglelab import *
g=240;S=Sheet(g);Y,X=(np.mgrid[:g,:g]+.5)/g;one=np.ones((g,g))
disc=lambda x,y,r,k:np.where((X-x)**2+(Y-y)**2<r*r,k,1.)
strip=lambda x,w,k:np.where(abs(X-x)<w/2,k,1.)
sheets=[("even sheet",one,1.),("poor disc r=.2 middle, 0.5",disc(.5,.5,.2,.5),.5),("poor disc r=.2 middle, 0.01",disc(.5,.5,.2,.01),.01),("poor disc r=.35 middle, 0.01",disc(.5,.5,.35,.01),.01),("poor disc r=.1 near rim, 0.01",disc(.5,.15,.1,.01),.01),
 ("poor strip .1 across, 0.3",strip(.4,.1,.3),.3),("thin poor strip .0125 across, 0.03",strip(.4,.0125,.03),.03),("crack inside, length .4",np.where((abs(Y-.4)<.5/g+1e-9)&(abs(X-.5)<.2),1e-6,1.),0.),("crack inside, length .8",np.where((abs(Y-.4)<.5/g+1e-9)&(abs(X-.5)<.4),1e-6,1.),0.)]
rng=np.random.default_rng(20261226)
for n in map(int,sys.argv[1:]):
    N={5:300,8:100,12:30}[n];rd,D=plan(n);ts=[(.1+4*i/n)%4 for i in range(n)];C=[int(S.node(t))for t in ts];cor=even_square(ts,rd)/readings(table(S,one,C),rd)
    q4=list(itertools.combinations(range(n),4));q5=list(itertools.combinations(range(n),5));full=[range(n)]
    print("n=%d contacts, %d readings, %d quartets, %d fives; draws %d"%(n,len(rd),len(q4),len(q5),N),flush=True)
    for name,c,true in sheets:
        x=readings(table(S,c,C),rd)*cor;a=qstar(x,D,q4)[0].min();b=qstar(x,D,q5)[0].min();f=qstar(x,D,full)[0][0];o=[]
        for e in(1e-3,1e-2,3e-2):
            T=[]
            for _ in range(N):
                sd=np.hypot(e*x,2e-4);z=x+sd*rng.normal(size=len(x));z=np.maximum(z,1e-6);T.append([(lambda q,gr:(q+4*np.sqrt((gr*gr)@(sd*sd))).min())(*qstar(z,D,s))for s in((q4,)if False else(q4,q5,full))])
            T=np.array(T);Q=T[:,0];KK=T.min(1);o.append("%s/%s"%tuple("%.3f"%np.median(v)if np.median(v)<1 else" -- "for v in(Q,KK))+(" false %d/%d"%((Q<true).sum(),(KK<true).sum())if true==1 else""))
        print("  %-36s exact: quartets %.3f fives %.3f all %.3f | 0.1%%, 1%%, 3%%: "%(name,a,b,f)," ; ".join(o),flush=True)
