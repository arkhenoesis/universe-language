"""Critic: 7. worlds at the size of the test. Test stations: only number, place and years from the station list. All temperatures here are made."""
import sys,hashlib,collections,numpy as np
from lib import *
M=sys.argv[1];R=int(sys.argv[2]);Z=np.load(M+'/critic/counts.npz');ids=Z['ids'];np_=len(ids);rng=np.random.default_rng(6);T=np.arange(NY)
P=Z['P'].sum(1);C=Z['C'].sum(1);A=yearly(Z['S'].sum(1),C);px=places(M,ids);pn,_=near(px);has=~np.isnan(A);G=border(P);N=P.sum(2)
i,y=pick(G,25);mark=np.full(np_,-1);mark[i]=y
H=Z['HR'][:,1];c=np.concatenate([np.zeros((np_,1,25)),H.cumsum(1)],1);moved=np.full(np_,np.nan);full=np.zeros(np_,bool)
for a,t in zip(i,y):
    p,q=c[a,t]-c[a,t-4],c[a,t+4]-c[a,t]
    if p[:24].sum()>.7*p.sum() and q[:24].sum()>.7*q.sum() and p.sum() and q.sum(): moved[a]=abs(p[:24]/p[:24].sum()-q[:24]/q[:24].sum()).sum()/2
    full[a]=N[a,t-4:t+4].min()>=.5*np.median(N[a][N[a]>0])
rest=(moved<.1)&full&~((mark>=34)&(mark<=39))
# practice again: the rest, and the zero check at the neighbours
J=jump(A,pn);V=np.nanmean(np.abs(J),1);m=rest[i];v,o,ii,yy=pairs(V,i[m],y[m]);b,_=draw(v,o,cells(px[ii],5),rng);X=np.nanmax(np.abs(J),1)
print(f'practice, the rest (hour the same, 8 full years, not 1984-1989): n {len(v)} K {v.mean()/o.mean():.2f} ({np.percentile(b,2.5):.2f} to {np.percentile(b,97.5):.2f})')
z=[]
for a,t in zip(i,y): # the station's neighbours in the station's marked year, judged without the station
    for q in pn[a][:3]:
        s=[u for u in near_all[q] if u!=a][:6] if 'near_all' in globals() else None
        if s is None: near_all,_=near(px,8);s=[u for u in near_all[q] if u!=a][:6]
        w=np.nanmean(np.abs(win(A[q]-np.nanmean(A[s],0),4,3)),0);f=(abs(T-t)>=6)&~np.isnan(w)
        if not np.isnan(w[t]) and f.sum()>=5: z.append((w[t],w[f].mean(),a))
z=np.array(z);b,_=draw(z[:,0],z[:,1],cells(px[z[:,2].astype(int)],5),rng);print(f'practice, zero check: 3 nearest neighbours in the marked year of the station: n {len(z)} K {z[:,0].mean()/z[:,1].mean():.2f} ({np.percentile(b,2.5):.2f} to {np.percentile(b,97.5):.2f})')
# test places
e=collections.defaultdict(dict);pos={}
for l in open(M+'/ghcnd-inventory.txt'):
    if l[:3]=='USC' and l[31:35] in('TMAX','TMIN','PRCP'): e[l[:11]][l[31:35]]=(int(l[36:40]),int(l[41:45]));pos[l[:11]]=(float(l[12:20]),float(l[21:30]))
te=sorted(k for k,v in e.items() if len(v)==3 and all(a<=1950 and b>=2000 for a,b in v.values()) and hashlib.sha256(k.encode()).hexdigest()[0] not in '0123')
xy=np.array([pos[k] for k in te]);n=len(te);nb,dk=near(xy);cl5=cells(xy,5);cl10=cells(xy,10);print('test places',n,'middle distance of 6 neighbours km',round(np.median(dk)),'squares of 5 degrees',len(set(cl5)))
def world(z,where='all',share=1.):
    d=rng.integers(0,np_,n);mk=mark[d];w=rng.normal(0,.25,(n,2,NY));q=np.empty_like(w);q[...,0]=w[...,0]
    for t in range(1,NY): q[...,t]=.3*q[...,t-1]+w[...,t]
    st=(rng.random((n,1,NY))<1/15)*rng.normal(0,.6,(n,2,NY));on=mk>=0
    if where=='1984-1989': on&=(mk>=34)&(mk<=39)
    if where=='hour moved': on&=moved[d]>.3
    k=np.where(on)[0];st[k,:,mk[k]]+=rng.normal(0,z,(len(k),2));a=np.where(has[d],q+st.cumsum(2),np.nan)
    V=np.nanmean(np.abs(jump(a,nb)),1);k=np.where(mk>=0)[0];return V,k,mk[k],rest[d[k]]
def lim(V,k,t):
    v,o,ii,_=pairs(V,k,t);r=[np.percentile(draw(v,o,c[ii],rng,400)[0],[2.5,97.5]) for c in (cl5,cl10)];r=r[int(r[1][1]-r[1][0]>r[0][1]-r[0][0])];return v.mean()/o.mean(),r
W=['knows','only with known changes','a little','does not','cannot tell'];print('world | K mean, sd | '+' | '.join(W)+' | rest: lower limit over 1 | "knows" and rest holds | n used')
def run(nm,**a):
    c=collections.Counter();ks=[];rs=0;bo=0;cov=[];nn=0
    for _ in range(R):
        V,k,t,r=world(**a);x,(l,h)=lim(V,k,t);_,(l2,_h)=lim(V,k[r],t[r]);w=W[3] if h<1.15 else W[4] if l<=1.05 else W[1] if l2<=1 else W[0] if l>1.15 else W[2];c[w]+=1;ks.append(x);cov.append((l,h));rs+=l2>1;bo+=l2>1 and l>1.15;nn+=len(pairs(V,k,t)[0])
    m=np.mean(ks);print(nm,'|',f'{m:.3f}, {np.std(ks):.3f}','|',' | '.join(str(round(100*c[w]/R)) for w in W),'|',round(100*rs/R),'|',round(100*bo/R),'|',nn//R,'| mean K inside the limits',round(100*np.mean([l<=m<=h for l,h in cov])),flush=True)
for nm,a in (('no link',dict(z=0)),('true about 1.1',dict(z=.16)),('true about 1.2',dict(z=.22)),('true about 1.3',dict(z=.28)),('true about 1.4',dict(z=.33)),('only 1984-1989, strong',dict(z=1.,where='1984-1989')),('only where the hour moved, strong',dict(z=1.,where='hour moved'))): run(nm,**a)
