"""a) walk along the pair line from the touching models, s = 1 ... 2, with noise; b) the same family as free starts at slopes near the line;
c) more starts for the full test at fixed P = 0.65, 0.75, 0.85 (a single model touching the line there?)"""
from run2 import *
AL=2*6**.5-3; BE=6-2*6**.5; ov=lambda f,s:f-AL*s-BE
def walk(t):
    v0,d,up,sd=t; rng=np.random.default_rng(sd); out=[]; v=v0
    for s in (np.arange(1.55,2.001,.05) if up else np.arange(1.45,.999,-.05)):
        q=Prob(*d,kap=KS,on=[0,3],P0=s/6,mu=3000.); m=None
        for tr in range(5):
            L=q.unpack(q.norm(v.copy(),False)); L=[x+(0,.01,.05,.1,.2)[tr]*rng.normal(size=x.shape)/x.shape[-1]**.5 for x in L]
            f,p,w=q.solve(q.pack(L),stages=(80,80),last=400); j=ov(f,6*p)-3000*(p-s/6)**2
            if m is None or j>m[0]: m=(j,6*p,ov(f,6*p),w)
        v=m[3]; out.append(m[1:3])
    return d,up,out
class From:
    def __init__(s,v): s.v=v
    def __call__(s,p,rng,sd):
        L=p.unpack(p.norm(s.v.copy(),False)); e=rng.choice([.01,.05,.2,.5]); return p.pack([x+e*rng.normal(size=x.shape)/x.shape[-1]**.5 for x in L])
if __name__=="__main__":
    t0=time.time(); d=pickle.load(open('pairedge.pkl','rb')); S=[((2,4),d['pair s~1.5 2x4 balanced'][2][3]),((4,4),d['pair s~1.5 4x4 qubitflag'][2][3])]
    with Pool(4) as pool:
        for dim,up,o in pool.imap(walk,[(v,D,u,sd) for D,v in S for u in (True,False) for sd in (1,2)]): print('walk',dim,' '.join(f"{s:.2f}:{x:+.1e}" for s,x in o),flush=True)
    J=[]
    for D,v in S:
        for dk in (-.6,-.2,-.05,0,.05,.2,.6): J+=batch(f'pair touching model {D[0]}x{D[1]} slope {KS+dk:.3f}',dict(dp=D[0],dq=D[1],kap=KS+dk,on=[0,3]),40,150000,From(v))
    go(J,lambda n,k:max(3-k['kap']/6,2*6**.5-k['kap']/3),'last1.pkl')
    J=[]
    for P0 in (.75,.65,.85):
        for sn,st in (('balanced',balanced),('qubitflag',qubitflag)):
            for D in ((2,4),(4,4)): J+=batch(f'edge P~{P0} {D[0]}x{D[1]} {sn}',dict(dp=D[0],dq=D[1],kap=KS,P0=P0,mu=1000.),240,160000,st)
    go(J,lambda n,k:C0,'last2.pkl'); print('wall',round(time.time()-t0),'s')
