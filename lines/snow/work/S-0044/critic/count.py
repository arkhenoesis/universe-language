"""counts of real starts, and the largest F - line and the largest pair excess over all of them"""
import pickle; from lab import *
a=[0,-9];b=[0,-9];c=[0,-9]
for f in 'controls pattern pattern2 near main edge slopes pair pairedge last1 last2'.split():
    for nm,(kw,js,_,r) in pickle.load(open(f+'.pkl','rb')).items():
        if kw.get('cx'): continue
        on=list(kw.get('on',range(6))); fail=kw.get('fail',True)
        if len(on)==6: t=a; e=max(over(F,P) for F,P in r)
        elif not fail: t=b; e=max(over(F,P) for F,P in r)
        else: t=c; e=max(F-(2*6**.5-3)*6*P-6+2*6**.5 for F,P in r)
        t[0]+=len(r); t[1]=max(t[1],e)
print('all six settings: starts, best F-line',a,'\nk settings dead',b,'\npair with failure',c)
