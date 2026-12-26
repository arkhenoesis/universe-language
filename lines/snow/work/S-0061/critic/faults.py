"""Critic: 2. worlds WITHOUT a link that hold one fault each. Practice digits or practice temperatures, the other side made or moved."""
import sys,numpy as np
from lib import *
M=sys.argv[1];R=int(sys.argv[2]);Z=np.load(M+'/critic/counts.npz');ids=Z['ids'];xy=places(M,ids);n=len(ids);rng=np.random.default_rng(5)
P=Z['P'].sum(1);C=Z['C'].sum(1);A=yearly(Z['S'].sum(1),C);nb,_=near(xy);J=jump(A,nb);V=np.nanmean(np.abs(J),1);G=border(P);i,y=pick(G,25);has=~np.isnan(A)
v,o,ii,yy=pairs(V,i,y);far=np.concatenate([V[a][(abs(np.arange(61)-t)>=6)&~np.isnan(V[a])] for a,t in zip(ii,yy)]);print('middle jump at the mark over middle jump at other years',round(np.median(v)/np.median(far),2))
print('real jumps: middle',np.round(np.nanmedian(np.abs(J),(0,2)),2),'share over 1 C',np.round(np.nanmean(np.where(np.isnan(J),np.nan,np.abs(J)>1),(0,2)),3))
CI=lambda V,i,y:np.percentile(draw(*pairs(V,i,y)[:2],cells(xy[pairs(V,i,y)[2]],5),rng,400)[0],[2.5,97.5])
def rep(nm,f):
    k=[];lo=[];m=[]
    for _ in range(R): VV,a,b=f();k.append(K(VV,a,b));c=CI(VV,a,b);lo.append((c[0]>1,c[0]>1.15,c[1]<1));m.append(len(a))
    print(f'{nm}: marks {np.mean(m):.0f}, K {np.mean(k):.3f} +- {np.std(k):.3f} | lower limit over 1: {100*np.mean([q[0] for q in lo]):.0f}, over 1.15: {100*np.mean([q[1] for q in lo]):.0f}, upper under 1: {100*np.mean([q[2] for q in lo]):.0f} of 100',flush=True)
N=P.sum(2)
def donor():
    q=rng.permutation(n);p=P[q].astype(float);f=np.minimum(1,N/np.maximum(p.sum(2),1));p=rng.binomial(P[q],f[...,None]);a,b=pick(border(p),25);return V,a,b
def onebreak():
    t=rng.integers(4,58,n);q=rng.permutation(n);s=(P.sum(1)+.5)/(P.sum((1,2))+5)[:,None];u=s[q];late=np.arange(61)[None]>=t[:,None]
    pr=np.where(late[...,None],u[:,None],s[:,None]);p=rng.multinomial(N,pr/pr.sum(2,keepdims=True));a,b=pick(border(p),25);return V,a,b
def slow():
    q=rng.permutation(n);s=(P.sum(1)+.5)/(P.sum((1,2))+5)[:,None];w=np.arange(61)[None,:,None]/60;pr=(1-w)*s[:,None]+w*s[q][:,None];p=rng.multinomial(N,pr/pr.sum(2,keepdims=True));a,b=pick(border(p),8);return V,a,b
print('--- real temperatures, made digits')
rep('digits of another station, own gaps',donor);rep('one digit break at an even year, own gaps',onebreak);rep('digits drift slowly, strongest border (cut 8)',slow)
print('--- real digits, made temperatures')
H=Z['HR'];Hm=np.where(H[:,1,:,:24].sum(2)>200,H[:,1,:,:24].argmax(2),-1)
mv=np.zeros((n,61),bool)
for a in range(n):
    l=-1
    for t in range(61):
        if Hm[a,t]>=0:
            if l>=0 and Hm[a,t]!=l: mv[a,t]=True
            l=Hm[a,t]
gapy=np.zeros((n,61),bool);e=has.any(1);gapy[:,1:]=e[:,1:]&~e[:,:-1];first=e.argmax(1);gapy[np.arange(n),first]=False
cnt=C.sum(3)
def temp(steps=None,few=False,net=0,rate=1/15.,sz=.6,s=.25,size=.8):
    e=np.zeros((n,2,61));w=rng.normal(0,s,(n,2,61));e[...,0]=w[...,0]
    for t in range(1,61): e[...,t]=.3*e[...,t-1]+w[...,t]
    if few: e*=np.where(cnt<330,2.5,1)
    st=(rng.random((n,1,61))<rate)*rng.normal(0,sz,(n,2,61))
    if net:
        for lo,hi in ((34,40),(45,61)):
            g=rng.random(n)<.6;t=rng.integers(lo,hi,n);z=np.zeros((n,2,61));z[np.arange(n),:,t]=np.array([-.4,.3])*g[:,None]+rng.normal(0,.3,(n,2))*g[:,None];st+=z
    if steps is not None: st+=steps[:,None]*rng.normal(0,size,(n,2,61))
    return np.where(has,e+st.cumsum(2),np.nan)
def W(**k): return lambda:(np.nanmean(np.abs(jump(temp(**k),nb)),1),i,y)
x=jump(temp(),nb);print('made jumps: middle',np.round(np.nanmedian(np.abs(x),(0,2)),2),'share over 1 C',np.round(np.nanmean(np.where(np.isnan(x),np.nan,np.abs(x)>1),(0,2)),3))
rep('plain',W());rep('years with few values 2.5 times as noisy',W(few=True));rep('network change 1984-1989 and 1995-2010 at 60 of 100 stations',W(net=1))
nm=np.zeros((n,61),bool)
for a,t in zip(i,y): nm[nb[a],t]=True
rep('neighbours all break in the marked year, own station not',W(steps=nm))
print(' changes of the main hour',int(mv.sum()),'| returns after a gap of a year or more',int(gapy.sum()))
rep('step of sd 0.8 C at each change of the hour, no other link',W(steps=mv));rep('step of sd 0.8 C at each return after a gap',W(steps=gapy))
