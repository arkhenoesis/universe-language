"""Critic 2, S-0009. How many of the violations in orchestrator/aimed.txt are already seen by some FOUR of the contacts? Same program, same seeds; only a count is added."""
import sys,os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../orchestrator')); sys.dont_write_bytecode=True; sys.path.insert(0,'.')
from itertools import combinations
src=open('aimed.py').read()
a="        if v>3*e: worst=max(worst,v)\n"; assert a in src
src=src.replace(a,a+"        N[len(y)]=N.get(len(y),0)+1\n        if v>3*e: Q[0]+=1; W=P(y,D[2]); Q[1]+=len(y)>4 and max(second(W[np.ix_(c,c)]) for c in combinations(range(len(y)),4))<=0; Q[2]+=len(y)==4\n")
src=src.replace("near=-9; big=0\n","near=-9; big=0; Q=[0,0,0]; N={}\n").replace("print('%-22s","print('sets of each size',dict(sorted(N.items())),'| violations %d, of them four contacts only %d, five or six contacts with ALL quartets good %d |'%(Q[0],Q[2],Q[1]),end=' '); print('%-22s")
exec(src)
