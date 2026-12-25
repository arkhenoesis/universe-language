# How much of a true -1 is left in S and E, and how far from 0 is a habit, when the noise is worse than guessed?
import sys,time
from rings import *
from multiprocessing import Pool
def one(a):
    nm,P,kw,i=a;o=[]
    for w in("account","habit"):
        R=many(w,200,1000+i,P={**BASE,**P},**kw);o+=["%5.2f"%slope(R["w"],R[k]) for k in("size median","S","E")]
    return "%-46s account: median %s  S %s  E %s | habit: median %s  S %s  E %s"%(nm,*o)
J=[("as guessed (lean 0.05, pieces of 20)",{},{}),("lean 0.03",dict(lean=(.03,.35)),{}),("lean 0.02",dict(lean=(.02,.35)),{}),("lean 0.01",dict(lean=(.01,.35)),{}),
("lean 0.02, pieces of 10",dict(lean=(.02,.35)),dict(piece=10)),("lean 0.02, pieces of 40",dict(lean=(.02,.35)),dict(piece=40)),
("local ups and downs doubled",dict(local=.08),{}),("the same, lean 0.03",dict(local=.08,lean=(.03,.35)),{}),
("a fifth of each arm turned",dict(flips=.2),{}),("a fifth turned, pieces of 40",dict(flips=.2),dict(piece=40)),("arms scatter 0.25 instead of 0.10",dict(arm=.25),{})]
if __name__=="__main__":
    t=time.time()
    with Pool(2) as P:
        for l in P.imap(one,[(*j,i) for i,j in enumerate(J)]):print(l,flush=True)
    print("%.0f s; 200 rings each, so +-0.05 to 0.1 by chance"%(time.time()-t))
