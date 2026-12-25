"""Critic's own reader and geometry for SonotaCo SNMv3 (S-0052). Written without using the programs of the worker or the lead."""
import csv,glob,os,numpy as np
RE=6371.0
def ecef(lon,lat,h):
    a,b=np.radians(lon),np.radians(lat); r=RE+h
    return np.stack([r*np.cos(b)*np.cos(a),r*np.cos(b)*np.sin(a),r*np.sin(b)],-1)
def uv(ra,de):
    a,b=np.radians(ra),np.radians(de); return np.stack([np.cos(b)*np.cos(a),np.cos(b)*np.sin(a),np.sin(b)],-1)
def ang(u,w): return np.degrees(2*np.arcsin(np.clip(np.linalg.norm(u-w,axis=-1)/2,0,1)))
W=['mjd','sol','ra','ra sd','de','de sd','vg','vg sd','amag','dur','lng1','lat1','H1','lng2','lat2','H2','Qc','Ncam','Er']
def year(folder,y):
    f=os.path.join(folder,'%03d.csv'%(y-2000)); R=[];S=[]
    with open(f,encoding='latin1') as fh:
        r=csv.reader(fh); h=[c.split('(')[0].strip() for c in next(r)]; h=[{'lng1m':'lng1','lat1m':'lat1','lng2m':'lng2','lat2m':'lat2'}.get(c,c) for c in h]
        ix=[h.index(k) for k in W]; sh=h.index('Shower')
        for x in r:
            try: R.append([float(x[i]) for i in ix]); S.append(x[sh].strip())
            except (ValueError,IndexError): pass
    A=np.array(R); o=np.argsort(A[:,0],kind='stable'); A=A[o]; d={k:A[:,i] for i,k in enumerate(W)}
    d['sh']=np.array(S)[o]; d['t']=(d['mjd']-np.floor(d['mjd'][0]))*86400; d['u']=uv(d['ra'],d['de'])
    d['A']=ecef(d['lng1'],d['lat1'],d['H1']); d['B']=ecef(d['lng2'],d['lat2'],d['H2']); d['mid']=(d['A']+d['B'])/2
    return d
def near(t,tmax,shift=0.0):
    """pairs i,j with |t[j]+shift-t[i]|<=tmax; without shift each pair once (i<j)"""
    lo=np.searchsorted(t,t-shift-tmax,'left'); hi=np.searchsorted(t,t-shift+tmax,'right')
    if shift==0: lo=np.arange(len(t))+1; hi=np.maximum(lo,hi)
    n=hi-lo; i=np.repeat(np.arange(len(t)),n); j=np.arange(n.sum())-np.repeat(np.cumsum(n)-n,n)+np.repeat(lo,n); return i,j
def gap(d,i,j):
    """distance of the tracks at the middle of the common heights (lines made longer when there is no common part), and time gap there"""
    top=np.minimum(d['H1'][i],d['H1'][j]); bot=np.maximum(d['H2'][i],d['H2'][j]); z=(top+bot)/2; P=[];T=[]
    for k in (i,j):
        dh=d['H1'][k]-d['H2'][k]; dh=np.where(abs(dh)<.5,.5,dh); f=np.clip((d['H1'][k]-z)/dh,-4,5)
        P.append(d['A'][k]+(d['B'][k]-d['A'][k])*f[:,None]); T.append(d['t'][k]+f*d['dur'][k])
    return np.linalg.norm(P[0]-P[1],axis=1),T[1]-T[0]
