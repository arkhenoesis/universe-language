"""Even chance, counts, error; own program. Real longitudes only across minima."""
from own import *
G=groups(); rng=np.random.default_rng(11); print("groups",len(G))
x=wr(lon(G[:,0],G[:,2])-G[:,4]); 
off=np.degrees(np.angle(np.exp(1j*np.radians(x)).mean())); e=np.abs(wr(x-off)); print("own frame against the printed Carrington longitude: 95 %% within %.1f deg, more than 5 deg off: %d groups"%(np.quantile(e,.95),(e>5).sum()))
yy=np.array([D.date.fromordinal(int(t)).year for t in G[:,0]]); b=e>5
print("   by era 1874-1976, 1977-1981, 1982-2016:",[int((b&(yy>=a)&(yy<=z)).sum()) for a,z in((1874,1976),(1977,1981),(1982,2016))],"of",[int(((yy>=a)&(yy<=z)).sum()) for a,z in((1874,1976),(1977,1981),(1982,2016))])
F=families(G)
print("true pairs (counts only), 14 days same half:",[int(pair_n) for pair_n in [ (lambda o,n:((np.abs(n[:,0][None]-o[:,0][:,None])<=14)&(o[:,1][:,None]*n[:,1][None]>0)&(np.abs(np.abs(o[:,1])[:,None]-np.abs(n[:,1])[None])>=10)).sum())(*f) for f in F]])
for nm,k in [("14 d, 20 deg, same half",{}),("27 d, 20 deg, same half",dict(lag=27)),("60 d, 20, same half",dict(lag=60)),("136 d, 25 deg, both halves",dict(lag=136.4,H=25,hem=0)),("273 d, 25 deg, both halves",dict(lag=272.8,H=25,hem=0))]:
  for use,t in ((range(10),"ten"),(range(13),"thirteen")):
    W=[false_world(F,rng,use,**k) for _ in range(300)]
    print("%-28s %-8s pairs %6.0f |"%(nm,t,np.mean([sum(p[1].sum() for p in w) for w in W])),"  ".join("%s %.3f+-%.4f"%(v,np.mean([stat(w,v) for w in W]),np.std([stat(w,v) for w in W])) for v in("pairs","group","minimum","capped")))
