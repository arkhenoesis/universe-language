"""Shared by count.py and practice.py. A visit = one passage by the Sun.
Same number of days before and after the passage means same distance from the Sun,
so shells are |day - passage| in steps of 20 days, 0 to 160. By-eye estimates, or camera values with eye=False; never mixed."""
import numpy as np, glob, os
EYE=set(map(ord,'SMBIEO')); CAM=set(map(ord,'CZVk')); STEP=20.; LAST=160.
def visits(D,n,z,need=2,eye=True):
    i=np.nonzero(z['num']==n)[0][0]; a=np.load(f'{D}/obs/{n}.npz')['a']
    a=a[(a[:,3]==0)&(a[:,4]==0)&np.isin(a[:,1],list(EYE if eye else CAM))]
    Ts=[x for x in z['T'][i] if x==x]; q=dict(zip(z['T'][i],z['q'][i]))
    if z['T0'][i]>0 and min(abs(z['T0'][i]-x) for x in Ts or [0])>300: Ts.append(z['T0'][i])
    out=[]
    for T in sorted(Ts):
        k=np.abs(a[:,0]-T)<LAST
        if not k.any(): continue
        b=a[k]; day=b[:,0]-T; de=np.interp(b[:,0],z['t'],z['d'][:,i]); r=np.interp(b[:,0],z['t'],z['r'][:,i])
        sh=(np.abs(day)//STEP).astype(int); se=day>0
        good=[s for s in range(int(LAST/STEP)) if ((sh==s)&se).sum()>=need and ((sh==s)&~se).sum()>=need]
        out.append(dict(T=T,day=day,de=de,r=r,sh=sh,after=se,ob=b[:,2],m=b[:,6],ap=b[:,5],good=good))
    return out
def geo(v):
    "geometry index: mean over shells of 5 log10(Earth distance) after minus before"
    f=5*np.log10(v['de']); return np.mean([f[(v['sh']==s)&v['after']].mean()-f[(v['sh']==s)&~v['after']].mean() for s in v['good']])

def lists():
    import re
    out={'closed':set(),'one':set()}
    for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'names_in_print.txt')):
        w=l.split()
        if w and w[0] in out: out[w[0]]|=set(map(int,w[1:]))
    return out['closed'],out['one']
