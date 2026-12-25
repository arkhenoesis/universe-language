"""Is the assumed round-off floor large enough? Even sheet times one weak good cell; same case with other contacts as sink (other elimination order)."""
from attack import *
rng=np.random.default_rng(9)
for k,n in (('disc',6),('strip',9),('L',11)):
    P,T=shape(k); rim=rim_nodes(P,T); c=contacts(rng,rim,n,'even'); a=dict(extra=[node(P,.5,.5)] if k=='L' else []); f=None; o=[]
    for rot in (0,2,3):
        s=Many(P,T,c,rot=rot,**a)
        if f is None: f=pattern(s,'one cell',rng)
        r=s.lam(1.1**f); o.append(r['lam'])
    print(k,n,'lam2 with three sinks',['%.1e'%x for x in o],'spread %.0e, assumed floor %.0e'%(max(o)-min(o),r['floor']),flush=True)
