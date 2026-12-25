"""Points 1 and 2. usage: one_or_pieces.py FOLDER_snm"""
import sys,numpy as np
from own_load import *
F=sys.argv[1]; rng=np.random.default_rng(52)
K=['time','D','L','v','ts','to','dt','night','mx','my','mz','dmag','dir','Qc','Er','sd','dend','late_mag','late_end','bright','y']; O={k:[] for k in K}; base=[]
CH=np.zeros((3,8)); 
for y in range(2007,2023):
    d=year(F,y); i,j=near(d['t'],10.); D,dt=gap(d,i,j); k=(D<20); i,j,D,dt=i[k],j[k],D[k],dt[k]
    v=(d['vg'][i]+d['vg'][j])/2; v=np.sqrt(v*v+11.2**2); u=d['u'][i]+d['u'][j]; u/=np.linalg.norm(u,axis=1)[:,None]
    e=np.radians(23.44); l=np.radians(d['sol'][i]+0.); sun=np.stack([np.cos(l),np.sin(l)*np.cos(e),np.sin(l)*np.sin(e)],-1)
    a=l-np.pi/2; ap=29.8*np.stack([np.cos(a),np.sin(a)*np.cos(e),np.sin(a)*np.sin(e)],-1); vh=ap-u*((d['vg'][i]+d['vg'][j])/2)[:,None]; vh/=np.linalg.norm(vh,axis=1)[:,None]
    f=lambda w:np.degrees(np.arccos(np.clip(abs((w*u).sum(1)),0,1)))
    m=d['mid'][i]
    for k_,x in zip(K,[d['t'][i]+86400*365*(y-2007)*2,D,abs(dt)*v,v,f(sun),f(vh),abs(dt),np.floor(d['mjd'][i]+.0)+0*D,m[:,0],m[:,1],m[:,2],abs(d['amag'][i]-d['amag'][j]),ang(d['u'][i],d['u'][j]),np.minimum(d['Qc'][i],d['Qc'][j]),np.maximum(d['Er'][i],d['Er'][j]),np.maximum(d['de sd'][i],d['de sd'][j]),abs(d['H2'][i]-d['H2'][j]),np.where(dt>0,1,-1)*(d['amag'][j]-d['amag'][i]),np.where(dt>0,1,-1)*(d['H2'][j]-d['H2'][i]),np.minimum(d['amag'][i],d['amag'][j]),0*D+y]): O[k_].append(x)
    base.append(np.c_[d['Qc'],d['Er'],d['de sd']])
O={k:np.concatenate(x) for k,x in O.items()}; base=np.concatenate(base)
s=(O['dt']<2); q=s&(O['D']<5); print('pairs within 5 km and 2 s at the same height:',q.sum())
print('\nA. gap across, by gap along (pairs below 5 km across). Real pieces in fixed or random directions: across grows with along.')
for a,b in ((0,1),(1,3),(3,10),(10,20),(20,40),(40,150)):
    k=q&(O['L']>=a)&(O['L']<b); print('  along %3d to %3d km: %5d pairs, across median %.2f km, 90 percent below %.2f; brightness differs %.2f mag, end height %.1f km'%(a,b,k.sum(),np.median(O['D'][k]),np.percentile(O['D'][k],90),np.median(O['dmag'][k]),np.median(O['dend'][k])))
print('\nB. the same cut (across < 5 km, < 2 s) laid on invented pieces in random directions; no error of place added')
v=rng.choice(O['v'][q],2_000_000); c=rng.uniform(0,1,len(v)); r0=rng.uniform(0,1,len(v))
def show(n,r):
    al,ac=r*c,r*np.sqrt(1-c*c); k=(ac<5)&(al/v<2); al,ac=al[k],ac[k]; m=al>10; print('  %-34s along median %5.1f, across median %.2f, along > 10 x across %.3f; for along above 10 km: across median %.2f'%(n,np.median(al),np.median(ac),np.mean(al>10*ac),np.median(ac[m])))
show('distance 0.01 to 1000 km, log-even',10**(-2+5*r0)); show('distance 0 to 150 km, even',150*r0); show('even in space, 0 to 150 km',150*r0**(1/3))
m=O['L'][q]>10; print('  %-34s along median %5.1f, across median %.2f, along > 10 x across %.3f; for along above 10 km: across median %.2f'%('SEEN',np.median(O['L'][q]),np.median(O['D'][q]),np.mean(O['L'][q]>10*O['D'][q]),np.median(O['D'][q][m])))
print('\nC. pieces pushed along the sun line, or strung along their orbit: gap across they must show, for the gap along that is seen (along above 10 km)')
k=q&(O['L']>10)
for n,a in (('sun line','ts'),('orbit','to')):
    w=O['L'][k]*np.tan(np.radians(np.minimum(O[a][k],89))); print('  %-9s angle to the flight: median %.0f deg, 5 percent below %.0f; gap across expected median %.1f km, seen %.2f km; seen gap less than a third of the expected in %.3f'%(n,np.median(O[a][k]),np.percentile(O[a][k],5),np.median(w),np.median(O['D'][k]),np.mean(O['D'][k]<w/3)))
print('\nD. is the time gap a property of the clocks? pairs below 3 km. |difference of the two time gaps|, median in s; the two events more than 60 s apart, so never the same meteor')
k=np.nonzero((O['D']<3)&(O['dt']<4))[0]; P=np.c_[O['mx'],O['my'],O['mz']][k]; N=O['night'][k]; T=O['dt'][k]; C=O['time'][k]; o=np.argsort(C,kind='stable'); P,N,T,C=P[o],N[o],T[o],C[o]
def med(cond_n,far,n=400000):
    out=[]
    if cond_n=='same':
        for h in range(1,60):
            a=np.arange(len(N)-h); g=(N[a]==N[a+h])&(C[a+h]-C[a]>60); r=np.linalg.norm(P[a]-P[a+h],axis=1); g&=(r<20) if not far else (r>150); out.append(abs(T[a]-T[a+h])[g])
    else:
        a=rng.integers(0,len(N),n*20); b=rng.integers(0,len(N),n*20); r=np.linalg.norm(P[a]-P[b],axis=1); dn=abs(N[a]-N[b]); g=((r<20) if not far else (r>150)); g&=(dn>1)&(dn<=10) if cond_n=='week' else (dn>200); out.append(abs(T[a]-T[b])[g])
    x=np.concatenate(out); return '%.3f (%d comparisons)'%(np.median(x),len(x))
for n,c_,f_ in (('same night, within 20 km','same',0),('same night, more than 150 km','same',1),('1 to 10 nights away, within 20 km','week',0),('more than 200 nights, within 20 km','far',0),('more than 200 nights, over 150 km','far',1)): print('  %-36s %s'%(n,med(c_,f_)))
print('\nE. quality of the worse entry of each pair (within 2 s): crossing angle Qc, Er, error of declination; brightness difference; time gap')
print('  all entries: Qc %.0f, Er %.2f, sd %.2f'%tuple(np.median(base,0)))
r=rng.integers(0,len(base),(2,300000)); print('  two entries at random, the worse: Qc %.0f, Er %.2f, sd %.2f'%(np.median(np.minimum(base[r[0],0],base[r[1],0])),np.median(np.maximum(base[r[0],1],base[r[1],1])),np.median(np.maximum(base[r[0],2],base[r[1],2]))))
for a,b in ((0,.5),(.5,1),(1,2),(2,5),(5,10),(10,20)):
    k=s&(O['D']>=a)&(O['D']<b); print('  %4.1f to %4.1f km: %5d  Qc %.0f  Er %.2f  sd %.2f  dmag %.2f  dt %.2f s  direction %.1f deg'%(a,b,k.sum(),*[np.median(O[z][k]) for z in ('Qc','Er','sd','dmag','dt','dir')]))
print('\nF. pairs below 1 km by time gap at the same height (all years), 1 s steps from 0 to 10:',np.histogram(O['dt'][O['D']<1],np.arange(11))[0].tolist())
k=O['D']<1; print('   the same, 2007 only:',np.histogram(O['dt'][k&(O['y']==2007)],np.arange(11))[0].tolist())
print('\nG. does the later entry look like a small piece held back by the air (fainter, ends higher)? pairs below 5 km across')
for a,b in ((1,3),(3,10),(10,40),(40,150)):
    k=q&(O['L']>=a)&(O['L']<b); n=k.sum(); print('  along %3d to %3d km: later minus earlier: brightness %+.3f +- %.3f mag, end height %+.3f +- %.3f km'%(a,b,O['late_mag'][k].mean(),O['late_mag'][k].std()/n**.5,O['late_end'][k].mean(),O['late_end'][k].std()/n**.5))
print('\nH. chance: pairs below 1 km across with a time gap of 2 to 3 s, clocks shifted (mean of 1, 2, 5 min, both signs): all years, and 2007')
r=[]
for y in range(2007,2023):
    d=year(F,y); n=0
    for sh in (60,-60,120,-120,300,-300):
        i,j=near(d['t'],3.5,sh); D,dt=gap(d,i,j); dt=abs(dt+sh); n+=((D<1)&(dt>=2)&(dt<3)).sum()/12
    r.append(n)
print('  %.2f, %.2f'%(sum(r),r[0]))
