"""Do missing days make the link?  The lead's own check, after the result (a look).  Built on second_look.py.   Use: gaps.py MATERIAL
Like with like: the marked border is compared only with borders of the SAME station, 8 or more years away, that also have full years on both sides
(all eight years with 330 or more days of rain, maximum and minimum).  'Known change' = hour of the maximum moved for 10 percent of days or more, or a mark of 1984 to 1989."""
import sys,os; src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'second_look.py')).read()
exec(compile(src[:src.index("if __name__")],'second_look','exec'))
YS=np.r_[np.flatnonzero(np.r_[True,np.diff(Y)>0]),N]
def more(i):
    z=np.load(P+i+'.npz'); V,Q,H=z['V'],z['Q'],z['H']; ok=(V!=-32768)&(Q==0)
    days=np.add.reduceat(ok,YS[:-1],axis=1).min(0); h=np.zeros((61,25))
    a=ok[1]&(H[1]>=0); np.add.at(h,(Y[a],np.minimum(H[1][a]//100,24)),1); return cols(V,Q),days,h
if __name__=='__main__':
    ids=sorted(f[:-4] for f in os.listdir(P)); pos={l[:11]:(float(l[12:20]),float(l[21:30])) for l in open(M+'/ghcnd-inventory.txt')}; rng=np.random.default_rng(62)
    with Pool(4) as p: R=p.map(more,ids,chunksize=40)
    dig=np.array([r[0][0] for r in R]); t=np.array([r[0][1] for r in R]); D=np.array([r[1] for r in R]); H=np.array([r[2] for r in R]); n=len(ids)
    la,lo=np.radians(np.array([pos[i] for i in ids]).T); x=np.array([np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)]).T; c=x@x.T; np.fill_diagonal(c,-2); nb=np.argsort(-c,1)[:,:6]; d=t-np.nanmean(t[nb],1)
    J=np.full((n,2,61),np.nan); full=np.zeros((n,61),bool); mv=np.full((n,61),np.nan); g=np.zeros((n,61))
    for b in range(4,58):
        l,r=d[:,:,b-4:b],d[:,:,b:b+4]; J[:,:,b]=np.where(((~np.isnan(l)).sum(2)>=3)&((~np.isnan(r)).sum(2)>=3),abs(np.nanmean(r,2)-np.nanmean(l,2)),np.nan)
        full[:,b]=(D[:,b-4:b+4]>=330).all(1); hl,hr=H[:,b-4:b].sum(1),H[:,b:b+4].sum(1); a,q=hl.sum(1),hr.sum(1); known=(a>.7*1461)&(q>.7*1461)
        mv[:,b]=np.where(known,.5*abs(hl/np.maximum(a,1)[:,None]-hr/np.maximum(q,1)[:,None]).sum(1),np.nan)
        for s in range(n):
            u,w=dig[s,b-4:b].sum(0),dig[s,b:b+4].sum(0)
            if u.sum()>=100 and w.sum()>=100: g[s,b]=G(u,w)
    K,X=np.nanmean(J,1),np.nanmax(J,1); m=g.argmax(1); mk=g.max(1)>=34; yr=np.arange(61)
    cell=np.array([np.floor(pos[i][0]/10)*1000+np.floor(pos[i][1]/10) for i in ids])
    def show(name,pickS,far_ok):
        A=[]
        for s in np.where(mk)[0]:
            if not pickS(s,m[s]) or np.isnan(K[s,m[s]]): continue
            far=(abs(yr-m[s])>=8)&~np.isnan(K[s])&far_ok(s)
            if far.sum()<5: continue
            A.append([K[s,m[s]],K[s][far].mean(),100*(X[s,m[s]]>1),100*(X[s][far]>1).mean(),cell[s]])
        A=np.array(A); f=lambda B:np.array([B[:,0].mean()/B[:,1].mean(),B[:,2].mean()/B[:,3].mean(),(B[:,2]-B[:,3]).mean()]); gg=[A[A[:,4]==q] for q in np.unique(A[:,4])]
        q=np.quantile([f(np.concatenate([gg[k] for k in rng.integers(0,len(gg),len(gg))])) for _ in range(1000)],[.025,.975],axis=0); v=f(A)
        print(f"{name:58s} n {len(A):4d}  K {v[0]:.2f} ({q[0,0]:.2f} to {q[1,0]:.2f})   over 1 C: {A[:,2].mean():.1f} against {A[:,3].mean():.1f}, {v[1]:.1f} times ({q[0,1]:.1f} to {q[1,1]:.1f})")
    all_=lambda s:np.ones(61,bool); fl=lambda s:full[s]; quiet=lambda s,b:mv[s,b]<.1 and not 34<=b<=39
    print("borders with full years: marked %.0f %%, others %.0f %%"%(100*np.mean([full[s,m[s]] for s in np.where(mk)[0]]),100*np.mean(np.concatenate([full[s][4:58][abs(yr[4:58]-m[s])>=8] for s in np.where(mk)[0]]))))
    show("all marks",lambda s,b:True,all_); show("full years on both sides, compared with full years",lambda s,b:full[s,b],fl)
    show("hour the same, not 1984-1989",quiet,all_); show("hour the same, not 1984-1989, full years with full years",lambda s,b:quiet(s,b) and full[s,b],fl)
    show("hour of reading moved",lambda s,b:mv[s,b]>=.1,all_)
