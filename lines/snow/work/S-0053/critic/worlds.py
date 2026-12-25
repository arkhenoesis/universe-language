"""S-0053, critic. Nastier INVENTED worlds. No measured value is read.
Unit of power: its mean. Unit of a store: mean power x hour. Step: 5 minutes.
Every world gets the same bad luck, drawn at random: delay 0 to 60 min, wrong formula of the supply (half of the cases),
error of the supply, time of day, season, eleven-year cycle, gaps, noise, direct driving."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'worker'))
import numpy as np, power as w
from scipy.signal import lfilter, find_peaks
DT=w.DT; YR=w.YR; H=12
def ex(x,tau):
    a=np.exp(-DT/tau); return lfilter([1-a],[1,-a],x)
def steps(n,r,shape,lo,hi):
    """values that jump at random moments; the spells have a heavy tail (minimum lo hours, cut at hi hours)"""
    d=[];tot=0
    while tot<n:
        k=np.maximum(1,(np.minimum(lo*(1+r.pareto(shape,20000)),hi)/DT).astype(int)); d.append(k); tot+=k.sum()
    d=np.concatenate(d); return np.repeat(r.standard_normal(len(d)),d)[:n]
def wind(n,r):
    t=np.arange(n)*DT; ph=r.uniform(0,2*np.pi); cyc=np.cos(2*np.pi*t/(11*8766)+ph)
    B=5*np.exp(.12*cyc+.22*w.ou(n,60,r)+.27*w.ou(n,12,r)+.12*w.ou(n,1,r))
    v=np.exp(np.log(420)+.10*np.cos(2*np.pi*t/(27.27*24)+r.uniform(0,6))+.17*w.ou(n,50,r)-.03*cyc)
    z=.62*w.ou(n,.35,r)+.62*steps(n,r,1.3,.25,40)+.33*w.ou(n,3,r)+.25*w.ou(n,12,r)
    y=.5*w.ou(n,.6,r)+.85*steps(n,r,1.1,.5,60)
    for i in np.where(r.random(n)<14/YR*(1+.6*cyc))[0]:           # storms: sudden rise, slow fall, slow turn of the field
        L=int(r.uniform(12,36)/DT); j=np.arange(min(L,n-i)); f=np.exp(-j/(L/2.5))
        B[i:i+len(j)]*=1+r.exponential(1.1)*f; v[i:i+len(j)]*=1+r.uniform(.05,.6)*f
        z[i:i+len(j)]+=r.uniform(0,2.2)*np.cos(np.pi*j/L*r.uniform(.5,1.6)+r.uniform(0,6))
    s=np.sin(np.arctan2(np.abs(y),z)/2)
    P=v*B**2*s**4; N=v**(4/3)*B**(2/3)*s**(8/3)
    return P/P.mean(),N/N.mean(),z
KINDS={ # name: truth. M memory without store, N no store no memory, S share, L loose, C ceiling, F floor, K clock
 'no memory, luck':'N','no memory, wind jumps':'N','no memory, wind jumps, big dips last longer':'N',
 'memory 2 h, luck':'M','memory 4 h, luck':'M','memory 6 h, luck':'M','memory 4 h, saturating, luck':'M',
 'memory 4 h, wind jumps':'M','memory 4 h, index starts it':'M','memory 4 h, index only, no events':'M','memory 4 h, chains in storms':'M',
 'share 0.3':'S','share 0.5':'S','share 0.7':'S','both ends loose':'L',
 'clock: big event, long rest':'K',
 'ceiling, printed model':'C','ceiling, size by luck':'C','ceiling, size by 3 h of power':'C','ceiling, weak measure':'C',
 'floor, luck':'F','floor, northward turn':'F','floor, weak measure':'F',
 # added after the borders of the second forecast were set
 'memory 4 h, big dips last longer':'M','memory 4 h, northward turn':'M','memory 4 h, tired after an event':'M','memory 3 h, square root':'M','floor, luck, index remembers 4 h':'F'}
def events(k,P,z,r):
    n=len(P); p=P.tolist(); q=(P*DT).tolist(); u=r.random(n).tolist(); g=np.exp(.35*r.standard_normal(n)).tolist(); e=r.random(n).tolist()
    ev=[]; last=-99
    if KINDS[k] in 'NMK':
        tau=float(k.split()[1]) if k.startswith('memory') else .5
        M=ex(P,tau); d=np.zeros(n); d[6:]=P[6:]-P[:-6]
        if 'saturating' in k: M=2.2*M/(1+M/1.2)
        h=np.full(n,.022)*(M>.15)
        if 'jumps' in k: h=(d>.8)*.25
        if 'root' in k: M=1.2*np.sqrt(M)
        if 'northward' in k: h=np.zeros(n); h[4:]=((z[4:]-z[:-4])>1.)*.3*(M[4:]>.15)
        if 'index starts' in k: h=.02*np.minimum(M,4)**1.5
        if 'chains' in k: h=np.full(n,.008)+.05*(ex(P,8)>2.5)
        if 'only' in k: h=np.zeros(n)
        if 'clock' in k: h=np.full(n,.05)*(P>.1)
        h=h.tolist(); m=M.tolist(); rest=0
        for i in np.where(np.array(u)<np.array(h))[0].tolist():
            if i-last<max(6,rest): continue
            s=1.8*m[i]*g[i]+.15
            if 'tired' in k: s*=1-.8*np.exp(-(i-last)*DT/3)
            if 'clock' in k: s=1.8*g[i]**2*(.5+.5*min(m[i],3)); rest=int(1.6*s/DT)
            ev.append((i,s)); last=i
        return ev
    f=float(k.split()[1]) if k.startswith('share') else 0; L=0.; m3=ex(P,3.).tolist(); turn=np.zeros(n,bool); turn[4:]=(z[4:]-z[:-4])>1.; turn=turn.tolist()
    for i in range(n):
        L+=q[i]
        if i-last<6: continue
        s=None
        if k[0]=='c':
            if L>=3: s=2.16*g[i]**1.7 if 'luck' in k else max(2.7*(m3[i] if '3 h' in k else p[i]),.15)*g[i]
        elif k=='floor, northward turn':
            if L>.7 and turn[i] and u[i]<.5: s=.95*L
        elif k[0]=='f':
            if u[i]<.0025*L*L: s=.95*L
        elif f:
            if u[i]<.0025*L*L*(1.6*f): s=f*L*g[i]**.4
        elif u[i]<.002*L*L: s=L*(.15+.7*e[i])
        if s is not None: L-=s; ev.append((i,s)); last=i
    return ev
def index(k,P,ev,r,drv,noise):
    n=len(P); x=np.zeros(n)
    tau=float(k.split()[1]) if k.startswith('memory') else .5
    vm=ex(np.sqrt(np.minimum(P,8)),.5)
    if 'remembers' in k: tau=4.
    if tau>.5: vm=.4*vm+.6*np.sqrt(np.minimum(ex(P,tau),8))
    if 'only' in k: return 100*drv*vm+150*ex(P,tau)**.8*np.exp(.35*w.ou(n,.7,r))+noise*np.abs(w.ou(n,.4,r))
    if 'last longer' in k:
        b=np.zeros(n)
        for i,s in ev:
            T=.45*(1+.5*min(s,8)); j=np.arange(min(int(8*T/DT),n-i))*DT
            b[i:i+len(j)]+=s*np.exp(.3*r.standard_normal())*np.e*j/T*np.exp(-j/T)
    else:
        for i,s in ev: x[i]+=s*np.exp(.3*r.standard_normal())
        b=np.convolve(x,w.S)[:n]
    return drv*100*vm+110*b+25*np.abs(w.ou(n,.4,r))+noise*np.abs(w.ou(n,.4,r))
def ruleA(b,step=60):
    """the worker's: up by `step` in 15 min and still up; size = highest value in 90 min minus start"""
    n=len(b); rise=np.zeros(n); rise[:-3]=b[3:]-b[:-3]; f=[]; l=-99
    for i in np.where(rise>step)[0]:
        if i-l<12 or i+24>=n: continue
        if b[i+3:i+9].mean()-b[i]<.8*step: continue
        f.append((i,b[i:i+18].max()-b[i])); l=i
    return f
def ruleB(b,depth=100):
    """by the dip as a whole: smooth over 25 min, peaks that stand out by `depth`; onset = last moment under 15 percent of the way up"""
    s=np.convolve(b,np.ones(5)/5,'same'); pk,pr=find_peaks(s,prominence=depth,wlen=72); f=[]; l=-99
    for q in pk:
        j=max(q-24,0); seg=s[j:q+1]; k0=j+int(np.argmin(seg)); lo=s[k0]
        i=k0+int(np.where(s[k0:q+1]<=lo+.15*(s[q]-lo))[0][-1])
        if i-l<9: continue
        f.append((i,s[q]-lo)); l=i
    return f
def make(k,seed,years=10):
    r=np.random.default_rng([seed,list(KINDS).index(k)]); n=years*YR; P,N,z=wind(n,r)
    drv=r.uniform(.5,3); err=r.uniform(.2,.9); noise=r.uniform(15,60); lag=r.integers(0,13); wrong=r.random()<.5
    if 'weak' in k: err=r.uniform(1,1.5); wrong=True
    T=N if wrong else P; T=np.r_[np.full(lag,T[0]),T[:n-lag]]                       # what really drives
    ev=events(k,T,z,r); b=index(k,T,ev,r,drv,noise); t=np.arange(n)*DT
    b=b*(1+r.uniform(0,.4)*np.cos(2*np.pi*t/24+r.uniform(0,6)))*(1+r.uniform(0,.25)*np.cos(4*np.pi*t/8766+r.uniform(0,6)))
    Q=P*np.exp(err*w.ou(n,1.5,r)); bad=np.zeros(n)
    for i in r.integers(0,n,int(n*DT/40)): bad[i:i+int(r.exponential(4)/DT)+1]=1
    return dict(P=P,T=T,Q=Q,b=b,ev=ev,bad=bad,lag=lag,wrong=wrong,err=err,drv=drv)
