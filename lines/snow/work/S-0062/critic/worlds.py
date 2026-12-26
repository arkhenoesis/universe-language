"""Worlds without and with an arrow, through the whole chain and the words. usage: worlds.py NSTARS TRIALS SEED"""
import sys,os
sys.path.append(os.path.expanduser('~/.local/lib/python3.10/site-packages'))
import numpy as np
from scipy import stats
from collections import Counter
from counts import sil,D
from extra import dips,cut2
from scipy.stats import norm
n,T,seed=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); g=np.random.default_rng(seed)
X=(np.arange(100)+.5)/100
def shape(c):
    if c=='two': p=np.where(X<.4,.25*np.exp(-.5*((X-.15)/.04)**2)/.04,.75*np.exp(-.5*((X-.8)/.04)**2)/.04); return p/p.sum()   # weak early part, strong late part, gap between
    # one hump:     # pulse shape in the window, rise and fall of unequal length; c = place of the peak
    p=np.where(X<c,np.exp(-.5*((X-c)/(c/2.5))**2),np.exp(-.5*((X-c)/((1-c)/2.5))**2)); return p/p.sum()
def star(kind,a=0.,c=.5,N=1030):
    s=g.uniform(.01,.16); nb=g.choice([6,12,25]); ns=g.choice([1.5,3,6]); q=[];on=True      # lengths of bursts and silences, drawn from an exponential law
    while len(q)<N: q+=[on]*max(1,int(np.ceil(g.exponential(nb if on else ns)))); on=not on
    q=np.array(q[:N]); z=g.standard_normal(N+20); z=np.convolve(z,.5**np.arange(6),'same')[10:N+10]; z/=z.std(); e=np.exp(.35*z)
    if kind=='dips':    # every dip falls slowly and ends suddenly; also the silences are its ends
        x=np.zeros(N);v=0
        for i in range(N):
            v+=g.exponential(.18)*1.; 
            if v>g.uniform(.5,1.6): v=0
            x[i]=v
        e=np.exp(.2*z)*np.clip(1.4-.75*x,.35,None); q=~((np.r_[x[1:],0]==0)&(g.random(N)<.35)) 
    if kind=='slow': e=e*np.exp(.8*np.cumsum(g.standard_normal(N))/np.sqrt(N)*1.5)
    if kind=='weak': e=np.exp(.9*z);q=np.ones(N,bool)          # no true silences, only weak pulses
    if kind=='drift': P=g.uniform(3,12);e=e*(1+.6*(2*((np.arange(N)/P)%1)-1))            # sawtooth in time, silences anywhere
    if kind=='reset':                                        # the wandering starts anew after each silence
        P=g.uniform(4,12);k=np.zeros(N)
        for i in range(1,N): k[i]=k[i-1]+1 if q[i] else 0
        e=e*(1+.6*np.sin(2*np.pi*(k/P+g.random())))
    y=e*q
    if kind in('fade','near') :
        r=[1/.85,.7/.85,.45/.85,.3/.85] if kind=='fade' else [2,0,0,0]
        for i in range(N):
            if not q[i]: continue
            for k in range(1,5):
                if i+k<N and not q[i+k]: y[i]*=max(.25,1-a/2*r[k-1]);break
            for k in range(1,5):
                if i-k>=0 and not q[i-k]: y[i]*=max(.25,1+a/2*r[k-1]);break
    if kind=='cut' or c!=.5:
        F=np.cumsum(shape(c))
        for i in range(1,N-1):
            if q[i] and not q[i+1]: y[i]*=F[g.integers(100)]
            elif q[i] and not q[i-1]: y[i]*=1-F[g.integers(100)]
    if kind=='storm':       # interference: sudden start, slow end, 15 times
        for i in g.integers(0,N-9,15): y[i:i+9]+=g.uniform(1,3)*np.exp(-np.arange(9)/3)
    if kind=='radio': y=y+(g.random(N)<.02)*g.normal(0,1.5,N)
    y=y+s*g.standard_normal(N); return y/y.mean(),shape(c),s
def one(st):
    y,p,s=st; r=sil(y)
    if len(r)<8: return None
    x=np.concatenate([y[i:j] for i,j in r]).mean()
    x+=s*norm.pdf(.2/s)/norm.cdf(.2/s)       # noise taken out, see silent_rule.py
    if abs(x)>=.05: return None
    d=D(y,r); r3=sil(y,skip=1); r4=sil(y,K=4); dd=D(y,dips(y))
    t=d.mean()/(d.std(ddof=1)/np.sqrt(d.size)); pi=2*stats.t.sf(abs(t),d.size-1)
    return d.mean(),D(y,r3,1).mean() if len(r3)>=8 else np.nan,D(y,r4).mean() if len(r4)>=8 else np.nan,dd.mean() if dd.size>=5 else np.nan,cut2(p,y,4000),pi
def iv(x,q=.99):
    x=x[np.isfinite(x)]
    if x.size<8: return -9,9
    h=stats.t.ppf(.5+q/2,x.size-1)*x.std(ddof=1)/np.sqrt(x.size); return x.mean()-h,x.mean()+h
def word(R):
    A,S,B,Q,C,P=R.T; sg=1; own=' +own' if stats.binom.sf((P<.01).sum()-1,P.size,.01)<.01 else ''
    if A.size<15: return 'too few'
    lo,hi=iv(A)
    if lo>0 or hi<0:
        f=1 if lo>0 else -1; nm='' if f>0 else 'REVERSE '
        if iv(f*(A-C))[0]<=0: return nm+'arrow, cut pulse not excluded'
        x=f*(A-Q); k=np.isfinite(x)
        if k.sum()<8: return nm+'arrow, silence against dips open'
        if iv(f*Q,.95)[0]>0: return nm+'arrow at every dip'
        if iv(x,.95)[0]>0: return nm+'ARROW AT SILENCE'+('' if (f*A>0).mean()>=.6 else ', not in most stars')
        return nm+'arrow, silence against dips open'
    if lo>-.1 and hi<.1: return 'no common arrow of 0.1'+own
    return 'cannot tell'+own
if __name__=='__main__':
    print(f'{n} truly silent stars, {T} trials. Means over stars and trials: A | next pulse skipped | bursts>=4 | dips | cut number from the shape; stars lost; words in percent')
    W=[('no arrow',lambda:star('no')),('arrow .1, spread .1',lambda:star('fade',g.normal(.1,.1))),('arrow .1, spread .2',lambda:star('fade',g.normal(.1,.2))),('arrow .2, spread .2',lambda:star('fade',g.normal(.2,.2))),('arrow .2, spread .4',lambda:star('fade',g.normal(.2,.4))),
     ('arrow .2 only in the next pulse, spread .2',lambda:star('near',g.normal(.2,.2))),('each its own, .4',lambda:star('fade',g.normal(0,.4))),('cut, even shape',lambda:star('cut')),('cut, all peaks at .4',lambda:star('cut',c=.4)),('cut, all peaks at .25',lambda:star('cut',c=.25)),
     ('cut, peaks .3 to .7',lambda:star('cut',c=g.uniform(.3,.7))),('arrow at every dip',lambda:star('dips')),('slow brightness',lambda:star('slow')),('weak pulses, no silence',lambda:star('weak')),('wandering, silence anywhere',lambda:star('drift')),('wandering starts anew',lambda:star('reset')),('radio noise',lambda:star('radio')),('cut, all: weak early, strong late part',lambda:star('cut',c='two')),('interference, sudden start slow end',lambda:star('storm'))]
    out={}
    if len(sys.argv)>5: W=[v for v in W if v[0].startswith(sys.argv[5])]
    for nm,mk in W:
        cnt=Counter();al=[];lost=tot=0
        for _ in range(T):
            R=[one(mk()) for _ in range(n)]; tot+=n; k=[r for r in R if r]; lost+=n-len(k)
            tries=0
            while len(k)<n and nm[:4]!='weak' and tries<20*n:      # fill up: n stars that pass
                r=one(mk());tries+=1
                if r:k.append(r)
            if len(k)<3: cnt['too few']+=1;continue
            k=np.array(k);al.append(k);cnt[word(k)]+=1
        m=np.nanmean(np.concatenate(al),0) if al else np.full(6,np.nan)
        out[nm]=[list(map(float,m)),lost/tot,dict(cnt),T]
        print(nm,'|',' | '.join('%.3f'%v for v in m[:5]),'| lost %.0f%% |'%(100*lost/tot),'; '.join(f'{a} {100*b/T:.0f}' for a,b in cnt.most_common()),flush=True)
    import json;json.dump(out,open(sys.argv[4],'w'))
