"""Critic, second look at doubt (a): do gaps carry the rest? Uses the first part of concl.py. Use: concl_gap.py MATERIAL COUNTS"""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'concl.py')).read().split("print('## main number')")[0])
seen=z['seen'];nd=z['nd'].min(1);N=dig.sum(2);med=np.array([np.median(v[v>0]) for v in N])[:,None];hr=z['hr']
def mn(Q): return np.array([Q[:,max(0,b-4):b+4].min(1) for b in range(61)]).T
def mv(k):
    H=hr[:,k];o=np.full((n,61),np.nan)
    for b in range(4,58):
        p,q=H[:,b-4:b].sum(1),H[:,b:b+4].sum(1);kp,kq=p[:,:24].sum(1),q[:,:24].sum(1);ok=(kp>.7*p.sum(1))&(kq>.7*q.sum(1));o[:,b]=np.where(ok,abs(p[:,:24]/np.maximum(kp,1)[:,None]-q[:,:24]/np.maximum(kq,1)[:,None]).sum(1)/2,np.nan)
    return o
h=np.fmax(mv(0),mv(1));low=np.minimum(mn(seen),mn(nd));new=(T>=34)&(T<=39);at=lambda Q:Q[I,Yr];rest=(at(mv(1))<.1)&at(mn(N)>=.5*med)&~new[Yr]
print('## the rest (worker), by the emptiest of the 8 years (days with rain and both temperatures)')
for c in(0,300,315,330,345,355):
    m=rest&(at(low)>=c);show(f'every year {c}+ days',V,I[m],Yr[m]);m=rest&(at(low)<c)
    if c: show(f'   a year under {c} days',V,I[m],Yr[m])
print('## only one side asked for')
r,t=at(mn(seen)),at(mn(nd))
for lab,m in(('rain 330+ in every year',r>=330),('temperature 330+ in every year',t>=330)): show(lab,V,I[rest&m],Yr[rest&m]);show('   not so',V,I[rest&~m],Yr[rest&~m])
print('## difference of log K, full (330+) against gappy, whole rest, squares of 5 degrees')
for lab,base in(('the rest',rest),('all marks',np.ones(len(I),bool))):
    f1=base&(at(low)>=330);f0=base&(at(low)<330);P=[pr(V,I[m],Yr[m]) for m in(f1,f0)];C=sq[0];mm=C.max()+1;w=np.random.default_rng(5).multinomial(mm,np.ones(mm)/mm,4000)
    L=[np.log((w@np.bincount(C[k],a,mm))/(w@np.bincount(C[k],b,mm))) for a,b,k in P];d=L[1]-L[0];print(f'  {lab}: K gappy over K full {np.exp(np.log(P[1][0].mean()/P[1][1].mean())-np.log(P[0][0].mean()/P[0][1].mean())):.2f} ({np.exp(np.percentile(d,2.5)):.2f} to {np.exp(np.percentile(d,97.5)):.2f})')
print('## comparison years held to the same fullness')
for c in(300,330): show(f'the rest, mark and comparison years all {c}+ days',V,I[rest],Yr[rest],low>=c);show(f'the rest, mark and comparison years all with a year under {c}',V,I[rest],Yr[rest],low<c)
print('## how much would the known things alone give? jump size by class, unmarked borders, each over its station mean')
far=np.ones((n,61),bool)
for s,t0 in zip(I,Yr): far[s,max(0,t0-7):t0+8]=False
R=V/np.nanmean(np.where(far,V,np.nan),1,keepdims=True)
hc=np.where(np.isnan(h),3,np.where(h<.1,0,np.where(h<.3,1,2)));lc=np.digitize(low,[1,200,300,330,350]);cl=hc*100+lc*10+new[None]
tab={q:np.nanmean(R[far&(cl==q)&~np.isnan(R)]) for q in np.unique(cl) if (far&(cl==q)&~np.isnan(R)).sum()>=30};X0=np.full((n,61),np.nan)
for q,v in tab.items(): X0[cl==q]=v
X0[np.isnan(V)]=np.nan;full_=~np.isnan(X0)
a,b,k=pr(X0,I,Yr);print(f'  expected K from hour, gaps and 1984 to 1989 alone: {a.mean()/b.mean():.3f}');show('K over the expected, all marks',V/X0,I,Yr,full_);show('K over the expected, the rest',V/X0,I[rest],Yr[rest],full_)
for j,(lo_,hi_) in enumerate(((0,1),(1,200),(200,300),(300,330),(330,350),(350,367))):
    m=far&(low>=lo_)&(low<hi_)&(h<.1)&~new[None]&~np.isnan(R);print(f'  unmarked borders, hour same, emptiest year {lo_} to {hi_-1} days: jump over the station mean {R[m].mean():.2f} ({m.sum()})')
print('## cut 40, the rest, full years');m=rest&(at(low)>=330)&(gm[I]>=40);show('change 40+, 330+ days',V,I[m],Yr[m]);m=rest&(at(low)<330)&(gm[I]>=40);show('change 40+, a year under 330',V,I[m],Yr[m])
print('## second number');
for lab,m in(('the rest, every year 330+',rest&(at(low)>=330)),('the rest, a year under 330',rest&(at(low)<330)),('the rest, every year 300+',rest&(at(low)>=300))): one(lab,I[m],Yr[m])
