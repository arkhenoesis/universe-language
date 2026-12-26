"""Printed table (Jiang and Wang, arXiv:0706.3180, Table 1): how many new regions would stand within 25 degrees
of some old one by chance alone?"""
import numpy as np
rng=np.random.default_rng(1)
T={"21/22":([73,130,240,270],[134,171,180,218,221,228,269,279,280]),"22/23":([69,116,121,154,188,347,354,4],[67,71,100,141,144,175,351,12])}
d=lambda a,b:abs((np.asarray(a)-b+180)%360-180)
for k,(o,n) in T.items():
    hit=sum(min(d(o,x))<=25 for x in n); g=np.arange(0,360,.5); cov=np.mean([min(d(o,x))<=25 for x in g])
    r=rng.integers(0,360,(20000,len(n))); near=(np.min([d(r,x) for x in o],0)<=25).sum(1)
    print(k,"old",len(o),"new",len(n),"within 25 deg:",hit,"| share of the circle covered %.2f, by chance %.1f, chance of as many or more %.2f"%(cov,cov*len(n),(near>=hit).mean()))
