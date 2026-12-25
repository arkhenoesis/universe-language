"""Point 3. Groups 7 and 8 have no places. How often do different meteors agree so well? usage: california.py mdc/C2014.csv"""
import sys,csv,numpy as np
from own_load import uv,ang
R=[]
with open(sys.argv[1],encoding='latin1') as f:
    for x in csv.DictReader(f,delimiter=';'):
        try: R.append([int(x['IID']),float(x['Mn'])*100+float(x['Dayy']),float(x['mv']),float(x['HB']),float(x['HE']),float(x['HM']),float(x['Vi']),float(x['Vg']),float(x['RA']),float(x['DECL']),float(x['dur']),float(x['IC'] if 0 else 0)+(x['Ano']=='CAMS California')])
        except ValueError: pass
A=np.array(R); A=A[A[:,-1]==1]; id_,day,mv,hb,he,hm,vi,vg,ra,de,du=A[:,:11].T; u=uv(ra,de); print('Californian entries 2014:',len(A))
mon=(day//100); t=(np.array([0,0,31,59,90,120,151,181,212,243,273,304,334])[mon.astype(int)]+day%100)*86400
for name,ids in (('7',range(184006,184010)),('8',range(185088,185092))):
    g=np.nonzero(np.isin(id_,list(ids)))[0]; v0,m0,e0,h0=np.median(vi[g]),np.median(mv[g]),np.median(he[g]),np.median(hm[g]); c=u[g].mean(0); c/=np.linalg.norm(c)
    print('\ngroup %s: %d entries, span of end height %.1f km, of brightness %.1f mag, of speed %.2f km/s'%(name,len(g),np.ptp(he[g]),np.ptp(mv[g]),np.ptp(vi[g])))
    hw=max(abs(he[g]-e0).max(),.1)+.001; mw=max(abs(mv[g]-m0).max(),.1)+.001
    for lab,dv,da in (('speed within 0.5 km/s, any direction',.5,180),('speed within 1 km/s, direction within 20 deg',1,20),('speed within 0.5 km/s, brightness within 0.5 mag',.5,-1)):
        s=(abs(vi-v0)<dv)&~np.isin(id_,list(ids))
        if da>0: s&=ang(u,c)<da
        else: s&=abs(mv-m0)<.5
        # leave out further entries of the same instant
        s&=~(np.min(abs(t[:,None]-t[g][None]),1)<30)
        a=(abs(he-e0)<=hw); b=(abs(mv-m0)<=mw); n=s.sum(); k=(s&a&b).sum(); ke=(s&a).sum(); p=(k+1)/(n+1)
        print('  %-50s %5d other meteors: end height as close %d (%.3f), brightness too %d; three further ones by chance: end height alone 1 in %.0f, both 1 in %.0f'%(lab,n,ke,ke/n,k,1/((ke+1)/(n+1))**3,1/p**3))
i=np.argsort(t,kind='stable'); T,H,E,M,V,U=t[i],hb[i],he[i],mv[i],vi[i],u[i]
def cnt(sh,lim=(0,.5,1.3,2.2,3,3.9,6.1,10.1)):
    out=np.zeros(len(lim)-1)
    lo=np.searchsorted(T,T+sh-lim[-1]); hi=np.searchsorted(T,T+sh+lim[-1],'right'); n=hi-lo; a=np.repeat(np.arange(len(T)),n); b=np.arange(n.sum())-np.repeat(np.cumsum(n)-n,n)+np.repeat(lo,n)
    if sh==0: a,b=a[a<b],b[a<b]
    k=(abs(E[a]-E[b])<=.25)&(abs(M[a]-M[b])<=.15)&(abs(V[a]-V[b])<1); out+=np.histogram(abs(T[b]-T[a]-sh)[k],lim)[0]; return out/(1 if sh==0 else 2)
print('\nCalifornian pairs 2014 with end height within 0.25 km, brightness within 0.15 mag, speed within 1 km/s, by clock steps of 0.864 s: 0, 1, 2, 3, 4, 5-7, 8-11'); print('  seen  ',cnt(0).tolist()); print('  chance',np.mean([cnt(x) for x in (60,-60,120,-120,300,-300)],0).round(2).tolist())
