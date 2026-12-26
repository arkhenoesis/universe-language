"""After the word, changes nothing: are the two stars with a strong arrow of their own a fault of the program? And is the spread between stars more than their errors?
usage: look_odd.py DIR TABLE"""
import sys,os
sys.path.append(os.path.expanduser('~/.local/lib/python3.10/site-packages')); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy import stats,optimize
from run import read,silences,arrow,star
R=[l.split() for l in open(sys.argv[2]).read().splitlines()[1:]]; A=np.array([float(r[3]) for r in R]); E=np.array([float(r[4]) for r in R]); n=A.size
q=lambda t:((A-(A/(E**2+t*t)).sum()/(1/(E**2+t*t)).sum())**2/(E**2+t*t)).sum()
print('spread: chi2 %.1f for %d, p %.2g; true spread between stars about %.3f'%(q(0),n-1,stats.chi2.sf(q(0),n-1),optimize.brentq(lambda t:q(t)-(n-1),0,2) if q(0)>n-1 else 0))
k=np.array([r[0] not in('J1646-6831','J1741-0840') for r in R]); print('without the two: chi2 %.1f for %d, M %+.3f'%((((A-np.average(A,weights=E**-2))/E)[k]**2).sum(),k.sum()-1,A[k].mean()))
k=np.array([r[0]!='J1741-0840' for r in R]); h=stats.t.ppf(.995,k.sum()-1)*A[k].std(ddof=1)/k.sum()**.5; print('without J1741-0840 only: M %+.3f, 99 percent %+.3f to %+.3f'%(A[k].mean(),A[k].mean()-h,A[k].mean()+h))
for nm in('J1646-6831','J1741-0840'):
    z=read(os.path.join(sys.argv[1],nm+'.npz')); e=z['e']; r=silences(e); d=arrow(e,r); t=star(z); m=len(r)//2; T=lambda x:'%+.3f +- %.3f'%(x.mean(),x.std(ddof=1)/x.size**.5)
    print(nm,'p %.1g | first half of the record %s | second half %s | quiet %+.3f | next pulse skipped %+.3f | cut number %+.3f | dips %+.3f (%d) | window %.2f of the turn'%(t['p'],T(d[:m]),T(d[m:]),t['quiet'],t['skip'],t['C'],t['Q'],t['ndip'],z['w']))
    r4=silences(e,4); print('   mean energy, 4 before:',np.round([np.mean([e[i-c] for i,j in r4]) for c in(4,3,2,1)],2),' 4 after:',np.round([np.mean([e[j+c] for i,j in r4]) for c in range(4)],2),len(r4),'silences')
