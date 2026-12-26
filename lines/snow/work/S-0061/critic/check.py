"""Critic: 1. practice numbers again; 4. choices, halves of the map; 5. error by square size; density of neighbours. Practice only."""
import sys,numpy as np
from lib import *
M=sys.argv[1];Z=np.load(M+'/critic/counts.npz');ids=Z['ids'];xy=places(M,ids);n=len(ids);rng=np.random.default_rng(3)
P=Z['P'].sum(1);A=yearly(Z['S'].sum(1),Z['C'].sum(1));nb,dk=near(xy);print('middle distance of neighbours km',round(np.median(dk)))
J=jump(A,nb);aj=np.abs(J);V=np.nanmean(aj,1);X=np.nanmax(aj,1);G=border(P)
def show(nm,V,i,y,size=5,X=None,**k):
    v,o,ii,yy=pairs(V,i,y,**k);b,u=draw(v,o,cells(xy[ii],size),rng);s=f'{nm}: n {len(v)} K {v.mean()/o.mean():.2f} ({np.percentile(b,2.5):.2f} to {np.percentile(b,97.5):.2f}; {u} squares)'
    if X is not None:
        x,p=X[i,y],np.array([np.nanmean(np.where((abs(np.arange(61)-t)>=6)&~np.isnan(X[j]),X[j]>1,np.nan)) for j,t in zip(i,y)]);s+=f' | over 1 C {100*np.mean(x[~np.isnan(x)]>1):.1f} against {100*np.nanmean(p):.1f} percent'
    print(s)
print('--- 1. as the worker')
for c in (25,40):
    i,y=pick(G,c);show(f'cut {c}',V,i,y,X=X);v,o,ii,yy=pairs(V,i,y)
    s=[K(V,i,rng.permutation(y)) for _ in range(1000)];print('  years shuffled between stations',round(np.mean(s),3),'+-',round(np.std(s),3),'highest',round(max(s),2))
    print('  middle of ratios v/o',round(np.median(v/o),2),'| ratio of medians',round(np.median(v)/np.median(o),2),'| without the 5 percent largest v',round(np.sort(v)[:int(.95*len(v))].mean()/o.mean(),2),'| signed mean of jumps max,min',np.round(np.nanmean(J[ii,:,yy],0),2))
i,y=pick(G,25)
print('--- comparison years');
for g in (4,6,8,10): print(' at least',g,'years away',round(K(V,i,y,gap=g),3),end=';')
cal=np.nanmean(V,0);VC=V/cal;print();show('each jump divided by the mean of all stations in that year',VC,i,y)
print(' end years: marks within 8 years of the first or last usable border',end=' ')
use=~np.isnan(V)&~np.isnan(G);f=use.argmax(1);l=60-use[:,::-1].argmax(1);e=(y-f[i]<8)|(l[i]-y<8);print(int(e.sum()),'of',len(i),'K there',round(K(V,i[e],y[e]),2),'else',round(K(V,i[~e],y[~e]),2))
s=[]
for _ in range(500): # own digit years moved round inside the same station's usable borders
    yy=np.array([rng.choice(np.where(use[a])[0]) if use[a].any() else b for a,b in zip(i,y)]);s.append(K(V,i,yy))
print(' year drawn from the same station usable borders',round(np.mean(s),3),'+-',round(np.std(s),3))
print('--- 4. choices made after seeing')
for W in (3,4,5,6):
  for c in (15,25,40):
    GG=border(P,W);JJ=np.nanmean(np.abs(jump(A,nb,W,max(2,W-1))),1);a,b=pick(GG,c);print(f' window {W} cut {c} n {len(a)} K {K(JJ,a,b,gap=W+2):.2f}',end=';')
  print()
for k in (3,6,10,15): q,dd=near(xy,k);print(f' neighbours {k} K {K(np.nanmean(np.abs(jump(A,q)),1),i,y):.2f}',end=';')
print();print(' max only',round(K(aj[:,0],i,y),2),'min only',round(K(aj[:,1],i,y),2),'range',round(K(np.abs(J[:,0]-J[:,1]),i,y),2),'mean of max and min, sign kept',round(K(np.abs(J.mean(1)),i,y),2))
print(' halves of the map (squares of 5 degrees at random): form chosen best on one half (12 forms), K on that half and on the other')
F=[];cl=cells(xy,5);u=np.unique(cl)
for W in (3,4,5,6):
    GG=border(P,W);JJ=np.nanmean(np.abs(jump(A,nb,W,max(2,W-1))),1)
    for c in (15,25,40): a,b=pick(GG,c);F.append((W,c)+pairs(JJ,a,b,gap=W+2)[:3])
d=[]
for _ in range(400):
    h=set(rng.choice(u,len(u)//2,False));r=[]
    for W,c,v,o,ii in F: m=np.array([x in h for x in cl[ii]]);r.append((v[m].mean()/o[m].mean(),v[~m].mean()/o[~m].mean(),v.mean()/o.mean()))
    r=np.array(r);b=r[:,0].argmax();d.append((*r[b],r[4][0],r[4][1]))
d=np.array(d);print('  chosen half',round(d[:,0].mean(),3),'other half',round(d[:,1].mean(),3),'all',round(d[:,2].mean(),3),'| locked form, other half',round(d[:,4].mean(),3),'sd',round(d[:,4].std(),3))
e=xy[:,1]>np.median(xy[:,1]);nn=xy[:,0]>np.median(xy[:,0])
for nm,m in (('east',e),('west',~e),('north',nn),('south',~nn)): k=m[i];print('  ',nm,k.sum(),round(K(V,i[k],y[k]),2),end=';')
print();print('--- 5. error by square; and by neighbours shared')
v,o,ii,yy=pairs(V,i,y)
for sz in (.01,1,2.5,5,10,15): b,q=draw(v,o,cells(xy[ii],sz),rng,2000);print(f'  {sz} degrees: {q} squares, sd of log K {np.log(b).std():.4f}')
b,q=draw(v,o,yy,rng,2000);print(f'  calendar years drawn: {q}, sd of log K {np.log(b).std():.4f}')
print('--- density of neighbours: K with neighbours from a random part')
for f in (.25,.5,1):
    r=[];dm=[]
    for _ in range(12 if f<1 else 1): q,dd=near(xy,6,rng.random(n)<f if f<1 else None);r.append(K(np.nanmean(np.abs(jump(A,q)),1),i,y));dm.append(np.median(dd))
    print(f'  part {f}: distance {np.mean(dm):.0f} km, K {np.mean(r):.2f}',end=';')
print()
