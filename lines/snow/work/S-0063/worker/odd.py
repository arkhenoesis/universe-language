"""After the result, no word depends on it: is anything odd a fault of the program? Prints no arrow of a comet; working numbers by comet go outside the repository.
Usage: odd.py DATADIR"""
import sys; sys.argv=[sys.argv[0],sys.argv[1],'none']
from run import *
rng=np.random.default_rng(7); L=FRESH+APART; get=lambda n:np.load(f'{D}/obs_test/{n}.npz')['a']
V=table(L,get,season=True); C,A=CA(V); h,n,d=H(C,A,per=True); u=np.unique(C); m=parts(C,A)[4]; key=[(v[0],v[1]) for v in V]
for s in (1.,-1.,3.,-3.):
    U=table(L,get,None,s); c,a=CA(U); q={(v[0],v[1]):x for v,x in zip(U,a)}; both=[k for k in key if k in q]; i=[key.index(k) for k in both]; ch=np.array([q[k]-A[j] for k,j in zip(both,i)])
    cc=np.array([k[0] for k in both]); ok=np.isin(cc,[x for x in set(cc) if (cc==x).sum()>1]); print('days %+d: visits lost %d, gained %d; change of an arrow middle %.2f, largest %.2f; same visits: H with days as they are %.2f, shifted %.2f'%(s,len(key)-len(both),len(q)-len(both),np.median(abs(ch)),abs(ch).max(),H(cc[ok],A[i][ok]),H(cc[ok],(A[i]+ch)[ok])))
    if s==-1: lost=sorted({k[0] for k in key}-set(c)); j=np.isin(u,lost); print('   comets lost',len(lost),'; H of the main table without them, common middle kept: %.2f'%(n[~j].sum()/d[~j].sum()))
# noise of an arrow: draw observers again, method and shells kept
E=[]
for v in V:
    a=get(v[0]); a=a[(a[:,3]==0)&(a[:,4]==0)&np.isfinite(a[:,6])&np.isin(a[:,1],KIND[v[2]['k']])&(abs(a[:,0]-v[1])<=180)]; o=np.unique(a[:,2]); b=[]
    for _ in range(200):
        p=rng.choice(o,len(o)); w=np.concatenate([np.column_stack([a[a[:,2]==x][:,:2],np.full((a[:,2]==x).sum(),j),a[a[:,2]==x][:,3:]]) for j,x in enumerate(p)]); r=[q for q in visit(v[0],w,v[1],v[1],False) if q['k']==v[2]['k']]
        if r: b.append(a50(r[0]['S']))
    E.append(np.std(b) if len(b)>50 else np.nan)
E=np.array(E); k=E==E; e2=np.where(k,E,np.nanmedian(E))**2; Z=np.eye(len(u))[np.unique(C,return_inverse=True)[1]]; en=(Z.T@e2)/Z.sum(0)
print('error of one arrow by drawing observers: middle %.2f, 90 percent below %.2f, reckoned for %d of %d visits; share of the squared arrow that is this noise: %.2f; H if this noise were gone: about %.2f'%(np.nanmedian(E),np.nanquantile(E,.9),k.sum(),len(E),en.sum()/d.sum(),n.sum()/(d.sum()-en.sum())))
K=Z.sum(0); print('H of comets with two visits %.2f (%d comets), with three or more %.2f (%d comets), common middle of all'%(n[K==2].sum()/d[K==2].sum(),(K==2).sum(),n[K>2].sum()/d[K>2].sum(),(K>2).sum()))
s=np.sort(d)[::-1]; print('share of the squared arrows held by the largest comet %.2f, by the largest five %.2f'%(s[0]/s.sum(),s[:5].sum()/s.sum()))
# what a true habit would give on these very sizes: the real x, sizes kept, are not used; critic's pool made smaller to the middle size seen
S=lab(); 
for hh in (0,.3,.5,.7):
    w=[judge(S[0],S[1],world(S,rng,hh,scale=np.median(abs(A))/1.06),FRESH,rng,300) for _ in range(300)]; x=[q['H'] for q in w]; print('worlds with arrows as small as here, planted %.1f: H of %.2f or lower in %.0f of 100, or higher in %.0f; word cannot tell %.0f'%(hh,h,100*np.mean(np.array(x)<=h),100*np.mean(np.array(x)>=h),100*np.mean([q['word']=='cannot tell' for q in w])))
np.savez(D+'/result_by_comet.npz',comet=u,product=n,square=d,visits=K,common=m)
