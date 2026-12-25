import sys,time,os,pickle
from multiprocessing import Pool
from lab import *
from check import check
def one(t):
    name,kw,seeds,st=t; p=Prob(**kw); res=[];best=None;t0=time.time()
    for sd in seeds:
        rng=np.random.default_rng(sd); v=p.rand(rng,proj=sd%2==1) if st is None else st(p,rng,sd)
        F,P,v=p.solve(v); j=F-p.kap*P; res.append((j,F,P))
        if best is None or j>best[0]: best=(j,F,P,v)
    return name,kw,res,best,time.time()-t0
def go(jobs,ref,out,tol=1e-6):
    """ref(name,kw)-> value to subtract; prints one line for each name"""
    left={};R={};allr={}
    for j in jobs: left[j[0]]=left.get(j[0],0)+1
    with Pool(4) as pool:
        for name,kw,res,best,dt in pool.imap(one,jobs,chunksize=1):
            q=R.setdefault(name,[[],None,0]); q[0]+=res; q[2]+=dt
            if q[1] is None or best[0]>q[1][0]: q[1]=best
            left[name]-=1
            if not left[name]:
                p=Prob(**kw); j,F,P,v=q[1]; _,_,(a,c,A,C,X,B,_,_)=p.fg(v,False); F2,P2,bad,im,nr=check(a,c,A,C,B.conj(),p.on)   # lab pairs B with the transpose; only matters for complex models
                js=np.array([r[0] for r in q[0]]); top=max(over(r[1],r[2]) for r in q[0]); rf=ref(name,kw)
                # best start that is not one of the two known points
                oth=[(over(r[1],r[2]),r[1],r[2]) for r in q[0] if not(abs(r[2]-.5)<1e-4 and abs(r[1]-9)<1e-4) and not(abs(r[2]-1)<1e-4 and abs(r[1]-R6)<1e-4)]
                o=max(oth) if oth else (np.nan,)*3
                print(f"{name:40s} n={len(js):4d} best={j:11.7f} minus ref={j-rf:+.2e} hits={(js>j-1e-5).sum():4d} F={F:.6f} P={P:.6f} | best F-line of all {top:+.2e} | not known point: {o[0]:+.5f} (F={o[1]:.4f},P={o[2]:.4f}) | check dF={abs(F-F2):.0e} dP={abs(P-P2):.0e} viol={bad:.0e} imag={im:.0e} cpu={q[2]:.0f}s",flush=True)
                allr[name]=(kw,js,q[1],[r[1:] for r in q[0]]); pickle.dump(allr,open(out,'wb'))
                if j-rf>tol and not kw.get("cx"): np.savez('ABOVE_'+name.replace(' ','_')+'.npz',a=a,c=c,A=A,C=C,B=B,on=p.on); print('   ^^^ ABOVE, saved')
    pickle.dump(allr,open(out,'wb')); return allr
def batch(name,kw,N,seed,st=None,sz=None):
    sz=sz or max(1,min(25,N//4)); return [(name,kw,list(range(seed+i,seed+min(i+sz,N))),st) for i in range(0,N,sz)]
PAT={0:{'all':[0,1,2,3,4,5]},1:{'3+2':[0,1,2,3,4]},2:{'3+1':[0,1,2,3],'2+2':[0,1,3,4]},3:{'3+0':[0,1,2],'2+1':[0,1,3]},4:{'2+0':[0,1],'1+1':[0,3]},5:{'1+0':[0]},}
def lineF(m): return R6*m/6+C0*(6-m)/6       # demanded top for m working settings
if __name__=="__main__":
    mode=sys.argv[1]; t0=time.time()
    if mode=='controls':
        J=[]
        J+=batch('complex 2x2 no failure',dict(dp=2,dq=2,cx=True,fail=False),40,0)+batch('complex 2x2 slope*',dict(dp=2,dq=2,cx=True,kap=KS),40,0)+batch('complex 3x3 slope*',dict(dp=3,dq=3,cx=True,kap=KS),40,0)
        for p,q,N in [(2,2,100),(3,3,200),(2,4,200),(3,4,200),(4,4,800),(5,5,200),(6,6,100),(8,8,16)]: J+=batch(f'real {p}x{q} no failure',dict(dp=p,dq=q,fail=False),N,1000)
        go(J,lambda n,k:18-k.get('kap',0) if k.get('cx') else R6,'controls.pkl')
    if mode=='pattern':
        J=[]
        for k in PAT:
            for nm,on in PAT[k].items():
                for p,q,N in [(2,2,100),(3,3,100),(2,4,100),(3,4,100),(4,4,400),(5,5,100),(6,6,60),(8,8,8)]: J+=batch(f'k={k} {nm} {p}x{q}',dict(dp=p,dq=q,fail=False,on=on),N,5000)
        go(J,lambda n,kw:lineF(len(kw['on'])),'pattern.pkl')
    print('wall',round(time.time()-t0),'s')
