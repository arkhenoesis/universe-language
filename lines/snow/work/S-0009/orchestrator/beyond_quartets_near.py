"""Second run, close to the border: the ring is 1.05 to 1.30 and the middle 0.90 (control) or 1.01 (good). Reason: in the first run the good
tables stayed at -1.4e-02 or lower, far from 0. Rule, contacts and counts as before, new seed (81). First text: Can a test see a breach of K that no four contacts show? Orchestrator, after critic 2 (453 of 454 violations in aimed.txt are seen by four contacts).
Sheet: even middle of conductance c, uneven better ring around it (1.4 to 2.6, uneven along and across), ring thickness u1 in growth coordinates.
5 to 8 contacts spread nearly evenly (each moved by up to 0.12), turned at random. Same procedure for control (c = 0.5) and good sheets (c = 1.02).
Rule fixed before the run: value v = second/first eigenvalue at 96 waves, err = largest difference to 48 and 64 waves. broken: v > 3 err, obeys: v < -3 err.
'quartets good' = every four of the contacts obey by the same rule. The test counts only if the control has cases that are broken with all quartets good."""
import numpy as np
from itertools import combinations
from grow import rim,P,second
rng=np.random.default_rng(81)
def ring():
    a=rng.uniform(.05,.3,3)/2; w=rng.uniform(0,2*np.pi,(3,2))
    return lambda u,x:(1.17*(1+.33*sum(a[j]*np.cos((j+1)*x+w[j,0])*np.cos(6*u+w[j,1]) for j in range(3))))**2
def judge(y,D):
    a,b,v=[second(P(y,d)) for d in D]; e=max(abs(v-a),abs(v-b),1e-13); return (1 if v>3*e else -1 if v<-3*e else 0),v
for name,c in(('control c=0.90',.9),('good    c=1.01',1.01)):
    tot=dict(broken=0,obey=0,unresolved=0,only_K=0); near=-9; biggest=0
    for u1 in(.10,.20,.30,.45):
        for s in range(3):
            T=ring(); D=[rim(T,c,u1,M,4*M) for M in(48,64,96)]
            for _ in range(100):
                n=rng.integers(5,9); y=np.sort((2*np.pi*np.arange(n)/n+rng.uniform(-.12,.12,n)+rng.uniform(0,6.28))%(2*np.pi)); j,v=judge(y,D)
                tot[{1:'broken',-1:'obey',0:'unresolved'}[j]]+=1; near=max(near,v)
                if j==1 and all(judge(y[list(q)],D)[0]==-1 for q in combinations(range(n),4)): tot['only_K']+=1; biggest=max(biggest,v)
    print(name,'1200 tables:',tot,'| largest value %+.1e | largest breach with all quartets good %.1e'%(near,biggest),flush=True)
