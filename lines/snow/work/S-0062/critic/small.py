"""1. What A is for bursts of a fixed length (exact, no noise). 2. How large a cut pulse can be, by shape (exact). 3. Weak pulses without true silence: energy inside, at noise .01 to .16"""
import sys,os
sys.path.append(os.path.expanduser('~/.local/lib/python3.10/site-packages'))
import numpy as np
from counts import sil,D
from extra import cut
g=np.random.default_rng(5); w=np.array([1,.7,.45,.3])/.85*.1      # true arrow .2: first pulses up, last pulses down
for L in(2,3,4,5,6,10,20):
    b=np.ones(L)
    for k in range(4):
        if k<L: b[k]+=w[k];b[L-1-k]-=w[k]
    e=np.tile(np.r_[b,0,0],40); r=sil(e); print('burst length',L,'A %.3f (planted .2)'%D(e,r).mean(),'pulses shared by start and end:',max(0,4-L))
X=(np.arange(200)+.5)/200
def hump(c): return np.where(X<c,np.exp(-.5*((X-c)/(c/2.5))**2),np.exp(-.5*((X-c)/((1-c)/2.5))**2))
for nm,p in [('one hump, peak at %.1f'%c,hump(c)) for c in(.5,.4,.3,.2,.1)]+[('sudden rise, slow fall',np.exp(-X*4)*(X>.03))]+[('early part %.2f of the light, gap'%a,a*np.exp(-.5*((X-.15)/.04)**2)+(1-a)*np.exp(-.5*((X-.8)/.04)**2)) for a in(.1,.19,.25,.35,.5)]:
    print('cut pulse:',nm,'A %.3f if every switch falls inside the pulse; %.3f if switches fall anywhere in the turn (window 0.06)'%(cut(p/p.sum()),.06*cut(p/p.sum())))
for s in(.01,.05,.1,.16,.2):
    for sd in(.6,.9,1.2):
        v=[]
        for _ in range(40):
            e=np.exp(sd*g.standard_normal(1030));e/=e.mean();e+=s*g.standard_normal(1030);r=sil(e)
            if len(r)>=8: v.append(np.concatenate([e[i:j] for i,j in r]).mean())
        print('weak pulses only, noise',s,'width',sd,': stars with 8 silences',len(v),'of 40; energy inside %.3f; within .05: %d, within .1: %d'%(np.mean(v) if v else np.nan,sum(abs(x)<.05 for x in v),sum(abs(x)<.1 for x in v)))
