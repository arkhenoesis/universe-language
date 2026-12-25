# Critic's attack on S-0014, second part. Invented lists only; 4,000 children, 60 lists each.
# (a) does T know a bend from 'larger mothers, larger children' without any bend? (b) three faults missing in the toy.
import sys,os,numpy as np
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','worker'))
from toy_kink import kink,score
def go(kind,seed,N=4000):
    r=np.random.default_rng(seed); n=(80 if 'error' in kind else 60)*N; lo=2. if 'error' in kind else 3.   # with a common error start far below the cut, else the start itself fakes a T
    M=lo+r.exponential(1/1.3,n); M=M[M>(lo+.2 if lo<3 else 3.4)][:40*N if lo<3 else 5*N]; n=len(M)   # 1.3 = 2.4 - 1.1: mothers weighted by their number of children
    c=lo+r.exponential(1/2.4,n); keep=np.ones(n,bool); e1,e2=r.normal(0,.1,(2,n))
    if kind=='bend': c=kink(r,M)
    if kind=='no bend, slope falls with mother': c=3+r.exponential(1/(2.4*np.exp(-.42*(M-3.9))),n)
    if kind=='patchy list: a fifth of places complete only from 3.7':
        far=r.random(n)<.2; f=lambda y: r.random(n)<1/(1+np.exp(-(y-3.7)/.1)); keep=~far|(f(M)&f(c))
    if kind=='common error 0.2 of mother and child': s=r.normal(0,.2,n); e1+=s; e2+=s
    c=c+e1; Mo=M+e2; k=keep&(c>=3.1)&(Mo>=3.5)&(Mo<5); return score(c[k][:N]-3.1,Mo[k][:N]-3.1,r)
for k in ('one slope','bend','no bend, slope falls with mother','patchy list: a fifth of places complete only from 3.7','common error 0.2 of mother and child'):
    a=np.array([go(k,s) for s in range(60)]); d=a[:,0]-a[:,1]
    print('%-56s T %.1f +- %.1f  L %.1f +- %.1f  T-L %.1f +- %.1f'%(k,a[:,0].mean(),a[:,0].std(),a[:,1].mean(),a[:,1].std(),d.mean(),d.std()))
