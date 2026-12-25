"""Counts with the stricter border: outside/inside under 0.25 (chosen after the main test, before final.py). Input: result files of second.py or long.py."""
import sys, numpy as np, worlds as W
K=list(W.KINDS)
for f in sys.argv[1:]:
    o=np.load(f); y=o[:,2:]; S=[y[:,j+3]-y[:,j+2]+y[:,j+5]-y[:,j+4] for j in (0,20)]; fl=(S[0]<-.24)&(S[1]<-.24)
    bk=np.all([(y[:,j+6]>0)&(y[:,j+8]/y[:,j+6]<.25)&(y[:,j+10]/y[:,j+11]>4) for j in (0,20)],0)
    for t,ks in {t:[i for i,k in enumerate(K) if W.KINDS[k]==t] for t in 'NMSLKCF'}.items():
        m=np.isin(o[:,0],ks)
        if m.any(): print(t,'cases',m.sum(),'first forecast floor',fl[m].sum(),'second passed',bk[m].sum(),'both',(fl&bk)[m].sum(),[(K[i],int((fl&bk)[o[:,0]==i].sum())) for i in ks if (fl&bk)[o[:,0]==i].any()])
