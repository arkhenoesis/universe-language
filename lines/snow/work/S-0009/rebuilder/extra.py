"""(a) even sheet with a hole: outside the statement, a control. (b) one good cell with only 5 or 6 contacts, where lam2 can be resolved."""
from attack import *
rng=np.random.default_rng(4)
for b in (.1,.3,.45):
    P,T=rect(20,20,keep=lambda x,y: not(abs(x-.5)<b and abs(y-.5)<b)); c=[node(P,*q) for q in ((0,0),(.5,0),(1,0),(1,.6),(.8,1),(.2,1),(0,.5))]
    s=Many(P,T,c,extra=[node(P,.5+i*b,.5+j*b) for i in (-1,1) for j in (-1,1)]); x=np.arange(6.); ln=np.log(abs(x[:,None]-x)+np.eye(6))/np.pi
    g=[s.even(l) for l in (0,1)]; g=[g[0],g[1],g[1]+(g[1]-g[0])/15]; e=[s.eig(x,h-h[0,1]+ln)[0] for h in g]
    print('hole of side %.1f, sigma=1: lam2 %.6e, %.6e on two levels, extrapolated %.6e'%(2*b,*e),flush=True)
v=collections.Counter()
for q in range(48):
    k=['disc','triangle','L','strip','square'][q%5]; P,T=shape(k); rim=rim_nodes(P,T); n=5+q%2; c=contacts(rng,rim,n,['neighbours','even','anywhere'][q%3])
    s=Many(P,T,c,extra=[node(P,.5,.5)] if k=='L' else []); f=pattern(s,'one cell',rng); C=[1.01,2,100,1e5][q%4]; r=test(s,C**f); v[n,r['verdict']]+=1
    if r['verdict']!='holds': print(r['verdict'],k,n,C,'lam2 %.1e err %.1e'%(r['lam'],r['err']),flush=True)
print('one good cell:',dict(v))
