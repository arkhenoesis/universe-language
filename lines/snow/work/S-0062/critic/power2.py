"""Star against star: which main number? 99 percent, two sides. False alarm (mu=0) and power in percent. 4000 trials. usage: power2.py"""
import sys,os
sys.path.append(os.path.expanduser('~/.local/lib/python3.10/site-packages'))
import numpy as np
from scipy import stats
g=np.random.default_rng(622); SE=np.array([.097,.048,.128,.126,.084,.067,.105]); T=4000
print('stars mean spread shape | t interval of the mean | drawn stars (bootstrap) | signs | ranks (Wilcoxon) | weighted (error and spread) | trimmed 10% | share seen above 0')
for n in(15,20,25,40,60):
    for mu,sp,sh in((0,.2,'bell'),(0,.4,'bell'),(0,.2,'tails'),(.1,.1,'bell'),(.1,.2,'bell'),(.1,.4,'bell'),(.2,.2,'bell'),(.2,.4,'bell'),(.2,.2,'tails'),(.2,.4,'tails')):
        se=g.choice(SE,(T,n)); b=g.standard_normal((T,n)) if sh=='bell' else g.standard_t(3,(T,n))/np.sqrt(3); x=mu+sp*b+se*g.standard_normal((T,n))
        m=x.mean(1);s=x.std(1,ddof=1); t=abs(m)/(s/np.sqrt(n))>stats.t.ppf(.995,n-1)
        B=400; bt=np.array([ (lambda q:q[0]>0 or q[1]<0)(np.quantile(r[g.integers(0,n,(B,n))].mean(1),[.005,.995])) for r in x[:800]])
        k=(x>0).sum(1);sg=2*np.minimum(stats.binom.cdf(k,n,.5),stats.binom.sf(k-1,n,.5))<.01
        w=stats.wilcoxon(x,axis=1,method='approx').pvalue<.01
        tau2=np.clip(s**2-(se**2).mean(1),0,None)[:,None]; W=1/(tau2+se**2); mw=(W*x).sum(1)/W.sum(1); sw=np.sqrt((W**2*(x-mw[:,None])**2).sum(1))/W.sum(1)*np.sqrt(n/(n-1)); wt=abs(mw)/sw>stats.t.ppf(.995,n-1)
        tr=stats.trim_mean(x,.1,axis=1); h=int(.1*n); xs=np.sort(x,1); wi=np.clip(xs,xs[:,[h]],xs[:,[n-h-1]]); st=wi.std(1,ddof=1)/(.8*np.sqrt(n)); tt=abs(tr)/st>stats.t.ppf(.995,n-2*h-1)
        print(n,mu,sp,sh,'|',' | '.join('%.1f'%(100*v.mean()) for v in(t,bt,sg,w,wt,tt)),'| %.0f'%(100*(x>0).mean()))
