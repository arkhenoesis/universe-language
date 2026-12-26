"""Joins the runs of worlds.py. usage: merge.py FILES"""
import sys,json
from collections import Counter
R=[json.load(open(f)) for f in sys.argv[1:]]
for nm in R[0]:
    T=sum(r[nm][3] for r in R);c=Counter()
    for r in R:c.update(r[nm][2])
    m=[sum(r[nm][0][i]*r[nm][3] for r in R)/T for i in range(5)]
    print(nm,'|',' | '.join('%.3f'%v for v in m),'| lost %.0f%% |'%(100*sum(r[nm][1] for r in R)/len(R)),'; '.join(f'{a} {100*b/T:.0f}' for a,b in c.most_common()))
