"""Critic, attack on the conclusion of S-0061. Own rule code on own counts (concl_load.py). Use: concl.py MATERIAL COUNTS"""
import sys,warnings,numpy as np
np.set_printoptions(legacy='1.25');warnings.simplefilter('ignore');M,F=sys.argv[1:3];z=np.load(F);ids=z['ids'];n=len(ids);T=np.arange(61);rng=np.random.default_rng(7)
pos={l[:11]:(float(l[12:20]),float(l[21:30])) for l in open(M+'/ghcnd-inventory.txt') if l[:3]=='USC'};xy=np.array([pos[i] for i in ids])
la,lo=np.radians(xy).T;x=np.c_[np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)];c=x@x.T;np.fill_diagonal(c,-2);order=np.argsort(-c,1)[:,:60];nb=order[:,:6]
mt=z['mt'];a=mt-np.nanmean(mt,2,keepdims=True);A=np.where((~np.isnan(a)).sum(3)>=9,np.nanmean(a,3),np.nan)
def jump(A,ref):
    d=A-ref;o=np.full(d.shape,np.nan);full=np.zeros(d.shape,bool)
    for b in range(4,58):
        l,r=d[...,b-4:b],d[...,b:b+4];p,q=(~np.isnan(l)).sum(-1),(~np.isnan(r)).sum(-1);o[...,b]=np.where((p>=3)&(q>=3),np.nanmean(r,-1)-np.nanmean(l,-1),np.nan);full[...,b]=(p==4)&(q==4)
    return o,full
J,full=jump(A,np.nanmean(A[nb],1));V=np.nanmean(abs(J),1);X=np.where(np.isnan(V),np.nan,(np.nanmax(abs(J),1)>1)*1.)
dig=z['dig'].astype(float);G=np.full((n,61),np.nan);NN=np.zeros((n,61))
f=lambda o,e:np.where(o>0,o*np.log(np.where(o>0,o,1)/np.where(e>0,e,1)),0).sum(1)
for b in range(4,58):
    l,r=dig[:,b-4:b].sum(1),dig[:,b:b+4].sum(1);p,q=l.sum(1,keepdims=True),r.sum(1,keepdims=True);t=np.maximum(p+q,1);g=2*(f(l,p*(l+r)/t)+f(r,q*(l+r)/t))-9
    G[:,b]=np.where((p[:,0]>=100)&(q[:,0]>=100),g,np.nan);NN[:,b]=t[:,0]
g0=np.where(np.isnan(G),-1e9,G);top=g0.argmax(1);gm=g0.max(1);I=np.where(gm>=25)[0];Yr=top[I]
sq=[np.unique(np.floor(xy/s),axis=0,return_inverse=True)[1].ravel() for s in(5,10)]
def pr(W,i,y,extra=None):
    """W at the mark, mean of W at the station's own borders 8+ years away; extra: only borders where extra is true, mark too"""
    v=W[i];far=(abs(T-y[:,None])>=8)&~np.isnan(v);at=v[np.arange(len(i)),y];ok=~np.isnan(at)
    if extra is not None: e=extra[i];far&=e;ok&=e[np.arange(len(i)),y]
    m=far.sum(1);ok&=m>=5;return at[ok],(np.where(far,v,0).sum(1)/np.maximum(m,1))[ok],i[ok]
def ci(a,b,i,diff=False):
    out=[]
    for s in sq:
        k=np.unique(s[i],return_inverse=True)[1];m=k.max()+1;w=np.random.default_rng(3).multinomial(m,np.ones(m)/m,2000);p,q,r=(w@np.bincount(k,u,m) for u in(a,b,np.ones(len(a))));out.append(np.percentile(100*(p-q)/r if diff else p/q,[2.5,97.5]))
    return max(out,key=lambda e:e[1]-e[0])
def show(name,W,i,y,extra=None):
    a,b,k=pr(W,i,y,extra)
    if len(a)<25: print(f'{name:66s} usable {len(a)}: too few');return
    l=ci(a,b,k);print(f'{name:66s} usable {len(a):4d}  K {a.mean()/b.mean():.3f} ({l[0]:.2f} to {l[1]:.2f})')
def one(name,i,y,W=X):
    a,b,k=pr(W,i,y);l=ci(a,b,k,True);r=ci(a,b,k);print(f'{name:66s} usable {len(a):4d}  marked {100*a.mean():.1f}, other {100*b.mean():.1f}, more {100*(a-b).mean():.1f} ({l[0]:.1f} to {l[1]:.1f}), ratio {a.mean()/b.mean():.2f} ({r[0]:.2f} to {r[1]:.2f})')
print('## main number');print('marked',len(I));show('K by the rule',V,I,Yr);one('jump over 1 C',I,Yr)
print('## (a) gaps and thin years')
seen=z['seen'];nd=z['nd'].min(1);N=dig.sum(2);med=np.array([np.median(v[v>0]) for v in N])[:,None]
def mn(Q): return np.array([Q[:,max(0,b-4):b+4].min(1) for b in range(61)]).T
rain_full=mn(seen)>=330;rain_ok=mn(N)>=.7*med;tfull=full.all(1);tdays=mn(nd)>=330
show('all 8 temperature years present, mark and comparison',V,I,Yr,tfull);show('330+ days of maximum and minimum in each of 8 years',V,I,Yr,tdays);show('330+ days of rain reports in each of 8 years',V,I,Yr,rain_full)
E=tdays&rain_full;show('both',V,I,Yr,E);show('both, and rain days even (0.7 of usual)',V,I,Yr,E&rain_ok)
u,y0=I,Yr;at=np.arange(len(u));print('  share of borders with a year under 330 days (rain or temperature): marked',round(100*np.mean(~E[u,y0])),'other',round(100*np.mean([(~E[s])[(abs(T-t)>=8)&~np.isnan(V[s])].mean() for s,t in zip(u,y0) if ((abs(T-t)>=8)&~np.isnan(V[s])).any()])))
print('## (b) rounding by the archive; source flag')
odd=z['odd'];s=odd.sum(0)/N.sum(0);print('  values that no whole hundredth of an inch gives, percent of rain days, by decade:',[round(100*odd[:,k:k+10].sum()/N[:,k:k+10].sum(),3) for k in range(0,61,10)])
def side(Q,D):
    o=np.full((n,61),np.nan)
    for b in range(4,58): o[:,b]=abs(Q[:,b:b+4].sum(1)/np.maximum(D[:,b:b+4].sum(1),1)-Q[:,b-4:b].sum(1)/np.maximum(D[:,b-4:b].sum(1),1))
    return o
do=side(odd,N);oddwin=np.array([odd[:,max(0,b-4):b+4].sum(1)/np.maximum(N[:,max(0,b-4):b+4].sum(1),1) for b in range(61)]).T
print('  marks with over 1 percent such values in the 8 years:',int((oddwin[I,Yr]>.01).sum()),'of',len(I));show('marks with none of them at all',V,I[oddwin[I,Yr]==0],Yr[oddwin[I,Yr]==0])
sf=z['sf'];ds=np.fmax(side(sf[:,0],seen),side(sf[:,1],z['nd'][:,0]));m=ds[I,Yr]>.1
print('  source flag not 0, percent of rain days by decade:',[round(100*sf[:,0,k:k+10].sum()/seen[:,k:k+10].sum(),2) for k in range(0,61,10)],'| marks where the flag changes on over 10 percent of days:',int(m.sum()));show('marks where the source flag stays',V,I[~m],Yr[~m]);show('marks where the source flag changes',V,I[m],Yr[m])
print('## (c) neighbours')
gy=np.array([np.nanmax(np.where(np.isnan(G[:,max(0,b-4):b+5]),-1e9,G[:,max(0,b-4):b+5]),1) for b in range(61)]).T
print('  marks with a neighbour of 6 whose own mark lies within a year:',int(sum(any(gm[k]>=25 and abs(top[k]-t)<=1 for k in nb[s]) for s,t in zip(I,Yr))),'of',len(I))
def clean(cut,years=None):
    """for every mark, neighbours = 6 nearest of 60 without a digit change >= cut within 4 years of the mark; the same six for the comparison years"""
    W=np.full((n,61),np.nan);W1=W.copy()
    for s,t in zip(I,Yr):
        k=[q for q in order[s] if gy[q,t]<cut][:6];j,_=jump(A[s],np.nanmean(A[k],0));W[s]=np.nanmean(abs(j),0);W1[s]=np.where(np.isnan(W[s]),np.nan,np.nanmax(abs(j),0)>1)
    return W,W1
for cut in(25,10):
    W,W1=clean(cut);show(f'six neighbours without a digit change of {cut}+ within 4 years',W,I,Yr)
    if cut==10: one('  the same, jump over 1 C',I,Yr,W1);WC=W
quiet=(gm<10);W=np.full((n,61),np.nan)
qi=[[q for q in np.argsort(-c[s])[:400] if quiet[q]][:6] for s in I]
for s,k in zip(I,qi): j,_=jump(A[s],np.nanmean(A[k],0));W[s]=np.nanmean(abs(j),0)
print('  stations that never have a change of 10:',int(quiet.sum()));show('six neighbours that never have a digit change of 10',W,I,Yr)
print('## (d) the same calendar years at stations without a mark')
U=np.where(gm<25)[0]
for lab,k in(('all unmarked stations',None),('30 nearest unmarked stations',30)):
    B=np.nanmean(V[U],0)[None].repeat(n,0) if k is None else np.full((n,61),np.nan)
    if k: 
        for s in I: B[s]=np.nanmean(V[[q for q in np.argsort(-c[s]) if gm[q]<25][:k]],0)
    a,b,i=pr(B,I,Yr,~np.isnan(V));print(f'  {lab}: their jump in the marked calendar years over that in the comparison years {a.mean()/b.mean():.3f}');show(f'  K after division by {lab}, year by year',V/B,I,Yr)
end=(Yr>=12)&(Yr<=49);show('marks 1962 to 1999 only',V,I[end],Yr[end])
near=np.array([[abs(t-q)>=8 and abs(t-q)<=16 for t in T] for q in range(61)])
def band(lo,hi):
    r=[];b=[];k=[]
    for s,t in zip(I,Yr):
        w=(abs(T-t)>=lo)&(abs(T-t)<=hi)&~np.isnan(V[s])
        if w.sum()>=5 and not np.isnan(V[s,t]): r.append(V[s,t]);b.append(V[s][w].mean());k.append(s)
    r,b,k=map(np.array,(r,b,k));l=ci(r,b,k);print(f'comparison years {lo} to {hi} years away: usable {len(r)}, K {r.mean()/b.mean():.3f} ({l[0]:.2f} to {l[1]:.2f})')
band(5,10);band(8,16);band(16,60)
print('## (e) dose: each station at its own largest digit change, by its size')
for lo,hi in((-99,3),(3,10),(10,25),(25,40),(40,80),(80,1e9)): k=np.where((gm>=lo)&(gm<hi))[0];show(f'G-9 from {lo} to {hi}',V,k,top[k])
k=np.where(gm<10)[0];one('  jump over 1 C, under 10',k,top[k])
rate=np.where(gm>-1e8,(gm)/NN[np.arange(n),top],np.nan)[I];q=np.quantile(rate,[1/3,2/3]);
for t,m in(('smallest third of the change per rain day',rate<=q[0]),('middle third',(rate>q[0])&(rate<=q[1])),('largest third',rate>q[1])): show(t,V,I[m],Yr[m])
print('## the rest, own reading')
hr=z['hr']
def mv(k):
    H=hr[:,k];o=np.full((n,61),np.nan)
    for b in range(4,58):
        p,q=H[:,b-4:b].sum(1),H[:,b:b+4].sum(1);kp,kq=p[:,:24].sum(1),q[:,:24].sum(1);ok=(kp>.7*p.sum(1))&(kq>.7*q.sum(1));o[:,b]=np.where(ok,abs(p[:,:24]/np.maximum(kp,1)[:,None]-q[:,:24]/np.maximum(kq,1)[:,None]).sum(1)/2,np.nan)
    return o
H=[mv(k) for k in range(3)];new=(T>=34)&(T<=39);full8=mn(N)>=.5*med;at=lambda Q:Q[I,Yr]
r0=(at(H[1])<.1)&at(full8)&~new[Yr];r1=r0&(at(H[0])<.1);r2=r1&(at(H[2])<.1);r3=r2&at(tdays)&at(rain_full);r4=r3&~(ds[I,Yr]>.1)
nbm=np.array([any(gm[q]>=25 and 34<=top[q]<=39 for q in nb[s]) for s in I]);nbn=np.array([any(gm[q]>=25 and abs(top[q]-t)<=4 for q in nb[s]) for s,t in zip(I,Yr)])
for t,m in(('as the worker (hour of maximum)',r0),('hour of the rain known and the same too',r1),('and hour of the minimum',r2),('and 330+ days of all three in each of 8 years',r3),('and source flag the same',r4),('worker, no neighbour marked in 1984 to 1989',r0&~nbm),('hours known, no neighbour marked in 1984 to 1989',r2&~nbm),('hours known, no neighbour marked within 4 years',r2&~nbn)): show(t,V,I[m],Yr[m])
for t,m in(('second number, the rest as the worker',r0),('second number, strictest rest',r4),('second number, hour moved over 30 percent',np.fmax(at(H[0]),at(H[1]))>.3)): one(t,I[m],Yr[m])
show('the rest (worker), clean neighbours (10)',WC,I[r0],Yr[r0]);show('strictest rest, clean neighbours (10)',WC,I[r4],Yr[r4])
hn=(H[1]<.1)&full8&~new[None];show('the rest, comparison years held to the same rule',V,I[r0],Yr[r0],hn)
print('## sign (a look)')
for t,s in(('maximum',J[:,0]),('minimum',J[:,1]),('mean of both',J.mean(1)),('maximum minus minimum',J[:,0]-J[:,1])):
    for lab,m in(('all marks',np.ones(len(I),bool)),('hour moved',np.fmax(at(H[0]),at(H[1]))>.3),('the rest',r0)):
        a,b,k=pr(s,I[m],Yr[m]);l=ci(a-b,np.ones(len(a)),k);w,v,_=pr(np.where(np.isnan(s),np.nan,(s>0)*1.),I[m],Yr[m]);big=abs(a)>.5
        print(f'  {t}, {lab}: mean signed jump minus own other years {(a-b).mean():+.3f} C ({l[0]:+.3f} to {l[1]:+.3f}); warmer {100*w.mean():.0f} of 100, other years {100*v.mean():.0f}; of jumps over 0.5: {int((a[big]>0).sum())} warmer, {int((a[big]<0).sum())} colder')
print('## use')
D=A-np.nanmean(A[nb],1);mk=np.zeros((n,61),bool);mk[I,Yr]=True
def late(s,k,b):
    p,q=D[s,k,max(0,b-10):b-4],D[s,k,b+4:b+10];return np.nanmean(q)-np.nanmean(p) if (~np.isnan(p)).sum()>=3 and (~np.isnan(q)).sum()>=3 else np.nan
for lo,hi in((.3,.5),(.5,1),(1,99)):
    R={0:[],1:[]}
    for s,t in zip(I,Yr):
        for b in range(4,58):
            if b!=t and abs(b-t)<8: continue
            for k in(0,1):
                j=J[s,k,b]
                if lo<abs(j)<=hi:
                    e=late(s,k,b)
                    if not np.isnan(e): R[int(b==t)].append((s,np.sign(j)*e/abs(j)))
    o=[np.array(R[1]),np.array(R[0])];bs=[]
    sid=np.unique(I);
    for _ in range(500):
        w=np.bincount(rng.integers(0,n,n),minlength=n);bs.append([np.average(q[:,1]>.5,weights=w[q[:,0].astype(int)]) for q in o])
    d=np.diff(np.array(bs),axis=1)[:,0]*-1;print(f'  jump {lo} to {hi} C: share still there (over half, years 5 to 10 on each side): marked {100*np.mean(o[0][:,1]>.5):.0f} of 100 ({len(o[0])}), other years {100*np.mean(o[1][:,1]>.5):.0f} ({len(o[1])}); more by {100*(np.mean(o[0][:,1]>.5)-np.mean(o[1][:,1]>.5)):.0f} ({100*np.quantile(d,.025):.0f} to {100*np.quantile(d,.975):.0f})')
# does the mark date a large jump? offset of the largest jump over 1 C within 4 years of the mark
off=np.zeros(9,int)
Xm=np.nanmax(abs(J),1)
for s,t in zip(I,Yr):
    w=np.arange(max(4,t-4),min(58,t+5));v=Xm[s,w]
    if (~np.isnan(v)).any() and np.nanmax(v)>1: off[w[np.nanargmax(v)]-t+4]+=1
print('  largest jump over 1 C within 4 years of the mark, by years from the mark -4..+4:',off.tolist())
one('  hour moved borders as a rival sign: marks replaced by the largest change of hour (over 30 percent)',*(lambda h:(np.where(np.nanmax(np.where(np.isnan(h),-1,h),1)>.3)[0],np.where(np.isnan(h),-1,h).argmax(1)[np.nanmax(np.where(np.isnan(h),-1,h),1)>.3]))(np.fmax(H[0],H[1])))
print('  share of marked stations with a jump over 0.3; 0.5; 1.0 C (max or min) more than in other years, per 100:',[round(100*np.subtract(*[q.mean() for q in pr(np.where(np.isnan(V),np.nan,(Xm>c0)*1.),I,Yr)[:2]]),1) for c0 in(.3,.5,1.)])
