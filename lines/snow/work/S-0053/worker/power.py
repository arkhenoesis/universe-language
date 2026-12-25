"""S-0053, power on INVENTED data. No measured value is read.
A store is filled by an invented, changing solar wind; it empties in events.
The bay (like the index AL) = driven part + unloading part + noise. Events are found again
from the bay by a simple rule, so some are missed and some are false. Gaps in the wind.
Question: does size go with the supply AFTER (ceiling) or BEFORE (floor)?
Use: python3 power.py [years] [repeats]"""
import sys, numpy as np
from scipy.signal import lfilter
from scipy.stats import rankdata
DT=1/12.                       # 5 minutes, in hours
YR=int(8766/DT)
D=2.7                          # hours of supply per event (Freeman & Morley 2004: 2.6 to 2.9)

def ou(n,tau,r):
    a=np.exp(-DT/tau); return lfilter([np.sqrt(1-a*a)],[1,-a],r.standard_normal(n))
def wind(n,r):
    B=5*np.exp(0.45*ou(n,15,r)); v=430*np.exp(0.2*ou(n,40,r))
    z=0.55*ou(n,0.5,r)+0.6*ou(n,3,r)+0.58*ou(n,12,r); y=0.4*ou(n,1,r)+0.9*ou(n,20,r)
    th=np.arctan2(np.abs(y),z); P=v*B**2*np.sin(th/2)**4
    return P/P.mean(),z
def world(kind,P,z,r):
    """returns list of (step, released energy in units of mean supply x hour)"""
    n=len(P); q=(P*DT).tolist(); p=P.tolist(); u=r.random(n).tolist()
    g=np.exp(0.3*r.standard_normal(n)).tolist(); e=r.random(n).tolist()
    turn=np.zeros(n,bool); turn[4:]=(z[4:]-z[:-4])>1.0
    turn=turn.tolist(); L=0.; ev=[]; last=-99; top=3.0
    for i in range(n):
        L+=q[i]
        if i-last<6: continue
        s=None
        if kind=='ceiling, size by supply (MSM)':
            if L>=top: s=max(D*p[i],0.15)*g[i]
        elif kind=='ceiling, size by luck':
            if L>=top: s=D*0.8*g[i]**2
        elif kind=='floor, start by luck':
            if u[i]<0.035*DT*12*(L/3)**2*0.5: s=L*0.95
        elif kind=='floor, start by northward turn':
            if L>0.7 and turn[i] and u[i]<0.5: s=L*0.95
        elif kind=='both ends loose':
            if u[i]<0.035*DT*12*(L/4)**2*0.5: s=L*(0.15+0.7*e[i])
        elif kind=='no store, driven only':
            if p[i]>0.3 and u[i]<0.03: s=1.2*p[i]*g[i]
        if s is not None: L-=s; ev.append((i,s)); last=i
    return ev
S=np.arange(0,6,DT); S=S*np.exp(-2.22*S); S/=S.max()      # shape of a bay, Weimer 1994
def bay(P,ev,r,driven):
    n=len(P); x=np.zeros(n)
    for i,s in ev: x[i]+=s*np.exp(0.3*r.standard_normal())
    a=np.exp(-DT/0.5); vm=lfilter([1-a],[1,-a],np.sqrt(np.minimum(P,8)))
    return driven*100*vm+110*np.convolve(x,S)[:n]+25*np.abs(ou(n,0.4,r))
def find(b):
    """onset: rise of 60 nT in 15 min, still up after 30 min, 30 min apart; size: peak minus start"""
    n=len(b); rise=np.zeros(n); rise[:-3]=b[3:]-b[:-3]
    c=np.where(rise>60)[0]; out=[]; last=-99
    for i in c:
        if i-last<12 or i+24>=n: continue
        if b[i+3:i+9].mean()-b[i]<50: continue
        out.append((i,b[i:i+18].max()-b[i])); last=i
    return out
def pr(x,y,C):
    X=np.column_stack([np.ones(len(x))]+C)
    f=lambda v:v-X@np.linalg.lstsq(X,v,rcond=None)[0]
    a,b=f(x),f(y); return (a@b)/np.sqrt((a@a)*(b@b))
W=12; W2=24                      # cut out: one hour before the onset, two hours after it (the bay itself lasts)
def measure(P,ev,r,gaps=True):
    n=len(P); Q=P*np.exp(0.35*ou(n,1.5,r))                 # error of the supply
    bad=np.zeros(n)
    if gaps:
        for i in r.integers(0,n,int(n*DT/40)): bad[i:i+int(r.exponential(4)/DT)+1]=1
    c=np.r_[0,np.cumsum(Q*DT)]; h=np.r_[0,np.cumsum(bad)]
    t=np.array([e[0] for e in ev]); s=np.array([e[1] for e in ev])
    a,m,z=t[:-2],t[1:-1],t[2:]
    ok=(m-a>W+W2+3)&(z-m>W+W2+3)&(m-a<12/DT)&(z-m<12/DT)&((h[z]-h[a])==0)
    a,m,z,s=a[ok],m[ok],z[ok],s[1:-1][ok]
    R=lambda v:rankdata(v)/len(v)
    Bf=c[m-W]-c[a+W2]; Af=c[z-W]-c[m+W2]; p0=c[m]-c[m-W]; p1=c[m+W2]-c[m]
    C=[R(p0),R(p1)]
    x=[R(s),R(Bf),R(Af)]
    pb=pr(x[0],x[1],C+[x[2]]); pa=pr(x[0],x[2],C+[x[1]])
    return len(s),pb,pa,pa-pb
KINDS=['ceiling, size by supply (MSM)','ceiling, size by luck','floor, start by luck',
 'floor, start by northward turn','both ends loose','no store, driven only']
if __name__=='__main__':
    Y=int(sys.argv[1]) if len(sys.argv)>1 else 4; K=int(sys.argv[2]) if len(sys.argv)>2 else 6
    print(f'{Y} invented years, {K} repeats; link of size with supply before / after, each given the other and the hour on both sides')
    for drv in (1.0,2.0):
        print('driven part x',drv)
        for k in KINDS:
            o=[];true=[]
            for j in range(K):
                r=np.random.default_rng(1000*j+7); P,z=wind(Y*YR,r); ev=world(k,P,z,r)
                f=find(bay(P,ev,r,drv)); o.append(measure(P,f,r)); true.append(len(ev))
                if j==0: cl=measure(P,ev,r,False)
            o=np.array(o); m=o.mean(0); sd=o.std(0,ddof=1)
            print(f'{k:32s} events {np.mean(true)/Y:6.0f}/yr used {m[0]/Y:5.0f}/yr before {m[1]:+.3f} after {m[2]:+.3f} after-before {m[3]:+.3f} +- {sd[3]:.3f} | true list: {cl[1]:+.2f} {cl[2]:+.2f}',flush=True)
