# Two rules for leaving out rings: too weak a lean (mean lean of the ring below a border), and marks that disagree with the turning point of the lean by more than 10 percent of the ring.
import time
from rings import *
from multiprocessing import Pool
J=[("account",1,dict(lean=(.012,.5))),("account",1,dict(lean=(.02,.5))),("account",1,dict(lean=(.03,.5),local=.08)),("account",1,{}),("habit",1,dict(lean=(.02,.5))),("habit",1,{}),("wrong marks",1,{}),("meet in long arm",1,{}),("moved at end",.7,{})]
def one(a):
    i,(w,x,P)=a;R=many(w,500,3000+i,P={**BASE,**P},x=x);o="%-17s lean %.3f local %.2f"%(w,{**BASE,**P}["lean"][0],{**BASE,**P}["local"])
    for nm,k in(("all",R["w"]>-9),("lean>=.01",R["mean lean"]>=.01),("lean>=.02",R["mean lean"]>=.02),("lean>=.02, marks agree",(R["mean lean"]>=.02)&(R["turn off"]<=.1))):
        o+=" | %s: n %3d S %5.2f E %5.2f"%(nm,k.sum(),slope(R["w"][k],R["S"][k]),slope(R["w"][k],R["E"][k])) if k.sum()>30 else " | %s: n %d"%(nm,k.sum())
    return o
if __name__=="__main__":
    t=time.time()
    with Pool(2) as P:
        for l in P.imap(one,list(enumerate(J))):print(l,flush=True)
    print("%.0f s, 500 rings each"%(time.time()-t))
