"""Groups 10, 11, 12: could these be pieces? Gap across expected if pushed along the sun line or strung along the orbit, against the gap seen."""
import sys,numpy as np
from own_load import *
for g,y,day,lo,hi in ((10,2018,'2018-04-21','18:27:00','18:28:00'),(11,2019,'2019-07-30','18:56:00','18:57:00'),(12,2019,'2019-09-13','19:07:00','19:08:00')):
    d=year(sys.argv[1],y); m0=(np.datetime64(day+'T'+lo)-np.datetime64('1858-11-17T00:00:00')).astype('timedelta64[s]').astype(float)/86400
    k=np.nonzero((d['mjd']>=m0-1e-6)&(d['mjd']<m0+60/86400))[0]; t=d['t'][k]; b=max(k,key=lambda x:np.sum(abs(t-d['t'][x])<1)); k=k[abs(t-d['t'][b])<1]
    a,c=np.triu_indices(len(k),1); D,dt=gap(d,k[a],k[c]); v=np.median(d['vg'][k]); q=np.argmax(abs(dt)); L=abs(dt[q])*np.sqrt(v*v+125)
    u=d['u'][k].mean(0); u/=np.linalg.norm(u); e=np.radians(23.44); l=np.radians(d['sol'][k[0]]); s=np.array([np.cos(l),np.sin(l)*np.cos(e),np.sin(l)*np.sin(e)]); p=l-np.pi/2; w=29.8*np.array([np.cos(p),np.sin(p)*np.cos(e),np.sin(p)*np.sin(e)])-v*u; w/=np.linalg.norm(w)
    T=[np.arccos(abs(x@u)) for x in (s,w)]; print('group %d: %d entries; largest gap along %.0f km, across for that pair %.1f km (largest of all %.1f); expected across: sun line %.0f km (%.0f deg), orbit %.0f km (%.0f deg)'%(g,len(k),L,D[q],D.max(),L*np.tan(T[0]),np.degrees(T[0]),L*np.tan(T[1]),np.degrees(T[1])))
