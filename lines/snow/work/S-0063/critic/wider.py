"""How many comets would a wider rule give? Days, method, observer number only. Files of 8P, 21P, 41P and of the practice comets not opened.
Usage: wider.py DATADIR"""
import sys,os,glob,json,numpy as np
D=sys.argv[1]; z=dict(np.load(D+'/orbits.npz')); num=list(z['num'])
PRINT={21,41,49,62,71}; PR={1,2,6,9,10,19,22,45,46,67,81,88,103,73,17}
EYE=[ord(c) for c in 'SMBIEO']; CAM=[ord(c) for c in 'CZVk']
RULE={'worker: 2 shells of 20 days, 2 estimates a side':(20,2,2,0),'1 shell of 20 days that begins at day 20 or later':(20,1,2,20),'1 shell of 40 days, days 20 to 180':(40,1,2,20),
 '1 shell of 40 days, from day 20, 3 estimates by 2 observers a side':(40,1,3,20)}
for name,(st,need,est,first) in RULE.items():
    got={}; own={}
    for f in sorted(glob.glob(D+'/obs/*.npz')):
        n=int(os.path.basename(f)[:-4])
        if n in PR|PRINT|{8,21,41}: continue
        a=np.load(f)['a'][:,:5]; a=a[(a[:,3]==0)&(a[:,4]==0)]; i=num.index(n); P=[p for p in z['T'][i] if p==p]
        if z['T0'][i]>0 and all(abs(z['T0'][i]-p)>300 for p in P): P.append(z['T0'][i])
        vis={}
        for p in P:
            for k,S in (('e',EYE),('c',CAM)):
                b=a[np.isin(a[:,1],S)]; d=b[:,0]-p; q=0
                for lo in range(first,160,st):
                    A=(d>lo)&(d<=lo+st); B=(d<-lo)&(d>=-lo-st)
                    ok=min(A.sum(),B.sum())>=est and (est<3 or min(len(set(b[A,2])),len(set(b[B,2])))>=2); q+=ok
                if q>=need: vis.setdefault(p,set()).add(k)
        if len(vis)>=2: got[n]=len(vis)
        m=max(sum(k in v for v in vis.values()) for k in 'ec') if vis else 0
        if m>=2: own[n]=m
    print(name,'\n   without print, 8P not counted (it adds 1): any method',len(got),got,'visits',sum(got.values()),'\n   two visits of the same method',len(own),own)
o=json.load(open(D+'/cobs/list_P.json'))['objects']; print('fields',list(o[0]))
for lim in (15,16,17,18):
    c=0
    for x in o:
        n=x['name'][:-1]
        if n.isdigit() and int(n) in num and x['perihelion_mag'] and float(x['perihelion_mag'])<=lim:
            i=num.index(int(n)); np_=sum(p>2451545 for p in z['T'][i] if p==p); c+=(z['per'][i]<20*365.25 and z['q0'][i]<3.5)
    print('listed brightness',lim,'or better, period under 20 years, nearest point under 3.5:',c)
