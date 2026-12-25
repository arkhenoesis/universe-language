"""Own check of critic 2's example: a ring of five resistors 0.3, 0.3, 30, 30, 0.3, contacts at the corners. Orchestrator.
Resistance between two corners: (arc)(rest)/total. Quartet 1,2,3,4 in order: v from exp(-pi v Ra)+exp(-pi v Rb)=1, Ra=qt/T, Rb=ps/T.
Then exp(pi s d) with zero diagonal, 50 digits; s0 = the scale at which the second eigenvalue is 0:
conductance >= m everywhere asks for one positive eigenvalue of exp(pi m d), so m <= s0. (First version printed 1/s0, wrong.)"""
from itertools import combinations
from mpmath import mp,mpf,exp,pi,matrix,eigsy,findroot
mp.dps=50; r=[mpf(3)/10,mpf(3)/10,mpf(30),mpf(30),mpf(3)/10]; T=sum(r); pos=[sum(r[:i]) for i in range(5)]
d=lambda i,j:abs(pos[i]-pos[j])*(T-abs(pos[i]-pos[j]))/T
for q in combinations(range(5),4):
    a=[(pos[q[(k+1)%4]]-pos[q[k]])%T for k in range(4)]; Ra=a[1]*a[3]/T; Rb=a[0]*a[2]/T
    f=lambda v:exp(-pi*v*Ra)+exp(-pi*v*Rb)-1; lo,hi=mpf(10)**-6,mpf(10)**6
    for _ in range(300):
        m=(lo+hi)/2; lo,hi=(m,hi) if f(m)>0 else (lo,m)
    print('contacts',[i+1 for i in q],'v = %.4f'%lo)
def ev(s): return sorted(eigsy(matrix(5,5)+matrix([[exp(pi*s*d(i,j)) if i!=j else 0 for j in range(5)] for i in range(5)]),eigvals_only=True))
print('eigenvalues of exp(pi d):',['%.4g'%float(e) for e in ev(1)])
lo,hi=mpf('.5'),mpf(3)
print('second eigenvalue at scales .9 1 1.1 1.5 3:',['%+.3g'%float(ev(mpf(s))[-2]) for s in('.9','1','1.1','1.5','3')])
s=findroot(lambda s:ev(s)[-2],(mpf('1.0'),mpf('1.1')),solver='anderson'); print('second eigenvalue is 0 at scale %.4f, so K proves a spot of conductance at most %.4f (quartets alone: at most the least v)'%(s,s))
