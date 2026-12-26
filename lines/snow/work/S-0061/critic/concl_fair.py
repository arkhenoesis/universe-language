"""Critic: fair comparison (mark and comparison years in the same class) and use. Use: concl_fair.py MATERIAL COUNTS"""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'concl_gap.py')).read().split("print('## the rest (worker)")[0])
def onex(name,i,y,e,W=X):
    a,b,k=pr(W,i,y,e);l=ci(a,b,k,True);r=ci(a,b,k);print(f'{name:60s} usable {len(a):4d}  marked {100*a.mean():.1f}, other {100*b.mean():.1f}, more {100*(a-b).mean():.1f} ({l[0]:.1f} to {l[1]:.1f}), ratio {a.mean()/b.mean():.2f} ({r[0]:.2f} to {r[1]:.2f})')
i,y=I[rest],Yr[rest];same=(h<.1)&~new[None]
print('## same class on both sides')
for lab,e in(('hour same, not 1984-89',same),('and every year 300+',same&(low>=300)),('and every year 330+',same&(low>=330)),('and every year 345+',same&(low>=345)),('and a year under 330',same&(low<330))): show('the rest, '+lab,V,i,y,e);onex('   over 1 C',i,y,e)
show('all marks, every year 330+ on both sides',V,I,Yr,low>=330);onex('   over 1 C',I,Yr,low>=330)
print('## the locked worthless check inside the full class: marks shuffled between stations of the rest')
e=same&(low>=330);q=[]
for _ in range(300):
    a,b,k=pr(V,i,rng.permutation(y),e);q.append(a.mean()/b.mean())
print(f'  K {np.mean(q):.3f} +- {np.std(q):.3f}, highest of 300 {max(q):.3f}')
print('## does a jump last? the definition of users.py (4 of 6 years on each side; still over 0.5 C)')
d=A-np.nanmean(A[nb],1);L=np.full(J.shape,np.nan)
for t in range(10,52):
    p,r=d[:,:,t-10:t-4],d[:,:,t+4:t+10];ok=((~np.isnan(p)).sum(2)>=4)&((~np.isnan(r)).sum(2)>=4);L[:,:,t]=np.where(ok,np.nanmean(r,2)-np.nanmean(p,2),np.nan)
mk=np.zeros((n,61),bool);mk[I,Yr]=True;B=np.broadcast_to(mk[:,None],J.shape);ok=~np.isnan(J)&~np.isnan(L);st=np.broadcast_to(np.arange(n)[:,None,None],J.shape);c5=sq[0];mm=c5.max()+1;w=np.random.default_rng(8).multinomial(mm,np.ones(mm)/mm,3000)
S=lambda v,m:np.bincount(c5[st[m]],v[m]*1.,mm)
def cmp(name,num,den,m):
    s=[(S(num,m&g),S(den,m&g)) for g in(B,~B)];f=[a.sum()/b.sum() for a,b in s];dd=(w@s[0][0])/(w@s[0][1])-(w@s[1][0])/(w@s[1][1]);print(f'  {name}: marked {f[0]:.2f} (n {(m&B).sum()}), not marked {f[1]:.2f}, difference {f[0]-f[1]:+.2f} ({np.percentile(dd,2.5):+.2f} to {np.percentile(dd,97.5):+.2f})')
cmp('part of a jump that lasts (slope)',J*L,J*J,ok);on=np.ones(J.shape);g=(np.sign(J)*L>.5)
for lo_,hi_ in((.5,1),(1,9)): cmp(f'jump {lo_} to {hi_} C, still over 0.5 C',g,on,ok&(abs(J)>=lo_)&(abs(J)<hi_))
rs=np.zeros((n,61),bool);rs[i,y]=True;keep=B;B=np.broadcast_to(rs[:,None],J.shape);cmp('only the rest: slope',J*L,J*J,ok&(B|~np.broadcast_to(mk[:,None],J.shape)));cmp('only the rest: jump 1 to 9 C, still over 0.5 C',g,on,ok&(abs(J)>=1)&(B|~np.broadcast_to(mk[:,None],J.shape)))
