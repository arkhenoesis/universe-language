"""Critic 2: the control of orchestrator/beyond_quartets.py again (same seed), and the tables 'broken, all quartets good' once more with 144 waves."""
import sys,time;sys.path.insert(0,'../orchestrator')
import numpy as np
from itertools import combinations
from grow import rim,P,second
rng=np.random.default_rng(80);t0=time.time();tot=0;same=0;byn={};per=[];ratio=[]
def ring():
    a=rng.uniform(.05,.3,3)/2; w=rng.uniform(0,2*np.pi,(3,2))
    return lambda u,x:(2*(1+sum(a[j]*np.cos((j+1)*x+w[j,0])*np.cos(6*u+w[j,1]) for j in range(3))))**2
def judge(y,D):
    a,b,v=[second(P(y,d)) for d in D]; e=max(abs(v-a),abs(v-b),1e-13); return (1 if v>3*e else -1 if v<-3*e else 0),v
for u1 in(.18,.22,.26,.30):
    for s in range(3):
        T=ring();D=[rim(T,.5,u1,M,4*M) for M in(48,64,96)];H=None;c=0
        for _ in range(100):
            n=rng.integers(5,9);y=np.sort((2*np.pi*np.arange(n)/n+rng.uniform(-.12,.12,n)+rng.uniform(0,6.28))%(2*np.pi));j,v=judge(y,D)
            if j==1 and all(judge(y[list(q)],D)[0]==-1 for q in combinations(range(n),4)):
                if H is None:H=rim(T,.5,u1,144,576)
                c+=1;tot+=1;byn[int(n)]=byn.get(int(n),0)+1
                w=second(P(y,H));qs=max(second(P(y[list(q)],H)) for q in combinations(range(n),4));same+=(w>0 and qs<0);ratio.append((w,qs))
        per.append((u1,c))
print("only K:",tot,"| confirmed with 144 waves:",same,"| by number of contacts",byn,"| per sheet",per)
print("smallest breach %.1e, largest quartet value %.1e"%(min(a for a,_ in ratio),max(b for _,b in ratio)),"seconds %.0f"%(time.time()-t0))
