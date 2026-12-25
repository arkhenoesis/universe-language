# (a) How honest is "q* + 4 errors < 1" on an EVEN sheet? share of draws that claim a poor spot, by kind of set. (b) even sheet with faulty contacts, no noise.
from anglelab import *
rng=np.random.default_rng(99)
print("even sheet, exact readings + noise (relative e, floor 2e-4): draws with a false claim, and the smallest t")
for n,N in((5,1000),(8,300),(12,100)):
    rd,D=plan(n);x=even_square([(.1+4*i/n)%4 for i in range(n)],rd);sets={"quartets":list(itertools.combinations(range(n),4)),"all at once":[range(n)]}
    if n<12:sets["fives"]=list(itertools.combinations(range(n),5))
    for e in(.01,.03):
        o=[]
        T={k:[]for k in sets}
        for _ in range(N):
            sd=np.hypot(e*x,2e-4);z=np.maximum(x+sd*rng.normal(size=len(x)),1e-6)
            for k,s in sets.items():q,g=qstar(z,D,s);T[k].append((q+4*np.sqrt((g*g)@(sd*sd))).min())
        print("  n=%2d e=%.0f%%: "%(n,100*e),"; ".join("%s %d/%d (least %.3f)"%(k,(np.array(v)<1).sum(),N,min(v))for k,v in T.items()),flush=True)
g=240;S=Sheet(g);one=np.ones((g,g));n=5
for n in(5,8):
    rd,D=plan(n);ts=[(.1+4*i/n)%4 for i in range(n)];C=[int(S.node(t))for t in ts];ex=even_square(ts,rd);cor=ex/readings(table(S,one,C),rd);q4=list(itertools.combinations(range(n),4))
    def show(name,c,CC):
        x=readings(table(S,c,CC),rd)*cor;print("  n=%d %-58s least v %.4f, all contacts q* %.4f, readings below 0: %d"%(n,name,qstar(x,D,q4)[0].min(),qstar(x,D,[range(n)])[0][0],(x<0).sum()),flush=True)
    a=C[0];col=a%(g+1);show("all contacts good",one,C)
    for dy in(2,12,36):show("contact 1 inside, %.3f from the rim"%(dy/g),one,[a+dy*(g+1)]+C[1:])
    for w in(.05,.15):
        c=one.copy();h=int(w*g/2);c[0:3,max(0,col-h):col+h]=1e5;show("contact 1 wide: metal over %.2f of a side"%w,c,C)
        c=one.copy();c[3:6,max(0,col-h-3):col+h+3]=.02;c[0:3,max(0,col-h-3):col+h+3]=.02;c[0:3,max(0,col-h):col+h]=1e5;show("  the same, with a poor layer (0.02) around the metal",c,C)
    show("contacts 1 and 2 exchanged by mistake",one,[C[1],C[0]]+C[2:])
