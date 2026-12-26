"""Data check: distance from the middle + time against the printed Carrington longitude, by year; duplicates; no family is compared."""
from own import *
G=groups(); yy=np.array([D.date.fromordinal(int(t)).year for t in G[:,0]])
x=wr(lon(G[:,0],G[:,2])-G[:,4]); a=yy<1977; off=np.degrees(np.angle(np.exp(1j*np.radians(x[a])).mean())); e=wr(x-off)
for p,q in ((1874,1900),(1901,1950),(1951,1976),(1977,1981),(1982,1985),(1986,1988),(1989,1994),(1995,1998),(1999,2006),(2007,2010),(2011,2013),(2014,2016)):
    s=(yy>=p)&(yy<=q); print(p,q,"n %5d  middle %.1f  2.5-97.5 %%: %.1f to %.1f  share off by more than 10: %.3f; whole-day time stamps %.2f"%(s.sum(),np.median(e[s]),*np.quantile(e[s],[.025,.975]),(abs(e[s]-np.median(e[s]))>10).mean(),(np.abs(G[s,0]%1-.5)<.001).mean()))
