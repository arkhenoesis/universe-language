"""Critic: 6. numbers for users with errors. Practice only."""
import sys,numpy as np
from lib import *
M=sys.argv[1];Z=np.load(M+'/critic/counts.npz');ids=Z['ids'];xy=places(M,ids);n=len(ids);rng=np.random.default_rng(8);T=np.arange(NY)
A=yearly(Z['S'].sum(1),Z['C'].sum(1));nb,_=near(xy);J=jump(A,nb);aj=np.abs(J);X=np.nanmax(aj,1);G=border(Z['P'].sum(1));cl=cells(xy,5);u,ci=np.unique(cl,return_inverse=True);w=rng.multinomial(len(u),np.ones(len(u))/len(u),2000)
S=lambda x,st:np.bincount(ci[st],x,len(u))
q=lambda x:f'{np.percentile(x,2.5):.3f} to {np.percentile(x,97.5):.3f}'
for cut in (25,40):
    i,y=pick(G,cut)
    for c in (.5,1):
        a=[];b=[];k=[]
        for s,t in zip(i,y):
            f=(abs(T-t)>=8)&~np.isnan(X[s])
            if np.isnan(X[s,t]) or f.sum()<5: continue
            a.append(X[s,t]>c);b.append(np.mean(X[s][f]>c));k.append(s)
        a,b,k=np.array(a,float),np.array(b),np.array(k);o=w@S(np.ones(len(k)),k);sa,sb=w@S(a,k)/o,w@S(b,k)/o
        print(f'cut {cut}, over {c} C: marked {a.mean():.3f} ({q(sa)}), other years {b.mean():.3f}, more by {a.mean()-b.mean():.3f} ({q(sa-sb)}), times {a.mean()/b.mean():.2f} ({q(sa/sb)}), n {len(k)}')
i,y=pick(G,25);d=A-np.nanmean(A[nb],axis=1);L=np.full(J.shape,np.nan)
for t in range(10,NY-9):
    b,a=d[:,:,t-10:t-4],d[:,:,t+4:t+10];ok=((~np.isnan(a)).sum(2)>=4)&((~np.isnan(b)).sum(2)>=4);L[:,:,t]=np.where(ok,np.nanmean(a,2)-np.nanmean(b,2),np.nan)
mk=np.zeros((n,NY),bool);mk[i,y]=True;ok=~np.isnan(J)&~np.isnan(L);st=np.broadcast_to(np.arange(n)[:,None,None],J.shape);B=np.broadcast_to(mk[:,None],J.shape)
print('part of a jump that lasts (slope of the change in years 5 to 10 on the jump), mark in the very year')
def sl(e): x,z,k=J[e],L[e],st[e];return S(x*z,k),S(x*x,k)
a1,b1=sl(ok&B);a0,b0=sl(ok&~B);r1=(w@a1)/(w@b1);r0=(w@a0)/(w@b0);print(f' marked {a1.sum()/b1.sum():.2f} ({q(r1)}), not marked {a0.sum()/b0.sum():.2f} ({q(r0)}), difference {a1.sum()/b1.sum()-a0.sum()/b0.sum():.2f} ({q(r1-r0)})')
for lo,hi in ((.5,1),(1,9)):
    e=ok&(aj>=lo)&(aj<hi);g=np.where(np.sign(J)*L>.5,1.,0.);f=lambda m:(S(g[e&m],st[e&m]),S(np.ones((e&m).sum()),st[e&m]));(a,b),(c,h)=f(B),f(~B);print(f' jump {lo} to {hi} C: over 0.5 C still there after: marked {a.sum()/b.sum():.2f} (n {int(b.sum())}), not marked {c.sum()/h.sum():.2f}, difference {q((w@a)/(w@b)-(w@c)/(w@h))}')
# both used: how many of all lasting jumps are in a list of the same length
e=ok.any(1);JJ=np.where(ok,aj,np.nan);tr=np.nanmax(np.where(ok,np.sign(J)*L,np.nan),1)>.5;big=np.nanmax(JJ,1)
print(' borders usable',int(e.sum()),'with a jump over 0.5 that lasts',int((tr&(big>.5)).sum()),'of these marked',int((tr&(big>.5)&mk).sum()),'| of all large jumps over 1 C that last, marked within 1 year:',round(np.mean([mk[a,max(0,t-1):t+2].any() for a,t in zip(*np.where(tr&(big>1)))]),3))
